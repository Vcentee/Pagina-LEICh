/* Generación local de la malla. No necesita servidor ni proceso Python. */
(function () {
  function meshX(caseData) {
    const { start, end, size } = caseData.mesh;
    const count = Math.ceil((end - start) / size);
    if (count < 1 || count > 2000) throw new Error('Ajusta el tamaño longitudinal de malla.');
    const features = caseData.gates.map(gate => gate.x);
    for (const obstacle of caseData.obstacles) {
      const sideWidth = side => obstacle.shapes[side] === 'sector' ? obstacle.height : obstacle.shapes[side] === 'rectangle' ? obstacle.rectangleBases[side] : obstacle.triangleBases[side];
      const leftWidth = sideWidth('left'), rightWidth = sideWidth('right');
      const left = obstacle.x - (leftWidth + obstacle.centerBase + rightWidth) / 2;
      features.push(left, left + leftWidth, left + leftWidth + obstacle.centerBase, left + leftWidth + obstacle.centerBase + rightWidth);
    }
    const spacing = (end - start) / count;
    const values = Array.from({ length: count + 1 }, (_, i) => start + spacing * i).filter((x, i) => i === 0 || i === count || !features.some(feature => Math.abs(x - feature) < spacing * .4));
    values.push(...features);
    const unique = [];
    for (const value of values.filter(value => value >= start - 1e-8 && value <= end + 1e-8).sort((a, b) => a - b)) if (!unique.length || value - unique.at(-1) > 1e-8) unique.push(value);
    return unique;
  }
  function makeMsh(caseData) {
    const xs = meshX(caseData), channel = caseData.channel, twoD = caseData.solver.equation === 'sv-2d';
    const nz = twoD ? Math.ceil(channel.width / caseData.mesh.size) : 0;
    if ((xs.length - 1) * Math.max(nz, 1) > 12000) throw new Error('La malla supera 12 000 celdas. Aumenta el tamaño de elemento.');
    const zs = twoD ? Array.from({ length: nz + 1 }, (_, j) => channel.zMin + channel.width * j / nz) : [channel.zMin + channel.width / 2];
    const nodes = xs.flatMap(x => zs.map(z => [x, channel.floorY, z]));
    const elements = [], add = (kind, tag, vertices) => elements.push([kind, tag, vertices]);
    let names;
    if (twoD) {
      const node = (i, j) => i * zs.length + j + 1;
      for (let i = 0; i < xs.length - 1; i++) for (let j = 0; j < nz; j++) {
        const a = node(i, j), b = node(i + 1, j), c = node(i + 1, j + 1), d = node(i, j + 1);
        add(2, 1, [a, b, d]); add(2, 1, [b, c, d]);
      }
      for (let j = 0; j < nz; j++) { add(1, 2, [node(0, j), node(0, j + 1)]); add(1, 3, [node(xs.length - 1, j), node(xs.length - 1, j + 1)]); }
      for (let i = 0; i < xs.length - 1; i++) { add(1, 4, [node(i, 0), node(i + 1, 0)]); add(1, 5, [node(i, nz), node(i + 1, nz)]); }
      names = [[2, 1, 'fluid'], [1, 2, 'entrada'], [1, 3, 'salida'], [1, 4, 'pared_izquierda'], [1, 5, 'pared_derecha']];
    } else {
      for (let i = 0; i < xs.length - 1; i++) add(1, 1, [i + 1, i + 2]);
      add(15, 2, [1]); add(15, 3, [xs.length]);
      names = [[1, 1, 'fluid'], [0, 2, 'entrada'], [0, 3, 'salida']];
    }
    const lines = ['$MeshFormat', '2.2 0 8', '$EndMeshFormat', '$PhysicalNames', String(names.length)];
    lines.push(...names.map(([dim, tag, name]) => `${dim} ${tag} "${name}"`), '$EndPhysicalNames', '$Nodes', String(nodes.length));
    lines.push(...nodes.map(([x, y, z], i) => `${i + 1} ${x.toPrecision(12) * 1} ${y.toPrecision(12) * 1} ${z.toPrecision(12) * 1}`));
    lines.push('$EndNodes', '$Elements', String(elements.length));
    lines.push(...elements.map(([kind, tag, vertices], i) => `${i + 1} ${kind} 2 ${tag} ${tag} ${vertices.join(' ')}`), '$EndElements', '');
    return lines.join('\n');
  }
  function crc32(bytes) {
    let crc = 0xffffffff;
    for (const byte of bytes) {
      crc ^= byte;
      for (let bit = 0; bit < 8; bit++) crc = (crc >>> 1) ^ (crc & 1 ? 0xedb88320 : 0);
    }
    return (crc ^ 0xffffffff) >>> 0;
  }
  function makeZip(files) {
    const encoder = new TextEncoder(), parts = [], directory = [];
    let offset = 0;
    for (const [name, content] of files) {
      const filename = encoder.encode(name), bytes = typeof content === 'string' ? encoder.encode(content) : content instanceof ArrayBuffer ? new Uint8Array(content) : content;
      if (!(bytes instanceof Uint8Array)) throw new Error('Archivo no compatible con el paquete.');
      const checksum = crc32(bytes), local = new Uint8Array(30 + filename.length), lh = new DataView(local.buffer);
      lh.setUint32(0, 0x04034b50, true); lh.setUint16(4, 20, true); lh.setUint16(6, 0x0800, true); lh.setUint32(14, checksum, true);
      lh.setUint32(18, bytes.length, true); lh.setUint32(22, bytes.length, true); lh.setUint16(26, filename.length, true); local.set(filename, 30);
      parts.push(local, bytes);
      const central = new Uint8Array(46 + filename.length), ch = new DataView(central.buffer);
      ch.setUint32(0, 0x02014b50, true); ch.setUint16(4, 20, true); ch.setUint16(6, 20, true); ch.setUint16(8, 0x0800, true);
      ch.setUint32(16, checksum, true); ch.setUint32(20, bytes.length, true); ch.setUint32(24, bytes.length, true);
      ch.setUint16(28, filename.length, true); ch.setUint32(42, offset, true); central.set(filename, 46);
      directory.push(central); offset += local.length + bytes.length;
    }
    if (directory.length > 65535 || offset > 0xffffffff) throw new Error('Paquete demasiado grande.');
    const centralSize = directory.reduce((sum, part) => sum + part.length, 0), end = new Uint8Array(22), eh = new DataView(end.buffer);
    eh.setUint32(0, 0x06054b50, true); eh.setUint16(8, directory.length, true); eh.setUint16(10, directory.length, true);
    eh.setUint32(12, centralSize, true); eh.setUint32(16, offset, true);
    return new Blob([...parts, ...directory, end], { type: 'application/zip' });
  }
  window.LEICH_CASE_EXPORT = { makeMsh, makeZip, simulationSource: null };
})();

