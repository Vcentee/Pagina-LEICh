import adsk.core
import adsk.fusion
import glob
import json
import os
import re
import shutil
import traceback


TEXTURE_SLOTS = (
    "colorTexture",
    "normalTexture",
    "roughnessTexture",
)


def resolve_texture_path(path):
    """Resolve Fusion library-relative texture paths to local image files."""
    if not path:
        return ""
    path = os.path.expanduser(path)
    if os.path.isfile(path):
        return os.path.abspath(path)

    local_app_data = os.environ.get("LOCALAPPDATA", "")
    if not local_app_data:
        return ""

    relative_path = path.replace("/", os.sep).replace("\\", os.sep).lstrip("\\/")
    pattern = os.path.join(
        local_app_data,
        "Autodesk",
        "Common",
        "Material Library",
        "*",
        "slib",
        "resource",
        relative_path,
    )
    matches = [candidate for candidate in glob.glob(pattern) if os.path.isfile(candidate)]
    return max(matches, key=os.path.getmtime) if matches else ""


def safe_name(value):
    value = re.sub(r"[^A-Za-z0-9._-]+", "_", value or "apariencia")
    return value.strip("._") or "apariencia"


def entity_names(appearance):
    names = []
    try:
        used_by = appearance.usedBy
        for index in range(used_by.count):
            entity = used_by.item(index)
            name = getattr(entity, "name", "") or getattr(entity, "objectType", "")
            if name and name not in names:
                names.append(name)
    except Exception:
        pass
    return names


def json_value(value):
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    try:
        return {
            "red": int(value.red),
            "green": int(value.green),
            "blue": int(value.blue),
            "alpha": int(value.opacity),
            "alpha_normalizado": float(value.opacity) / 255.0,
        }
    except Exception:
        return str(value)


def read_appearance_properties(appearance):
    result = []
    try:
        properties = appearance.appearanceProperties
        for index in range(properties.count):
            prop = properties.item(index)
            entry = {
                "id": str(getattr(prop, "id", "")),
                "nombre": str(getattr(prop, "name", "")),
                "tipo": str(getattr(prop, "objectType", "")),
            }
            try:
                entry["unidades"] = str(prop.units)
            except Exception:
                pass
            try:
                entry["valor"] = json_value(prop.value)
            except Exception as error:
                entry["error_valor"] = str(error)
            try:
                entry["usa_textura"] = bool(prop.hasConnectedTexture)
            except Exception:
                pass
            result.append(entry)
    except Exception as error:
        return {"error": str(error), "propiedades": result}
    return result


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        if not design:
            ui.messageBox("No hay un diseño de Fusion activo. Abre el modelo y vuelve a ejecutar el script.")
            return

        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        output_dir = os.path.join(project_root, "Objetos", "Prueba", "Prueba_texturas_extraidas")
        os.makedirs(output_dir, exist_ok=True)

        report = {
            "documento": getattr(design, "name", ""),
            "nota": "Lectura de mapas de apariencia disponibles mediante Fusion API. El diseño no se modifica ni se guarda.",
            "directorio_salida": output_dir,
            "apariencias": [],
        }
        copied_count = 0

        appearances = design.appearances
        for index in range(appearances.count):
            appearance = appearances.item(index)
            try:
                is_used = bool(appearance.isUsed)
            except Exception:
                is_used = False
            if not is_used:
                continue

            name = getattr(appearance, "name", "Apariencia") or "Apariencia"
            item = {
                "nombre": name,
                "entidades_que_la_usan": entity_names(appearance),
                "hasTexture": None,
                "color_rgba": None,
                "rugosidad": None,
                "propiedades_apariencia": [],
                "mapas": [],
            }
            try:
                item["hasTexture"] = bool(appearance.hasTexture)
            except Exception:
                pass
            try:
                item["color_rgba"] = json_value(appearance.color)
            except Exception:
                pass
            try:
                item["rugosidad"] = float(appearance.roughness)
            except Exception:
                pass
            item["propiedades_apariencia"] = read_appearance_properties(appearance)

            for slot in TEXTURE_SLOTS:
                raw_value = None
                read_error = None
                try:
                    raw_value = getattr(appearance, slot)
                    source_path = str(raw_value or "").strip()
                except Exception as error:
                    source_path = ""
                    read_error = str(error)
                if not source_path and not read_error:
                    continue

                api_path = source_path
                resolved_path = resolve_texture_path(source_path)
                source_exists = bool(resolved_path)
                ext = os.path.splitext(source_path)[1] or ".img"
                filename = f"{index + 1:02d}_{safe_name(name)}_{slot}{ext}"
                destination = os.path.join(output_dir, filename)
                copied = False
                if source_exists:
                    shutil.copy2(resolved_path, destination)
                    copied = True
                    copied_count += 1

                item["mapas"].append({
                    "tipo": slot,
                    "archivo": filename if copied else None,
                    "estado": "copiado" if copied else "ruta_no_disponible",
                    "ruta_api": api_path or None,
                    "ruta_resuelta": resolved_path or None,
                    "ruta_existe": source_exists,
                    "error_lectura": read_error,
                })
            report["apariencias"].append(item)

        report_path = os.path.join(output_dir, "informe_texturas.json")
        with open(report_path, "w", encoding="utf-8") as report_file:
            json.dump(report, report_file, ensure_ascii=False, indent=2)

        if copied_count:
            message = (
                f"Extracción terminada.\n\nMapas copiados: {copied_count}\n"
                f"Carpeta: {output_dir}\n\n"
                "El informe_texturas.json relaciona cada mapa con su apariencia."
            )
        else:
            message = (
                "La revisión terminó, pero Fusion no expuso mapas de imagen copiables "
                "(color, normal o rugosidad) en las apariencias usadas.\n\n"
                "Esto suele indicar que la apariencia usa color o efectos internos/procedurales, "
                "o que esta versión de Fusion no expone esos mapas por API.\n\n"
                f"Revisa el informe: {report_path}"
            )
        ui.messageBox(message)

    except Exception:
        details = traceback.format_exc()
        if ui:
            ui.messageBox("Error al revisar las apariencias:\n\n" + details)
        else:
            print(details)


def stop(context):
    pass
