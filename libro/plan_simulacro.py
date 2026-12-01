#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Clases 7 y 8 de los planeadores · el simulacro de EDUCATE y su devolución (VERSIÓN 2 del cuaderno).

Decisión de Nelson (28 nov): el simulacro deja UNA página en el cuaderno de cada área (simulacro_1p.py).
    Clase 7 · el estudiante presenta el simulacro del área que aplique EDUCATE: una prueba que NO está en
              el cuaderno (el instituto escoge el cuadernillo o el PTD). En los últimos 20 minutos pasa SUS
              respuestas a «Mi hoja de respuestas» (página del simulacro) y escribe su nombre y el n.º del
              simulacro. No se corrige.
    Clase 8 · devolución con las claves a la vista: cada uno marca «acerté», cuenta los aciertos por
              competencia (o parte), saca su puntaje y su nivel, copia su meta y escoge sus TRES errores más
              caros: por qué falló y qué hace distinto. El profe modela con la pregunta más fallada.
    El análisis pregunta por pregunta ya no está en el cuaderno: es la «Guía del simulacro», un cuadernillo
    aparte que el estudiante hace después, por su cuenta. No se usa en la clase.
    Páginas: 30 preguntas en Matemáticas, Lectura Crítica y Sociales; 18 en las demás.

Un solo lugar para las seis áreas que lo usan (Matemáticas, Sociales, Biología, Química, Física e
Inglés; Lectura Crítica tiene su planeador aparte). Cada plan_<área>.py llama a

    C7, C8 = plan_simulacro.datos(clave, dinamica=…, previo=…)

y deja C7 y C8 como variables del módulo, para el agente de las guías (clase_viva_*.py). Las llaves
son las mismas que usa plan_lc.py (C7, C8 de Lectura Crítica), más algunas propias:

    C7 = dict(titulo, sub, donde,                        # qué es y dónde se presenta (fuera del cuaderno)
              tiempos=[(nombre, minutos, texto)],          # 10 · 90 · 20 = 120
              pasos=[…], no_hace, cuaderno,                # cómo se aplica · lo que no hace · qué se toca del cuaderno
              que_es, registra=[…], al_final, conteo)      # propias: qué cambió, qué registra el profe, qué anota
    C8 = dict(titulo, sub, paginas=[…], esquema=[(pieza, texto)],   # las tres piezas de la página del simulacro
              reparto=dict(escoge=3, modela=1, regla),     # tres errores por estudiante; el profe modela uno
              dinamica=(nombre, minutos, [pasos], entrena, material),   # la forma de DINAMICAS
              fases=[texto × 6],                           # las seis fases aprobadas, 15·20·35·20·20·10
              no_hace,
              rango, hojas, preguntas_cuaderno,            # propias: la página, 1 hoja y N preguntas
              por_simulacro=dict(paginas, preguntas, errores),
              formato, revisa, alcance)                    # parejas o equipos · qué mira el profe · la guía aparte

    hoja(b, y, C7, C8, col, bg, ln, seccion, nota)  dibuja el cuerpo de la hoja «Clases 7 y 8»
                                                   debajo de la cabecera; devuelve el y final.