window.LEICH_CASE_EXPORT.simulationSource = String.raw`"""Saint-Venant 1D/2D: prototipo conservativo DG0 para casos LEICh.

Ejecutar desde el directorio generado: python simulacion.py
Produce resultados.pvd y resultados.json para el Generador de Modelos.
El tratamiento de guillotinas usa una ley de orificio local simplificada; validar
su coeficiente y el balance hidráulico con ensayos antes de interpretar resultados.
"""

import json
import logging
import math
from pathlib import Path

import numpy as np
from firedrake import (
    And, Constant, FacetNormal, Function, FunctionSpace, NonlinearVariationalProblem,
    NonlinearVariationalSolver, Mesh, SpatialCoordinate, TestFunction, VectorFunctionSpace,
    as_vector, conditional, dS, ds, dx, grad, inner,
    max_value, min_value, project, sqrt,
)
from firedrake.output import VTKFile
from firedrake.function import PointEvaluator
from firedrake.exceptions import ConvergenceError


# La advertencia de cuadratura estimada no altera el cálculo; se conserva el grado.
class QuadratureNoticeFilter(logging.Filter):
    def filter(self, record):
        return not record.getMessage().startswith("Estimated quadrature degree ")


logging.getLogger("tsfc").addFilter(QuadratureNoticeFilter())


ROOT = Path(__file__).resolve().parent
log_file = (ROOT / "simulacion.log").open("w", encoding="utf-8", buffering=1)


def log(message):
    print(message, flush=True)
    log_file.write(message + "\n")


case = json.loads((ROOT / "caso.json").read_text(encoding="utf-8"))
# El dominio de Saint-Venant es 1D/2D, pero sus coordenadas siguen el modelo 3D (x, y, z).
mesh = Mesh(str(ROOT / "dominio.msh"), dim=3)
dimension = case["solver"]["equation"]
two_d = dimension == "sv-2d"
if case["solver"]["stationary"]:
    raise NotImplementedError("La formulación estacionaria aún requiere una resolución específica; desactiva Estacionario.")
if case["solver"]["method"] != "newton":
    raise NotImplementedError("Picard y Picard + AA requieren sus formulaciones propias. Selecciona Newton.")

g = 9.81
width = float(case["channel"]["width"])
q_in = float(case["hydraulics"]["inflow"]) / width
h_critical = (q_in * q_in / g) ** (1 / 3)
bottom = float(case["channel"]["floorY"])
mesh_size = float(case["mesh"]["size"])
V = VectorFunctionSpace(mesh, "DG", 0, dim=3 if two_d else 2)
U = Function(V, name="estado")
Unext = Function(V, name="estado_siguiente")
Uolder = Function(V, name="estado_anterior")
test = TestFunction(V)
x = SpatialCoordinate(mesh)[0]
normal = FacetNormal(mesh)
eps = Constant(1e-5)


def piece_profile(obstacle, side, origin, width_piece):
    shape = obstacle["shapes"][side]
    height = float(obstacle["height"])
    local = x - origin
    if shape == "rectangle" or side == "center":
        top = Constant(height)
    elif shape == "triangle":
        top = height * (local / width_piece if side == "left" else 1 - local / width_piece)
    elif side == "left":
        top = sqrt(max_value(0, height * height - (local - height) ** 2))
    else:
        top = sqrt(max_value(0, height * height - local ** 2))
    return conditional(And(x >= origin, x <= origin + width_piece), top, 0)


def obstacle_bed():
    elevation = -float(case["hydraulics"]["slope"]) * (x - float(case["mesh"]["start"]))
    bed_roughness = Constant(float(case["hydraulics"]["manning"]))
    for obstacle in case["obstacles"]:
        left_width = float(obstacle["height"] if obstacle["shapes"]["left"] == "sector" else obstacle["rectangleBases"]["left"] if obstacle["shapes"]["left"] == "rectangle" else obstacle["triangleBases"]["left"])
        right_width = float(obstacle["height"] if obstacle["shapes"]["right"] == "sector" else obstacle["rectangleBases"]["right"] if obstacle["shapes"]["right"] == "rectangle" else obstacle["triangleBases"]["right"])
        center_width = float(obstacle["centerBase"])
        start = float(obstacle["x"]) - (left_width + center_width + right_width) / 2
        bump = piece_profile(obstacle, "left", start, left_width)
        if center_width > 0:
            bump += piece_profile(obstacle, "center", start + left_width, center_width)
        bump += piece_profile(obstacle, "right", start + left_width + center_width, right_width)
        elevation = max_value(elevation, bump - float(case["hydraulics"]["slope"]) * (x - float(case["mesh"]["start"])))
        bed_roughness = conditional(And(x >= start, x <= start + left_width + center_width + right_width), float(obstacle["manning"]), bed_roughness)
    return elevation, bed_roughness


bed, bed_manning = obstacle_bed()
bed_field = Function(FunctionSpace(mesh, "CG", 1), name="cota_fondo")
bed_field.interpolate(bed)
wall_manning = Constant(float(case["hydraulics"].get("manningWalls", case["hydraulics"]["manning"])))
# El canal comienza casi seco. El caudal entra por la frontera aguas arriba;
# no se presupone una lámina uniforme ni una corriente inicial en el dominio.
U.interpolate(as_vector((eps, Constant(0), Constant(0))) if two_d else as_vector((eps, Constant(0))))


def normal_flux(state, n):
    h = max_value(state[0], eps)
    qx = state[1]
    qz = state[2] if two_d else 0
    flow = qx * n[0] + (qz * n[2] if two_d else 0)
    pressure = g * h * h / 2
    return as_vector((flow, qx * flow / h + pressure * n[0], qz * flow / h + pressure * n[2])) if two_d else as_vector((flow, qx * flow / h + pressure * n[0]))


def rusanov(left, right, n):
    h_left = max_value(left[0], eps)
    h_right = max_value(right[0], eps)
    vn_left = (left[1] * n[0] + (left[2] * n[2] if two_d else 0)) / h_left
    vn_right = (right[1] * n[0] + (right[2] * n[2] if two_d else 0)) / h_right
    speed = max_value(abs(vn_left) + sqrt(g * h_left), abs(vn_right) + sqrt(g * h_right))
    return (normal_flux(left, n) + normal_flux(right, n) - speed * (right - left)) / 2


def gate_flux(left, right, n, gate):
    # Una cara interior no tiene orientación física fija: ordenamos los estados por x.
    opening = float(gate["clearance"])
    west = conditional(n[0] > 0, left, right)
    east = conditional(n[0] > 0, right, left)
    bed_west = conditional(n[0] > 0, bed_field('+'), bed_field('-'))
    bed_east = conditional(n[0] > 0, bed_field('-'), bed_field('+'))
    bed_gate = max_value(bed_west, bed_east)
    h_west = max_value(west[0] + bed_west - bed_gate, eps)
    h_east = max_value(east[0] + bed_east - bed_gate, eps)
    # Regularización de la altura disponible: ambas ramas coinciden al cruzar
    # de descarga libre a sumergida, sin salto en el caudal ni inversión brusca.
    head_epsilon = 1e-5
    incoming_west = max_value(west[1], 0) / max_value(west[0], eps)
    incoming_east = max_value(-east[1], 0) / max_value(east[0], eps)
    tail_east = (h_east - opening / 2 + sqrt((h_east - opening / 2) ** 2 + head_epsilon ** 2)) / 2
    tail_west = (h_west - opening / 2 + sqrt((h_west - opening / 2) ** 2 + head_epsilon ** 2)) / 2
    drive_west = h_west + incoming_west ** 2 / (2 * g) - opening / 2 - tail_east
    drive_east = h_east + incoming_east ** 2 / (2 * g) - opening / 2 - tail_west
    positive_west = (drive_west + sqrt(drive_west ** 2 + head_epsilon ** 2)) / 2
    positive_east = (drive_east + sqrt(drive_east ** 2 + head_epsilon ** 2)) / 2
    jet_depth = min_value(opening, max_value(h_west, h_east))
    q_physical = float(case["hydraulics"]["gateCd"]) * jet_depth * sqrt(2 * g) * (sqrt(positive_west) - sqrt(positive_east))
    signed = q_physical * n[0]
    momentum = (q_physical * q_physical / max_value(jet_depth, eps) + g * jet_depth * jet_depth / 2) * n[0]
    restricted = as_vector((signed, momentum, 0)) if two_d else as_vector((signed, momentum))
    # Cuando la lámina no alcanza la hoja, se recupera gradualmente el flujo libre.
    transition = max(opening * 0.1, 0.002)
    immersion = (max_value(h_west, h_east) - opening + transition) / (2 * transition)
    weight = conditional(immersion <= 0, 0, conditional(immersion >= 1, 1, immersion ** 2 * (3 - 2 * immersion)))
    return (1 - weight) * rusanov(left, right, n) + weight * restricted, weight, jet_depth


def spatial_residual(state):
    interior = rusanov(state('+'), state('-'), normal('+'))
    gate_wall_force = 0
    for gate in case["gates"]:
        gate_x = float(gate["x"])
        on_gate = abs(x('+') - gate_x) < mesh_size * 1e-5
        flux, immersed, jet_depth = gate_flux(state('+'), state('-'), normal('+'), gate)
        interior = conditional(on_gate, flux, interior)
        # La hoja recibe presión distinta a cada lado. La masa atraviesa la
        # abertura, pero el momento longitudinal NO se conserva a través del
        # sólido: cada celda siente su propia presión hidrostática en la hoja.
        correction_plus = g / 2 * (max_value(state('+')[0], eps) ** 2 - jet_depth ** 2) * normal('+')[0] * test('+')[1]
        correction_minus = g / 2 * (max_value(state('-')[0], eps) ** 2 - jet_depth ** 2) * normal('-')[0] * test('-')[1]
        gate_wall_force += conditional(on_gate, immersed * (correction_plus + correction_minus), 0)
    inlet_depth_for_flux = max_value(state[0], Constant(h_critical))
    inlet = as_vector((inlet_depth_for_flux, Constant(q_in), Constant(0))) if two_d else as_vector((inlet_depth_for_flux, Constant(q_in)))
    outlet = as_vector((Constant(h_critical), state[1], state[2])) if two_d else as_vector((Constant(h_critical), state[1]))
    # La masa de entrada es exactamente Q/B. Al principio, la salida seca es
    # transmisiva para que el estado crítico exterior no inyecte agua.
    inlet_flux = rusanov(state, inlet, normal)
    inlet_flux = as_vector((Constant(q_in) * normal[0], inlet_flux[1], inlet_flux[2])) if two_d else as_vector((Constant(q_in) * normal[0], inlet_flux[1]))
    # La transición al control crítico es continua (valor y pendiente), de
    # modo que Newton no encuentre un salto cuando llega el frente de agua.
    outlet_fraction = max_value(state[0], 0) / (h_critical * 0.25)
    outlet_weight = conditional(outlet_fraction <= 0, 0, conditional(outlet_fraction >= 1, 1, outlet_fraction ** 2 * (3 - 2 * outlet_fraction)))
    outlet_flux = (1 - outlet_weight) * normal_flux(state, normal) + outlet_weight * rusanov(state, outlet, normal)
    boundary = inner(inlet_flux, test) * ds(2) + inner(outlet_flux, test) * ds(3)
    if two_d:
        wall = as_vector((state[0], state[1], -state[2]))
        boundary += inner(rusanov(state, wall, normal), test) * (ds(4) + ds(5))
    depth = max_value(state[0], eps)
    radius = width * depth / (width + 2 * depth)
    # Rugosidad compuesta del perímetro mojado: fondo B y dos paredes de altura h.
    manning = ((width * bed_manning ** 1.5 + 2 * depth * wall_manning ** 1.5) / (width + 2 * depth)) ** (2 / 3)
    speed_q = sqrt(state[1] ** 2 + (state[2] ** 2 if two_d else 0) + 1e-14)
    friction = g * manning ** 2 * speed_q / (depth * radius ** (4 / 3))
    source_x = -g * depth * grad(bed_field)[0] - friction * state[1]
    source_z = -g * depth * grad(bed_field)[2] - friction * state[2] if two_d else 0
    source = as_vector((0, source_x, source_z)) if two_d else as_vector((0, source_x))
    return (inner(interior, test('+') - test('-')) + gate_wall_force) * dS + boundary - inner(source, test) * dx

step_size = Constant(float(case["solver"]["dt"]))
alpha, beta, gamma = Constant(1), Constant(-1), Constant(0)
F = inner((alpha * Unext + beta * U + gamma * Uolder) / step_size, test) * dx + spatial_residual(Unext)
problem = NonlinearVariationalProblem(F, Unext)
solver = NonlinearVariationalSolver(problem, solver_parameters={"snes_type": "newtonls", "snes_linesearch_type": "bt", "snes_max_it": 50, "snes_rtol": 1e-7, "ksp_type": "preonly", "pc_type": "lu"})
vtk = VTKFile(str(ROOT / "resultados.pvd"))
times, depths = [], []
coordinates = mesh.coordinates.dat.data_ro
xs = sorted(set(round(float(v), 10) for v in coordinates[:, 0]))
zs = sorted(set(round(float(v), 10) for v in coordinates[:, 2])) if two_d else None
samples = [(xv, bottom, zv) for xv in xs for zv in (zs if two_d else [float(case["channel"]["zMin"]) + width / 2])]
sample_count = len(samples)
point_evaluator = PointEvaluator(mesh, samples, tolerance=1e-8)
# Evaluar dentro de las celdas conserva el salto DG0 junto a la compuerta.
depth_samples = [(min(xv + mesh_size * 1e-4, xs[-1] - mesh_size * 1e-4), yv, zv) for xv, yv, zv in samples]
depth_evaluator = PointEvaluator(mesh, depth_samples, tolerance=1e-8)
bed_samples = [float(value) for value in point_evaluator.evaluate(bed_field)]
cell_centers_x = project(x, FunctionSpace(mesh, "DG", 0)).dat.data_ro.copy()
gate_columns = []
for gate in case["gates"]:
    gate_x = float(gate["x"])
    west_centers = cell_centers_x[cell_centers_x < gate_x - 1e-8]
    east_centers = cell_centers_x[cell_centers_x > gate_x + 1e-8]
    if len(west_centers) and len(east_centers):
        gate_columns.append((gate_x, np.isclose(cell_centers_x, west_centers.max()), np.isclose(cell_centers_x, east_centers.min())))
gate_faces = [{"x": gate_x, "west": [], "east": []} for gate_x, _, _ in gate_columns]
if sample_count * math.ceil(float(case["solver"]["duration"]) / float(case["solver"]["dt"])) > 2_000_000:
    log("Se reducirán los fotogramas JSON a un máximo de dos millones de valores.")


def save_frame(time):
    h_field = project(U[0], FunctionSpace(mesh, "DG", 0))
    depths.append([max(0, float(value)) for value in depth_evaluator.evaluate(h_field)])
    for face, (_, west_cells, east_cells) in zip(gate_faces, gate_columns):
        face["west"].append(float(np.mean(U.dat.data_ro[west_cells, 0])))
        face["east"].append(float(np.mean(U.dat.data_ro[east_cells, 0])))
    times.append(round(time, 8))
    output_depth = project(U[0], FunctionSpace(mesh, "DG", 0))
    output_depth.rename("altura")
    velocity_expr = as_vector((U[1] / max_value(U[0], eps), U[2] / max_value(U[0], eps))) if two_d else U[1] / max_value(U[0], eps)
    velocity_space = VectorFunctionSpace(mesh, "DG", 0, dim=2) if two_d else FunctionSpace(mesh, "DG", 0)
    output_velocity = project(velocity_expr, velocity_space)
    output_velocity.rename("velocidad")
    vtk.write(output_depth, output_velocity, time=time)


save_frame(0)
duration = float(case["solver"]["duration"])
output_interval = float(case["solver"]["dt"])
frame_limit = max(2, min(250, 2_000_000 // sample_count))
num_steps = min(math.ceil(duration / output_interval), 1_000_000)
stride = max(1, math.ceil(num_steps / (frame_limit - 1)))
log(f"Saint-Venant {dimension} | Q={float(case['hydraulics']['inflow']):.6g} m³/s | ancho={width:.4g} m | pendiente={float(case['hydraulics']['slope']):.5g}")
log(f"Malla: {mesh.cell_set.size} celdas | Δt solicitado={output_interval:.6g} s | T={duration:.6g} s | {num_steps} pasos | método {case['solver']['method']} / {case['solver']['scheme']}")
for gate in case["gates"]:
    log(f"Compuerta: x={float(gate['x']):.4f} m | abertura={float(gate['clearance']):.4f} m | Cd={float(case['hydraulics']['gateCd']):.3f}")
log("Condición inicial: canal casi seco; Q constante entra aguas arriba y el frente de mojado evoluciona.")
time = 0.0
previous_substep = None
minimum_substep = output_interval / 1024
maximum_retries = 10
smallest_cell = float(np.min(mesh.cell_sizes.dat.data_ro))
for step in range(1, num_steps + 1):
    target = min(step * output_interval, duration)
    substeps = 0
    newton_iterations = 0
    while time < target - 1e-10:
        h_values = np.maximum(U.dat.data_ro[:, 0], 1e-5)
        q_values = U.dat.data_ro[:, 1:]
        max_speed = float(np.max(np.linalg.norm(q_values, axis=1) / h_values + np.sqrt(g * h_values)))
        cfl_dt = 0.2 * smallest_cell / max(max_speed, 1e-8)
        substep = min(cfl_dt, target - time)
        for retry in range(maximum_retries + 1):
            step_size.assign(substep)
            if case["solver"]["scheme"] == "bdf2" and previous_substep is not None:
                ratio = substep / previous_substep
                alpha.assign((1 + 2 * ratio) / (1 + ratio)); beta.assign(-(1 + ratio)); gamma.assign(ratio * ratio / (1 + ratio))
            else:
                alpha.assign(1); beta.assign(-1); gamma.assign(0)
            Unext.assign(U)
            try:
                solver.solve()
                break
            except ConvergenceError as error:
                log(f"Newton no convergió | paso {step}/{num_steps} | t={time:.6f} s | Δt={substep:.6g} s | {solver.snes.getIterationNumber()} iter. | {solver.snes.getConvergedReason()}")
                if retry == 0:
                    for gate_x, west_cells, east_cells in gate_columns:
                        state = U.dat.data_ro
                        log(f"  Compuerta x={gate_x:.4f} m | oeste: h={np.mean(state[west_cells, 0]):.5f} m, qx={np.mean(state[west_cells, 1]):.5f} m²/s | este: h={np.mean(state[east_cells, 0]):.5f} m, qx={np.mean(state[east_cells, 1]):.5f} m²/s")
                if retry == maximum_retries or substep / 2 < minimum_substep:
                    log(f"Se detuvo el cálculo en t={time:.6f} s tras {retry + 1} intentos. Revisa la ley de la compuerta y las alturas locales; no se aceptó un estado sin convergencia.")
                    raise RuntimeError(f"Sin convergencia en el paso {step}, t={time:.6f} s, aun con Δt={substep:.6g} s") from error
                substep /= 2
                log(f"  Reintentando con Δt={substep:.6g} s; estado anterior conservado.")
        substeps += 1
        newton_iterations += solver.snes.getIterationNumber()
        Unext.dat.data[:, 0] = np.maximum(Unext.dat.data[:, 0], 1e-5)
        Uolder.assign(U)
        U.assign(Unext)
        time += substep
        previous_substep = substep
    h_min = float(np.min(U.dat.data_ro[:, 0]))
    h_max = float(np.max(U.dat.data_ro[:, 0]))
    log(f"Paso {step:5d}/{num_steps} | t={time:9.5f} s | subpasos={substeps:2d} | Newton={newton_iterations:2d} iter. | h=[{h_min:.4f}, {h_max:.4f}] m")
    if step % stride == 0 or step == num_steps:
        state = U.dat.data_ro
        for gate_x, west_cells, east_cells in gate_columns:
            log(f"  Compuerta x={gate_x:.4f} m | oeste: h={np.mean(state[west_cells, 0]):.5f} m, qx={np.mean(state[west_cells, 1]):.5f} m²/s | este: h={np.mean(state[east_cells, 0]):.5f} m, qx={np.mean(state[east_cells, 1]):.5f} m²/s")
        save_frame(time)

result = {"format": "leich.results.v1", "dimension": dimension, "x": xs, "times": times, "depth": depths, "bed": bed_samples}
result["case"] = {key: case[key] for key in ("channel", "mesh", "hydraulics", "solver", "gates", "obstacles")}
if two_d:
    result["z"] = zs
if gate_faces:
    result["gateFaces"] = gate_faces
(ROOT / "resultados.json").write_text(json.dumps(result, separators=(",", ":")), encoding="utf-8")
log(f"Resultados: {ROOT / 'resultados.pvd'} y {ROOT / 'resultados.json'}")
log_file.close()`;
