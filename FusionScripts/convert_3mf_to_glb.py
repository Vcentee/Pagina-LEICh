#!/usr/bin/env python3
"""Convert a Fusion-exported 3MF mesh to a self-contained, color-preserving GLB."""

from __future__ import annotations

import argparse
import base64
import json
import math
import struct
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
MAT = "http://schemas.microsoft.com/3dmanufacturing/material/2015/02"
NS = {"c": CORE, "m": MAT}
UNIT_SCALE = {"micron": 1e-6, "millimeter": 1e-3, "centimeter": 1e-2, "inch": 0.0254, "foot": 0.3048, "meter": 1.0}


def color_rgba(value: str) -> tuple[float, float, float, float]:
    raw = value.lstrip("#")
    if len(raw) == 6:
        raw += "FF"
    return tuple(int(raw[i:i + 2], 16) / 255.0 for i in (0, 2, 4, 6))


def face_normal(a, b, c):
    ab = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
    ac = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
    normal = (ab[1] * ac[2] - ab[2] * ac[1], ab[2] * ac[0] - ab[0] * ac[2], ab[0] * ac[1] - ab[1] * ac[0])
    length = math.sqrt(sum(component * component for component in normal))
    return tuple(component / length for component in normal) if length else (0.0, 1.0, 0.0)


def add_view(binary: bytearray, raw: bytes, target: int | None):
    while len(binary) % 4:
        binary.append(0)
    view = {"buffer": 0, "byteOffset": len(binary), "byteLength": len(raw)}
    if target is not None:
        view["target"] = target
    binary.extend(raw)
    return view