Los nombres de las competencias salen de simulacro.AREA (la misma fuente que dibuja la página).
"""
from lib import *
import paginas as PG
import simulacro as SIM
from simulacro_1p import N_PREG, ERRORES

ROJO = "#A82424"; ROJO_BG = "#FBEFEF"; ROJO_LN = "#E6C4C4"
VERDE = "#2E7A39"; VERDE_BG = "#EDF5EE"; VERDE_LN = "#C3DEC8"
MORADO = "#5B3E96"; MORADO_BG = "#F3F0FB"; MORADO_LN = "#D6CCEE"
ORO = "#C9821B"; ORO_BG = "#FDF5E7"; ORO_LN = "#E8CFA3"
COL_FASE = [None, ROJO, "#3B3BA6", MORADO, ORO, VERDE]   # el primero es el color del área
FASES_NOM = [("Activación", 15), ("Pregunta problematizadora", 20), ("Desarrollo guiado", 35),
             ("Reto en equipo", 20), ("Evaluación individual", 20), ("Cierre", 10)]   # aprobado: no se cambia


def _y(lista, conj="y"):
    """['a', 'b', 'c'] → «a, b y c»."""
    lista = list(lista)
    return lista[0] if len(lista) == 1 else ", ".join(lista[:-1]) + f" {conj} " + lista[-1]


def _q(lista, conj="y"):
    return _y((f"«{x}»" for x in lista), conj)


def esquema(clave):
    """[(pieza, qué hace el estudiante)]: las tres piezas de la página del simulacro (simulacro_1p.py)."""
    a = SIM.AREA[clave]
    n = N_PREG[clave]
    rot = a["rot_comp"].lower()
    nombres = _y(c.split(" · ")[-1] if clave == "ing" else c for c in a["comp"])
    return [("Mi hoja de respuestas",
             f"{n} filas: el n.º de la pregunta, las letras A a D y la casilla «acerté». En la clase 7 "
             f"marca la letra que respondió; en la clase 8, con las claves a la vista, marca «acerté»."),
            ("Mis resultados",
             f"Los aciertos por {rot} ({nombres}), el puntaje de 0 a 100, el nivel de 1 a 4 y su meta, "
             f"copiada de la portada del área."),
            ("Mis tres errores más caros",
             f"Tres tarjetas, una por error: el n.º de la pregunta; por qué falló ({_q(ERRORES, 'o')}); y "
             f"«lo que hago distinto» la próxima vez.")]


def datos(clave, conteo=None, dinamica=None, previo=None):
    """C7 y C8 del área. conteo: se ignora (sale de simulacro.AREA: competencia, proceso o parte, igual que
    en la página); dinamica: dict(nombre, formato, pasos, entrena); previo: lo que se hace antes en la
    activación de la clase 8 (Inglés: la ronda de claves de la última tarea)."""
    pags = PG.paginas_simulacro(clave)
    assert len(pags) == 1, f"{clave}: el simulacro es de una página y el manifiesto trae {pags}"
    pag = pags[0]
    n = N_PREG[clave]
    a = SIM.AREA[clave]
    conteo = a["rot_comp"].lower()
    esq = esquema(clave)
    C7 = dict(
        titulo="Clase 7 · el simulacro de EDUCATE",
        sub="Condiciones de examen, en silencio y con reloj",
        donde=("Fuera del cuaderno: el simulacro del área que aplique EDUCATE, en cuadernillo o en PTD "
               "(lo escoge el instituto)."),
        que_es=("El estudiante presenta el simulacro del área que aplique EDUCATE: el instituto escoge el "
                "cuadernillo o el PTD. No está en el cuaderno. Lo único del cuaderno que se usa es una "
                f"página, la {pag}: «Mi simulacro»."),
        tiempos=[
            ("Antes de empezar", 10,
             "Puestos separados, celulares guardados, lápiz, borrador y la hoja de respuestas (o el ingreso a "
             "la PTD). Escribe en el tablero la hora de inicio y la de cierre. Cuaderno cerrado."),
            ("La prueba", 90,
             "En silencio y de corrido. El número de preguntas lo fija el simulacro que escogió EDUCATE; como "
             "referencia, unos dos minutos por pregunta. Las respuestas van solo en la hoja de respuestas; las "
             "cuentas y las marcas, en el cuadernillo, si EDUCATE lo deja rayar, o en hoja borrador."),
            ("Lo que anoto", 20,
             f"Cada uno abre su cuaderno en la página {pag}, escribe su nombre y el n.º del simulacro y pasa "
             f"SUS respuestas a «Mi hoja de respuestas»: el n.º de la pregunta y la letra que marcó. Al "
             f"terminar se recogen las hojas de respuestas. No se corrige."),
        ],
        pasos=["Condiciones de examen: puestos separados, sin celular, sin hablar.",
               "Hoja de respuestas aparte (o la PTD); el cuaderno del área no se abre durante la prueba.",
               "No se responde ninguna duda, ni de vocabulario, y no se dice ninguna clave.",
               f"Al final, en «Mi hoja de respuestas» (página {pag}), cada uno pasa sus respuestas. La casilla "
               f"«acerté» y «Mis resultados» quedan vacías hasta la clase 8."],
        no_hace="No corrige, no adelanta claves y no comenta el simulacro: todo eso es la clase 8.",
        cuaderno=(f"Página {pag}, «Mi hoja de respuestas»: nombre, n.º del simulacro y las letras marcadas. "
                  f"La página trae {n} filas; si el simulacro trae menos o más preguntas, se llenan las que haya."),
        registra=[
            "Hora de inicio y de entrega de cada uno, y quién no terminó.",
            "Todo reclamo sobre una pregunta (un dato que no cuadra, dos opciones posibles): se anota y va "
            "a los hallazgos. No se discute durante la prueba.",
            "Antes de la clase 8: cuántos fallaron cada pregunta, en las hojas de respuestas que recogiste. "
            "La más fallada es la que modelas.",
            f"Los aciertos por {conteo}: el dato que decide el refuerzo. No es nota."],
        al_final=("Cada estudiante pasa a su cuaderno las respuestas que marcó: así llega a la clase 8 con "
                  "su hoja de respuestas lista y no necesita el cuadernillo para saber qué respondió."),
        conteo=conteo,
    )
    assert sum(t[1] for t in C7["tiempos"]) == 120
    act = (f"Pones las claves a la vista (proyectadas o en el tablero; verifica las de las tres más falladas "
           f"resolviéndolas antes, no las copies sin mirar) y nombras la más fallada. Cada uno, con «Mi hoja "
           f"de respuestas» abierta (página {pag}), marca «acerté» donde su letra coincide con la clave y "
           f"cuenta los aciertos por {conteo}.")
    if previo:
        act = previo + " " + act
    textos = [
        act,
        "Modelas en el tablero la pregunta más fallada del grupo y en voz alta: qué le piden, dónde se "
        "pierde quien falla y cómo se resuelve con la estrategia del área. El grupo mira y anota; nadie "
        "llena nada todavía.",
        f"Cada uno llena «Mis resultados»: los aciertos por {conteo}, el puntaje y el nivel (con la regla "
        f"que escribiste en el tablero) y su meta, que copia de la portada del área. Después escoge sus "
        f"tres errores más caros y llena en cada tarjeta el n.º y por qué falló. Pasas por los puestos "
        f"mirando el «por qué», no la letra.",
        f"La dinámica «{dinamica['nombre']}» ({dinamica['formato']}) con el segundo de sus tres errores. "
        f"Cada uno escribe el resultado en SU tarjeta.",
        "En silencio, cada uno rehace el tercero de sus errores y llena «lo que hago distinto» de esa "
        "tarjeta. Es el dato de seguimiento de la clase.",
        "Cada uno lee en voz alta «lo que hago distinto» de uno de sus errores. Carita de salida y la "
        "portada del área con las ocho clases marcadas.",
    ]
    C8 = dict(
        titulo="Clase 8 · la devolución",
        sub=f"Con las claves a la vista · «Mi simulacro», página {pag}",
        paginas=list(pags), rango=str(pag), hojas=1, preguntas_cuaderno=n,
        esquema=esq,
        reparto=dict(escoge=3, modela=1,
                     regla="Cada estudiante escoge sus tres errores más caros: las preguntas que falló y le "
                           "costaron más puntaje. El profe modela una sola, la más fallada del grupo, en "
                           "el tablero. Si alguien tiene menos de tres errores, escoge las que acertó "
                           "dudando."),
        por_simulacro=dict(paginas=1, preguntas=n, errores=3),
        dinamica=(dinamica["nombre"], 20, dinamica["pasos"], dinamica["entrena"],
                  dinamica.get("material", f"El cuaderno, en la página {pag}, y la pregunta a la vista")),
        formato=dinamica["formato"],
        fases=textos,
        no_hace=("No resuelve todas las preguntas del simulacro ni dicta las claves en lista: se trabaja la "
                 "más fallada y, cada uno, sus tres errores."),
        revisa=("Lo que revisas en cada tarjeta de error: que estén el n.º, el «por qué fallé» marcado y "
                "«lo que hago distinto» escrito como una acción, no como la respuesta. Una tarjeta con solo "
                "el n.º no cuenta."),
        alcance=(f"El cuaderno trae una sola página de simulacro (la {pag}). El análisis pregunta por "
                 f"pregunta no se hace en clase: queda en la «Guía del simulacro», un cuadernillo aparte "
                 f"que el estudiante trabaja después, por su cuenta."),
    )
    return C7, C8


# ─────────────────────────────── el dibujo ───────────────────────────────
def _caja(b, x, y, w, h, c, bg, ln):
    b.append(rect(x, y, w, h, bg, r=18, stroke=ln, sw=2.2))
    b.append(rect(x + 14, y + 16, 5, h - 32, c, r=3))


def hoja(b, y, C7, C8, col, bg, ln, seccion, nota):
    """Cuerpo de la hoja «Clases 7 y 8», debajo de la cabecera. Devuelve el y final (tope 2470)."""
    COL_FASE[0] = col
    y = nota(b, M, y, CW, C7["que_es"] + " En la clase 8, con las claves a la vista, cada uno saca su puntaje "
             f"y escoge sus tres errores más caros en esa misma página ({C8['rango']}).", ORO, ORO_BG, ORO_LN,
             "Qué cambió: el simulacro es una sola página del cuaderno", 22) + 26

    # ── clase 7: los 120 minutos a la izquierda, lo que registra el profe a la derecha
    wl = 1130
    wr = CW - wl - 20
    x2 = M + wl + 20
    filas = []
    reloj = 0
    for nom, mins, txt in C7["tiempos"]:
        filas.append((reloj, reloj + mins, nom, wrap_px(txt, 20, wl - 300)))
        reloj += mins
    alto_l = 104 + sum(max(2, len(l)) * 28 + 22 for *_, l in filas)
    alto_r = 104 + sum(len(wrap_px(r_, 20, wr - 96)) * 28 + 16 for r_ in C7["registra"])
    alto = max(alto_l, alto_r) + 8
    _caja(b, M, y, wl, alto, ROJO, ROJO_BG, ROJO_LN)
    b.append(T(M + 40, y + 48, [C7["titulo"]], 26, ROJO, weight="700"))
    b.append(T(M + 40, y + 80, [C7["sub"]], 19, GRAY, style="italic"))
    yy = y + 104
    for a_, b_, nom, lin in filas:
        b.append(T(M + 40, yy + 22, [f"{a_:02d}'–{b_:02d}'"], 20, ROJO, weight="700"))
        b.append(T(M + 40, yy + 50, [nom], 17, GRAY))
        parrafo_j(b, M + 270, yy, " ".join(" ".join(l) for l in lin), wl - 300, 20, INK, lh=28)
        yy += max(2, len(lin)) * 28 + 22
    b.append(rect(x2, y, wr, alto, "white", r=18, stroke=ROJO_LN, sw=2.2))
    b.append(rect(x2 + 14, y + 16, 5, alto - 32, ROJO, r=3))
    b.append(T(x2 + 40, y + 48, ["Qué registras tú"], 24, ROJO, weight="700"))
    b.append(T(x2 + 40, y + 80, ["esto no lo ve el estudiante"], 19, GRAY, style="italic"))
    yy = y + 100
    for r_ in C7["registra"]:
        b.append(checkbox(x2 + 40, yy + 6, 12, ROJO))
        yy = parrafo_j(b, x2 + 76, yy, r_, wr - 96, 20, INK, lh=28) + 16
    y += alto + 24

    # ── clase 8: cómo se escogen y el reparto de los 120 minutos
    _caja_h = 0
    xt0 = M + 172 + max(tw(f[0], 19, "700") for f in FASES_NOM) + 30
    filas8 = [(nom, mins, wrap_px(txt, 20, M + CW - 30 - xt0)) for (nom, mins), txt in zip(FASES_NOM, C8["fases"])]
    esc = C8["reparto"]["regla"]
    l_esc = wrap_px(esc, 20, CW - 90)
    alto8 = 116 + len(l_esc) * 28 + 18 + sum(len(l) * 28 + 16 for *_, l in filas8) + 6
    _caja(b, M, y, CW, alto8, VERDE, VERDE_BG, VERDE_LN)
    b.append(T(M + 40, y + 48, [C8["titulo"]], 26, VERDE, weight="700"))
    b.append(T(M + 40, y + 80, [C8["sub"] + " · tres errores por estudiante, en una sola página"],
               19, GRAY, style="italic"))
    yy = parrafo_j(b, M + 40, y + 96, esc, CW - 90, 20, INK, lh=28, weight="700") + 18
    reloj = 0
    xn = M + 172                                    # columna del nombre de la fase
    xt = xn + max(tw(f[0], 19, "700") for f in FASES_NOM) + 30
    for i, (nom, mins, lin) in enumerate(filas8):
        c = COL_FASE[i]
        h = len(lin) * 28
        b.append(rect(M + 40, yy - 2, 6, h + 4, c, r=3))
        b.append(T(M + 62, yy + 21, [f"{reloj:02d}'–{reloj + mins:03d}'" if reloj + mins >= 100
                                     else f"{reloj:02d}'–{reloj + mins:02d}'"], 19, c, weight="700"))
        b.append(T(xn, yy + 21, [nom], 19, INK, weight="700"))
        parrafo_j(b, xt, yy, " ".join(" ".join(l) for l in lin), M + CW - 30 - xt, 20, INK, lh=28)
        reloj += mins
        yy += h + 16
    y += alto8 + 24

    # ── el esquema, pieza por pieza
    y = seccion(b, y, f"La página del simulacro, pieza por pieza · página {C8['rango']}")
    wp = 380
    for pieza, txt in C8["esquema"]:
        lin = wrap_px(txt, 20, CW - wp - 50)
        h = max(52, 18 + len(lin) * 27)
        b.append(rect(M, y, CW, h, "white", r=12, stroke=ln, sw=1.8))
        b.append(rect(M + 10, y + 9, 4, h - 18, col, r=2))
        b.append(T(M + 32, y + h / 2 + 7, [pieza], 20, col, weight="700"))
        assert tw(pieza, 20, "700") < wp - 40, f"la pieza no cabe: {pieza}"
        parrafo_j(b, M + wp, y + (h - len(lin) * 27) / 2 - 4, txt, CW - wp - 50, 20, INK, lh=27)
        y += h + 6
    lin = wrap_px(C8["revisa"], 19, CW - 40)
    y = parrafo_j(b, M + 20, y + 4, C8["revisa"], CW - 40, 19, GRAY, style="italic", lh=26) + 22

    # ── la dinámica de socialización
    nom_d, min_d, pasos_d, entrena_d, _ = C8["dinamica"]
    anc = (CW - 100) / 2
    lin_p = sum(len(wrap_px(p_, 20, anc - 60)) for p_ in pasos_d)
    l_ent = wrap_px(entrena_d, 20, anc - 20)
    h = 116 + max(lin_p * 28 + len(pasos_d) * 10, len(l_ent) * 28 + 30) + 14
    _caja(b, M, y, CW, h, MORADO, MORADO_BG, MORADO_LN)
    b.append(T(M + 44, y + 50, [f"Dinámica de la devolución · {nom_d}"], 25, MORADO, weight="700"))
    b.append(T(M + 44, y + 82, [f"{min_d} min · {C8['formato']} · registro individual, cada uno en su tarjeta"],
               19, GRAY, style="italic"))
    xr = M + 60 + anc + 40
    b.append(T(xr, y + 82, ["QUÉ ENTRENA"], 16, MORADO, weight="700", ls=1.3))
    yp = y + 100
    for p_ in pasos_d:
        b.append(f'<circle cx="{M+56}" cy="{yp+16}" r="5" fill="{MORADO}"/>')
        yp = parrafo_j(b, M + 78, yp, p_, anc - 60, 20, INK, lh=28) + 10
    parrafo_j(b, xr, y + 100, entrena_d, anc - 20, 20, INK, lh=28)
    y += h + 20

    y = nota(b, M, y, CW, C8["alcance"], col, bg, ln, "Y el análisis pregunta por pregunta", 21)
    return y
