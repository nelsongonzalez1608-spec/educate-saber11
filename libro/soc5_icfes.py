#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sociales y Ciudadanas · Misión 5 · entrenamiento ICFES · páginas 127 y 131.

Las cuatro preguntas salen del cuadernillo oficial Saber 11 «2016-1 · Examen de Estado ·
Segunda sesión», cuadernillo ABD (encabezado «Saber 11 - 116 - B10O - ABD · 2a. sesión»),
sección Sociales y Ciudadanas. Fotocopia en Drive: «1. CUADERNILLOS ICFES» /
«2016-2 SEGUNDA SESION.pdf» (el nombre del archivo dice 2016-2, la portada dice 2016-1).
Número de ítem leído en la página. Membrete (regla 7, Nelson 10 nov):
siempre «Pregunta Saber 11».

Retomado el 2 dic (Nelson: «esos textos son genuinos y no son problema»): el texto de Molano, ítems 9 y 12 de la
misma sección (del 7 se pierden las opciones C y D en la fotocopia; el 8, 10 y 11 no encajan con estas estrategias).
Sigue descartado el 24 (la opción que parece correcta dice «No» y da una razón de «Sí»).

Claves verificadas (resueltas a mano, no copiadas de un solucionario):

    QA · ítem 5  · D   (pobreza y zonas de riesgo · por qué allí)          estrategia 1
    QB · ítem 6  · D   (los caminos reales · qué está en conflicto)        estrategia 2
    QC · ítem 9  · A   (Molano · el billón a la reforestación)              estrategia 3
    QD · ítem 12 · C   (Molano · campesinos, ganadería, cultivos · uso del suelo)  estrategia 4
