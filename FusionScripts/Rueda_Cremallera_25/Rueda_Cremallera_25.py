"""Wheel profile for the existing 5 mm pitch, 5 mm depth zigzag rack."""

import math
import traceback
import adsk.core
import adsk.fusion


def run(_context):
    try:
        app = adsk.core.Application.get()
        design = adsk.fusion.Design.cast(app.activeProduct)
        root = design.rootComponent
        n, pitch, depth = 25, 5.0, 5.0  # mm
        h = depth / math.expm1(2 * math.pi * depth / (n * pitch))
        center_x = 35.0 + h
        center_z = 366.5
        existing = root.sketches.itemByName('Rueda conjugada | 25 dientes | paso 5 mm')
        if existing:
            center = existing.modelToSketchSpace(adsk.core.Point3D.create(center_x / 10.0, 3.3, center_z / 10.0))
            if not any(abs(p.geometry.x - center.x) < 1e-7 and abs(p.geometry.y - center.y) < 1e-7 for p in existing.sketchPoints):
                existing.sketchPoints.add(center)
                circle = existing.sketchCurves.sketchCircles.addByCenterRadius(center, 0.2)
                circle.isConstruction = True
            existing.isVisible = True
            app.userInterface.messageBox(f'Centro del eje marcado en X={center_x:.4f} mm, Z={center_z:.4f} mm; Y=33 mm.')
            return
        face = None
        for body in root.bRepBodies:
            for candidate in body.faces:
                box = candidate.boundingBox
                if (isinstance(candidate.geometry, adsk.core.Plane)
                        and abs(box.minPoint.y - 3.3) < 1e-5
                        and abs(box.maxPoint.y - 3.3) < 1e-5
                        and abs(candidate.area - 67.185) < 0.1):
                    face = candidate
                    break
            if face:
                break
        if face is None:
            raise RuntimeError('No se encontró la cara frontal de la cremallera en Y = 33 mm.')

        for old_feature in root.features.extrudeFeatures:
            if (old_feature.name == 'Rueda conjugada 25 dientes | espesor 3 mm'
                    or any(old_feature.bodies.item(i).name.startswith('Rueda conjugada -')
                           for i in range(old_feature.bodies.count))):
                old_feature.deleteMe()
                break
        previous = root.sketches.itemByName('Rueda conjugada | 25 dientes | paso 5 mm')
        if previous:
            previous.deleteMe()
        sketch = root.sketches.addWithoutEdges(face)
        sketch.name = 'Rueda conjugada | 25 dientes | paso 5 mm'
        sketch.isComputeDeferred = True
        splines = sketch.sketchCurves.sketchFittedSplines
        lines = sketch.sketchCurves.sketchLines
        half = math.pi / n
        angular_pitch = 2.0 * math.pi / n
        flat_radius = 21.7  # mm: the tip is a straight chord about 0.57 mm wide.
        radial_clearance = 0.08  # mm: stays inside the swept rack envelope.

        # Negative envelope of the moving triangular rack in the wheel frame.
        # Every rack line is x = slope * (z - travel) + intercept.
        def envelope_radius(delta):
            best = 23.0
            for phase in range(-500, 501):
                travel = phase * pitch / 500.0
                angle = math.pi + delta - angular_pitch * travel / pitch
                cosine, sine = math.cos(angle), math.sin(angle)
                for valley in range(-7, 8):
                    for slope, intercept, low, high in (
                        (-2.0, 30.0 + 10.0 * valley, 5.0 * valley - 2.5, 5.0 * valley),
                        (2.0, 30.0 - 10.0 * valley, 5.0 * valley, 5.0 * valley + 2.5),
                    ):
                        divisor = cosine - slope * sine
                        if abs(divisor) < 1e-12:
                            continue
                        radius = (intercept - slope * travel - center_x) / divisor
                        material_z = radius * sine - travel
                        if 0 < radius < best and low - 1e-8 <= material_z <= high + 1e-8:
                            best = radius
            return best - radial_clearance

        # Find both intersections of the envelope with the straight tip chord.
        crossing = []
        for sign in (-1, 1):
            low, high = 0.0, half
            for _ in range(26):
                mid = (low + high) / 2.0
                if envelope_radius(sign * mid) * math.cos(mid) > flat_radius:
                    low = mid
                else:
                    high = mid
            crossing.append(sign * (low + high) / 2.0)
        left, right = crossing
        flank_samples = []
        for start, end in ((-half, left), (right, half)):
            samples = []
            for k in range(17):
                delta = start + (end - start) * k / 16.0
                radius = flat_radius / math.cos(delta) if k == 16 and end == left or k == 0 and start == right else envelope_radius(delta)
                if abs(abs(delta) - half) < 1e-12:
                    radius = h - radial_clearance
                samples.append((delta, radius))
            flank_samples.append(samples)

        def point(theta, delta, radius):
            angle = theta + delta
            model = adsk.core.Point3D.create(
                (center_x + radius * math.cos(angle)) / 10.0,
                3.3,
                (center_z + radius * math.sin(angle)) / 10.0,
            )
            return sketch.modelToSketchSpace(model)

        for tooth in range(n):
            theta = math.pi + angular_pitch * tooth
            cap_start = point(theta, left, flat_radius / math.cos(left))
            cap_end = point(theta, right, flat_radius / math.cos(right))
            for samples in flank_samples:
                points = adsk.core.ObjectCollection.create()
                for delta, radius in samples:
                    points.add(point(theta, delta, radius))
                splines.add(points)
            lines.addByTwoPoints(cap_start, cap_end)
        sketch.isComputeDeferred = False
        if sketch.profiles.count != 1:
            raise RuntimeError(f'El boceto tiene {sketch.profiles.count} perfiles; se esperaba uno cerrado.')

        feature = root.features.extrudeFeatures.addSimple(
            sketch.profiles.item(0), adsk.core.ValueInput.createByString('3 mm'),
            adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        feature.name = 'Rueda conjugada 25 dientes | espesor 3 mm'
        feature.bodies.item(0).name = 'Rueda conjugada - 25 dientes planos'
        sketch.isVisible = False
        app.userInterface.messageBox(
            f'Rueda corregida. {n} dientes con punta plana de ~0.57 mm, '
            f'Ø exterior {2*flat_radius:.2f} mm, centro X={center_x:.4f} mm.')
    except Exception:
        adsk.core.Application.get().userInterface.messageBox(traceback.format_exc())
