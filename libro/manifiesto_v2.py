#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Manifiesto de la VERSIÓN 2 (316 páginas): tablero/manifiesto_hojas.json.

Sale del de la v1 (guardado en tablero/manifiesto_hojas_v1.json) con estos cambios:
  · simulacro: una hoja por área (sim1_<área>) en vez de 10 o 6;
  · Inglés: portada + 6 misiones de 7 páginas (ing<M>_t1 … t5 y las dos de entrenamiento), como las demás áreas;
  · cierre: cierre_b_12 (el cierre en una página) y cierre_b_3 (el mensaje final).
    python3 manifiesto_v2.py
"""
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
TAB = os.path.join(RAIZ, "tablero")
ORDEN = ["mate", "lc", "soc", "bio", "qui", "fis", "ing"]
NOMBRE = {"mate": "Matemáticas", "lc": "Lectura Crítica", "soc": "Sociales y Ciudadanas", "bio": "Biología",
          "qui": "Química", "fis": "Física", "ing": "Inglés"}


def construir():
    v1 = json.load(open(os.path.join(TAB, "manifiesto_hojas_v1.json"), encoding="utf-8"))
    out = []
    por_area = {}
    for h in v1:
        por_area.setdefault(h["area"], []).append(h)
    for h in por_area["ap"]:
        out.append(dict(h))
    for a in ORDEN:
        filas = por_area[a]
        mantener = []
        for h in filas:
            svg = h["svg"]
            if h["rol"] == "Simulacro":
                continue
            if a == "ing" and svg.startswith("ing") and "_t" in svg:
                n = int(svg.split("_t")[1])
                if n > 5:
                    continue                     # v2: 5 hojas de taller por misión (10 preguntas)
            mantener.append(dict(h))
        if a == "ing":                             # orden impreso de cada misión: t1 t2 i1 t3 t4 t5 i2
            cab, resto = mantener[:1], mantener[1:]
            ordenadas = []
            for m in range(1, 7):
                grupo = {h["svg"]: h for h in resto if h["svg"].startswith(f"ing{m}_")}
                for k in ("t1", "t2", "i1", "t3", "t4", "t5", "i2"):
                    ordenadas.append(grupo[f"ing{m}_{k}"])
            mantener = cab + ordenadas
        mantener.append(dict(svg=f"sim1_{a}", pagina=0, pagina_anterior=None, area=a, mision=None, rol="Simulacro",
                             titulo=f"{NOMBRE[a]} · Mi simulacro"))
        out += mantener
    out.append(dict(svg="cierre_b_12", pagina=0, pagina_anterior=None, area="cie", mision=None, rol="Cierre",
                    titulo="Cierre · después del examen"))
    out.append(dict(svg="cierre_b_3", pagina=0, pagina_anterior=None, area="cie", mision=None, rol="Mensaje final",
                    titulo="Mensaje final"))
    for i, h in enumerate(out, 1):
        h["pagina"] = i
    return out


if __name__ == "__main__":
    v1p = os.path.join(TAB, "manifiesto_hojas_v1.json")
    if not os.path.exists(v1p):
        raise SystemExit("falta tablero/manifiesto_hojas_v1.json (copia del manifiesto de la v1)")
    m = construir()
    json.dump(m, open(os.path.join(TAB, "manifiesto_hojas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(m), "páginas")