"""
from soc5 import *   # noqa: F401,F403  (configura la misión y EST)

F = "Pregunta Saber 11"


# ───────── QA · ítem 5 ─────────
def ii1(b, x, y, w, h):
    c = VE
    yy = titulo_instr(b, x, y, "La orilla, la ladera y el centro: quién llega a cada lugar", c,
                      "Para cada lugar marca qué tanto riesgo tiene y escribe qué necesitaría una familia para vivir "
                      "allí. La pregunta no pide qué tiene de bueno el lugar: pide por qué terminan ahí.")
    x0, ww = x + 22, w - 44
    zw = (ww - 40) / 3
    for k, rt in enumerate(("LA ORILLA DEL RÍO", "LA LADERA EMPINADA", "EL CENTRO PLANO Y FIRME")):
        bx = x0 + k * (zw + 20)
        caja(b, bx, yy, zw, 160, c, r=14)
        rot(b, bx + 18, yy + 30, rt, c, size=14)
        b.append(T(bx + 18, yy + 64, ["riesgo:"], 15, GRAY))
        for j, lab in enumerate(("alto", "bajo")):
            b.append(checkbox(bx + 84 + j * 100, yy + 48, s=10, c=c))
            b.append(T(bx + 110 + j * 100, yy + 64, [lab], 15, GRAY))
        pista(b, bx + 18, yy + 100, "para vivir aquí, una familia necesita…", size=14)
        renglon(b, bx + 18, yy + 138, bx + zw - 18)
    yy += 176
    return trampa(b, x0, yy, ww, "Una razón que querría cualquier familia no explica nada:",
                  "si lo que dice una opción le sirve igual a una familia rica, no explica por qué las familias "
                  "pobres son las que terminan en la orilla y en la ladera. Busca lo que sale de la definición de "
                  "pobreza que da el texto.", c)


# ───────── QB · ítem 6 ─────────
def ii2(b, x, y, w, h):
    c = AZ
    yy = titulo_instr(b, x, y, "Un camino real con un dueño de cada lado", c,
                      "Un conflicto necesita dos lados que choquen. Escribe qué gana uno y qué pierde el otro, con las "
                      "palabras del texto.")
    x0, ww = x + 22, w - 44
    half = (ww - 150) / 2
    for k, (rt, ps) in enumerate((("LA GOBERNACIÓN", "con el proyecto, el departamento gana…"),
                                  ("ALGUNOS HABITANTES", "con el proyecto, ellos pierden…"))):
        bx = x0 + k * (half + 150)
        caja(b, bx, yy, half, 112, c, r=14)
        rot(b, bx + 20, yy + 30, rt, c)
        pista(b, bx + 20, yy + 56, ps)
        renglon(b, bx + 20, yy + 92, bx + half - 20)
    mx = x0 + half + 75
    b.append(f'<path d="M {mx - 50} {yy + 100} L {mx - 18} {yy + 56} L {mx + 18} {yy + 56} L {mx + 50} {yy + 100}" '
             f'fill="none" stroke="{c}" stroke-width="2.4" stroke-dasharray="6,6"/>')
    b.append(T(mx, yy + 40, ["el camino"], 14, GRAY, style="italic", anchor="middle"))
    yy += 128
    return frase_hueco(b, x0, yy, ww, "Chocan ______________________ y ______________________ .", c)


# ───────── QC · ítem 9 (texto de Molano) ─────────
def ii3(b, x, y, w, h):
    c = MO
    yy = titulo_instr(b, x, y, "El billón: de la indemnización a las cuencas", c,
                      "La propuesta mueve un dinero de un lugar a otro. Sigue el movimiento en tres saltos: qué se "
                      "hace con el billón, a quién le deja de llegar y qué pasa entonces con su recuperación.")
    x0, ww = x + 22, w - 44
    bw = (ww - 2 * 60) / 3
    for k, (rt, ps) in enumerate((("1 · LA MEDIDA", "el billón se usa para…"),
                                  ("2 · A QUIÉN SE LO QUITA", "los gremios ya no reciben…"),
                                  ("3 · EL EFECTO NEGATIVO", "entonces, en su recuperación…"))):
        bx = x0 + k * (bw + 60)
        caja(b, bx, yy, bw, 104, c, r=14)
        rot(b, bx + 18, yy + 28, rt, c, size=14)
        pista(b, bx + 18, yy + 52, ps, size=14)
        renglon(b, bx + 18, yy + 88, bx + bw - 18)
        if k < 2:
            b.append(hand_arrow(bx + bw + 8, yy + 52, bx + bw + 52, yy + 52, c, sw=2.6, bend=0, head=12))
    yy += 118
    return frase_hueco(b, x0, yy, ww, "El impacto negativo cae sobre ______________________ porque ______________________ .", c)


# ───────── QD · ítem 12 (texto de Molano) ─────────
def ii4(b, x, y, w, h):
    c = RO
    yy = titulo_instr(b, x, y, "A quién nombra el autor, y qué los junta", c,
                      "El autor enumera a varios. Una enumeración casi nunca es un azar: escribe qué hace cada uno, "
                      "según el texto, y mira qué se repite.")
    x0, ww = x + 22, w - 44
    n = 5
    gap = 14
    bw = (ww - (n - 1) * gap) / n
    for k, rt in enumerate(("LOS CAMPESINOS", "LA GANADERÍA", "LOS AZUCAREROS", "LOS ARROCEROS", "LOS PAPEROS")):
        bx = x0 + k * (bw + gap)
        caja(b, bx, yy, bw, 96, c, r=12)
        rot(b, bx + 14, yy + 26, rt, c, size=13)
        pista(b, bx + 14, yy + 50, "qué hace…", size=13)
        renglon(b, bx + 14, yy + 82, bx + bw - 14)
    yy += 108
    return frase_hueco(b, x0, yy, ww, "El autor los junta porque todos ______________________ ; eso se llama ______________________ .", c)


def datos_pregunta(texto):
    def _d(b, x, y, w):
        svg, y2 = TJ(x, y + 4, texto, w, 20, INK, weight="700", lh=28)
        b.append(svg)
        return y2
    return _d


QA = dict(est=1, comp="Pensamiento reflexivo y sistémico", f=F,
          e="La pobreza puede entenderse como la privación de los recursos económicos para satisfacer las "
            "necesidades básicas como alimentación, salud, educación y vivienda dignas y está, generalmente, "
            "asociada con la carencia de capacidades para lograr una participación satisfactoria en los procesos "
            "sociales, políticos, cívicos y culturales. Distintas evidencias muestran que, debido a estas "
            "características, las poblaciones en condición de pobreza son más vulnerables ante los desastres "
            "naturales.",
          datos=datos_pregunta("¿Por cuál de las siguientes razones las poblaciones pobres tienden a instalarse "
                               "en áreas de mayor riesgo de desastre natural?"),
          o=["Porque les permite estar cerca de sus lugares de trabajo y de sus familias.",
             "Porque allí tienen facilidades de acceso a servicios de educación y salud.",
             "Porque en esas áreas pueden tener contacto permanente con la naturaleza.",
             "Porque el valor del suelo en estas áreas está acorde con su poder adquisitivo."],
          inst=ii1)
QB = dict(est=2, comp="Interpretación de perspectivas", f=F,
          e="La gobernación de un departamento tiene como proyecto recuperar los caminos reales de la época "
            "colonial que recorren varios municipios. Se propone que estos sean el eje de la promoción del "
            "departamento como destino turístico para caminantes y amantes de la naturaleza. Algunos habitantes de "
            "la zona dudan acerca de los beneficios de este proyecto, pues los caminos pasan por parte de sus "
            "tierras de cultivo y ganadería por tanto su recuperación y aprovechamiento implicaría expropiar estas "
            "tierras. Mencionan también que en los títulos de propiedad de sus tierras no hay nada que indique que "
            "una parte de sus terrenos sea pública. Adicionalmente, no ven que el turismo sea beneficioso para "
            "ellos.",
          datos=datos_pregunta("¿Qué aspectos de esta situación están en conflicto?"),
          o=["El interés de los gobernantes de desarrollar proyectos que beneficien a su región y el interés de "
             "los caminantes.",
             "La necesidad de proteger el medio ambiente y la naturaleza y la obligación de los gobernantes de "
             "proteger el patrimonio cultural.",
             "El desarrollo de la región como destino turístico y el incremento del poder político del gobernador.",
             "El desarrollo de una nueva fuente de ingresos para la región y una afectación en las tierras de los "
             "campesinos."],
          inst=ii2)
MOLANO = [
    "No es fácil mirar desde un bus el paisaje de “nuestro lindo país colombiano” […] (…). A hurtadillas, se ven ríos "
    "desbordados, carreteras caídas, pueblos inundados. El General Invierno castiga a los pobres que han sido "
    "obligados a vivir a orillas de ríos y carreteras, al pie de barrancos y sobre abismos. El agua se lleva las "
    "casas, ahoga las gallinas; las montañas sepultan barrios, escuelas, caminos, puentes. Con todo —dan ganas de "
    "llorar— los niños hacen toboganes en el barro, barcos en las ciénagas y juegan y ríen. Algunas mujeres lloran: "
    "van 136 muertos, 250.000 colombianos entre el agua y un millón de afectados. Los gremios también lloran: se nos "
    "ahogan las flores, los ingenios, hay 60.000 predios inundados y 40.000 vacas muertas. La SAC y Fedegán a dúo "
    "gritan: requerimos un billón de pesos para medio sobreaguar.",
    "Veinte carreteras están paralizadas, […] Juan Martín Caicedo opina que las desgracias que sufre el país por "
    "causa de las inundaciones se deben a la deforestación de las cordilleras […] Quizá quiso decir que la culpa la "
    "tienen los campesinos que briegan con el rastrojo para cosechar una arroba de maíz en las lomas. Pero quizá "
    "también quiso decir: Señores ganaderos, ¡con su pan se lo coman! La ganadería como ideal económico ha derribado "
    "montañas y abatido selvas para meter vacas; los azucareros, los arroceros, los paperos —y antes de su ruina, los "
    "algodoneros y los sorgueros— obligaron a los campesinos a treparse a las cordilleras. El saldo: montañas "
    "peladas que no retienen el agua y la botan como les llega a los cauces de quebradas y ríos. Los cauces se llenan "
    "y las aguas se enloquecen y se llevan a su paso lo que topan.",
    "Preparémonos para las epidemias de malaria y dengue cuando deje de llover. El billón de pesos que piden los "
    "gremios para indemnizarlos debería más bien ser invertido en reforestación de cuencas, siempre y cuando no sea "
    "con pinos para Cartón de Colombia.",
]


def datos_molano(texto):
    """El texto de Molano completo (3 párrafos, letra de 18 unidades) y debajo la pregunta en negrilla."""
    def _d(b, x, y, w):
        yy = y
        for p in MOLANO:
            svg, yy = TJ(x, yy + 2, p, w, 18, INK, lh=25)
            b.append(svg)
            yy += 8
        b.append(T(x + w, yy + 12, ["Tomado de: El Espectador · «Con el agua al cuello», Alfredo Molano Bravo"], 15, GRAY,
                   style="italic", anchor="end"))
        svg, y2 = TJ(x, yy + 36, texto, w, 20, INK, weight="700", lh=28)
        b.append(svg)
        return y2
    return _d


QC = dict(est=3, comp="Pensamiento reflexivo y sistémico", f=F,
          e="Lee con calma el texto «Con el agua al cuello», de Alfredo Molano Bravo. Con él se responden esta "
            "pregunta y la siguiente.",
          datos=datos_molano("En la última oración del texto, Molano propone que «[e]l billón de pesos que piden los "
                             "gremios para indemnizarlos debería más bien ser invertido en reforestación de "
                             "cuencas». ¿Cuál de los siguientes puede ser un impacto negativo de esta propuesta?"),
          o=["Que los sectores productivos afectados por los estragos ambientales no reciban asistencia en su "
             "recuperación.",
             "Que los gremios inviertan estos recursos en políticas que continuarán afectando al medio ambiente.",
             "Que se usen recursos en una reforestación que no traería desarrollo económico alguno.",
             "Que se desborden los ríos y quebradas y aumenten las inundaciones en todo el territorio nacional."],
          inst=ii3)
QD = dict(est=4, comp="Pensamiento social", f=F,
          e="Con el mismo texto de Molano (el de la pregunta anterior): al querer identificar las causas del "
            "problema, el autor se refiere a los campesinos, a la ganadería, a los azucareros, arroceros y paperos.",
          datos=datos_pregunta("¿Qué concepto social describe mejor lo ilustrado en el texto?"),
          o=["La discriminación social.",
             "El desplazamiento forzado.",
             "El uso del suelo.",
             "El espacio público."],
          inst=ii4)


def build(pages=(127, 131)):
    return [hoja_icfes("soc5_i1", pages[0], QA, QB),
            hoja_icfes("soc5_i2", pages[1], QC, QD)]


if __name__ == "__main__":
    for f in build():
        print("ok", f)