def convert(input_path: Path, output_path: Path, inline_path: Path | None = None):
    with zipfile.ZipFile(input_path) as archive:
        root = ET.fromstring(archive.read("3D/3dmodel.model"))

    unit = root.get("unit", "millimeter")
    scale = UNIT_SCALE.get(unit)
    if scale is None:
        raise ValueError(f"Unsupported 3MF unit: {unit}")

    color_groups = {
        group.get("id"): [color_rgba(item.get("color", "#FFFFFFFF")) for item in group.findall("m:color", NS)]
        for group in root.findall(".//m:colorgroup", NS)
    }
    objects = [obj for obj in root.findall(".//c:resources/c:object", NS) if obj.find("c:mesh", NS) is not None]
    if not objects:
        raise ValueError("The 3MF contains no mesh objects.")

    binary = bytearray()
    buffer_views = []
    accessors = []
    meshes = []
    nodes = []

    def add_accessor(values, component_type, accessor_type, target, pack_format, minimum=None, maximum=None):
        raw = struct.pack("<" + pack_format * len(values), *values)
        view_index = len(buffer_views)
        buffer_views.append(add_view(binary, raw, target))
        accessor = {"bufferView": view_index, "componentType": component_type, "count": len(values) // {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[accessor_type], "type": accessor_type}
        if minimum is not None:
            accessor["min"] = minimum
            accessor["max"] = maximum
        accessor_index = len(accessors)
        accessors.append(accessor)
        return accessor_index

    white_material = {"name": "Fusion 3MF colors", "pbrMetallicRoughness": {"baseColorFactor": [1.0, 1.0, 1.0, 1.0], "metallicFactor": 0.0, "roughnessFactor": 0.8}, "doubleSided": True}

    for obj in objects:
        vertex_elements = obj.findall("c:mesh/c:vertices/c:vertex", NS)
        source_vertices = [(float(v.get("x")), float(v.get("y")), float(v.get("z"))) for v in vertex_elements]
        triangles = obj.findall("c:mesh/c:triangles/c:triangle", NS)
        if not source_vertices or not triangles:
            continue

        object_pid = obj.get("pid")
        default_index = int(obj.get("pindex", "0"))
        object_colors = color_groups.get(object_pid, [(1.0, 1.0, 1.0, 1.0)])
        positions = []
        colors = []
        indices = []
        vertex_map = {}
        normal_sums = []

        def get_vertex(vertex_index: int, rgba):
            key = (vertex_index, rgba)
            if key not in vertex_map:
                x, y, z = source_vertices[vertex_index]
                # Fusion's exported 3MF is Z-up. The web viewer uses X-longitudinal, Y-up, Z-transverse.
                positions.extend((x * scale, z * scale, y * scale))
                colors.extend(rgba)
                normal_sums.append([0.0, 0.0, 0.0])
                vertex_map[key] = len(vertex_map)
            return vertex_map[key]

        for triangle in triangles:
            pid = triangle.get("pid", object_pid)
            palette = color_groups.get(pid, object_colors)
            if all(key in triangle.attrib for key in ("p1", "p2", "p3")):
                corner_colors = [palette[int(triangle.get(key))] for key in ("p1", "p2", "p3")]
            else:
                index = int(triangle.get("pindex", default_index))
                corner_colors = [palette[index]] * 3
            source_indices = [int(triangle.get(key)) for key in ("v1", "v2", "v3")]
            # Swapping the last two indices preserves outward faces after the Y/Z axis exchange.
            face_indices = [get_vertex(source_indices[0], corner_colors[0]), get_vertex(source_indices[2], corner_colors[2]), get_vertex(source_indices[1], corner_colors[1])]
            indices.extend(face_indices)
            points = [tuple(positions[3 * i:3 * i + 3]) for i in face_indices]
            normal = face_normal(*points)
            for index in face_indices:
                for axis in range(3):
                    normal_sums[index][axis] += normal[axis]

        normals = []
        for normal in normal_sums:
            length = math.sqrt(sum(component * component for component in normal))
            normals.extend(tuple(component / length for component in normal) if length else (0.0, 1.0, 0.0))

        xs, ys, zs = positions[0::3], positions[1::3], positions[2::3]
        attributes = {
            "POSITION": add_accessor(positions, 5126, "VEC3", 34962, "f", [min(xs), min(ys), min(zs)], [max(xs), max(ys), max(zs)]),
            "NORMAL": add_accessor(normals, 5126, "VEC3", 34962, "f"),
            "COLOR_0": add_accessor(colors, 5126, "VEC4", 34962, "f"),
        }
        attributes_indices = add_accessor(indices, 5125, "SCALAR", 34963, "I", [min(indices)], [max(indices)])
        mesh_index = len(meshes)
        meshes.append({"name": obj.get("name", f"Object_{obj.get('id', mesh_index)}"), "primitives": [{"attributes": attributes, "indices": attributes_indices, "material": 0, "mode": 4}]})
        nodes.append({"name": obj.get("name", f"Object_{obj.get('id', mesh_index)}"), "mesh": mesh_index})

    if not meshes:
        raise ValueError("The 3MF contains no renderable triangles.")

    while len(binary) % 4:
        binary.append(0)
    gltf = {
        "asset": {"version": "2.0", "generator": "Fusion 3MF color-preserving converter"},
        "scene": 0,
        "scenes": [{"nodes": list(range(len(nodes)))}],
        "nodes": nodes,
        "meshes": meshes,
        "materials": [white_material],
        "accessors": accessors,
        "bufferViews": buffer_views,
        "buffers": [{"byteLength": len(binary)}],
    }
    json_chunk = json.dumps(gltf, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    json_chunk += b" " * ((-len(json_chunk)) % 4)
    binary_chunk = bytes(binary)
    total_length = 12 + 8 + len(json_chunk) + 8 + len(binary_chunk)
    glb = struct.pack("<4sII", b"glTF", 2, total_length)
    glb += struct.pack("<I4s", len(json_chunk), b"JSON") + json_chunk
    glb += struct.pack("<I4s", len(binary_chunk), b"BIN\x00") + binary_chunk
    output_path.write_bytes(glb)
    if inline_path:
        encoded = base64.b64encode(glb).decode("ascii")
        inline_path.write_text("// Embedded Fusion gate model.\nwindow.LEICH_GENERATOR_MODEL_GATE = \"" + encoded + "\";\n", encoding="utf-8")
    print(f"Wrote {output_path} ({len(glb):,} bytes, {len(meshes)} bodies).")
    if inline_path:
        print(f"Wrote {inline_path} ({inline_path.stat().st_size:,} bytes).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--inline", type=Path)
    args = parser.parse_args()
    convert(args.input, args.output, args.inline)
