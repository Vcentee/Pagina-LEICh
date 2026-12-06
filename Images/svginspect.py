
import xml.etree.ElementTree as ET

entrada = "/home/vicent/LEIC_Hidraulica/Images/EIC PUCV.svg"
salida = "/home/vicent/LEIC_Hidraulica/Images/EIC_texto.svg"

ET.register_namespace("", "http://www.w3.org/2000/svg")

tree = ET.parse(entrada)
root = tree.getroot()

ns = "{http://www.w3.org/2000/svg}"
indices_conservar = set(range(108, 113))

paths = list(root.iter(ns + "path"))
paths_conservar = {paths[i] for i in indices_conservar}

def limpiar(elemento):
    for hijo in list(elemento):
        if hijo.tag == ns + "path":
            if hijo not in paths_conservar:
                elemento.remove(hijo)
        else:
            limpiar(hijo)
            if hijo.tag == ns + "g" and len(hijo) == 0:
                elemento.remove(hijo)

limpiar(root)

# Recorte horizontal, conservando toda la altura original
xmin = 2
xmax = 136
ymin = 52
ymax = 88

root.set("viewBox", f"{xmin} {ymin} {xmax-xmin} {ymax-ymin}")
root.set("width", str(xmax-xmin))
root.set("height", str(ymax-ymin))

tree.write(salida, encoding="utf-8", xml_declaration=True)

print("Trazados conservados:", len(paths_conservar))
print("Nuevo viewBox:", root.get("viewBox"))
print("Archivo generado:", salida)