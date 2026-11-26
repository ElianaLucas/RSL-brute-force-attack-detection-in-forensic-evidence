import sys, json, re, csv, random, collections
sys.stdout.reconfigure(encoding="utf-8")
import openpyxl
S, SRC, DST, CSVP = sys.argv[1:5]
F = "2026-11-17"
wb = openpyxl.load_workbook(SRC)
R = json.load(open(S + "/fases.json", encoding="utf-8"))
log = collections.Counter()

# ================= FASE 3: 175 sin texto completo, con título y resumen =================
T = wb["05_Elegibilidad_TC"]
rows = {T[f"A{r}"].value: r for r in range(5, 605) if T[f"A{r}"].value}
TCOL = {k: i for i, k in enumerate(["I1","I2","I3","I4","I5","I6","E1","E2","E3","E4","E5","E6","E7","E8"], start=5)}
dres = {}
for l in open(S + "/tc_resumen.txt", encoding="utf-8"):
    if l.strip():
        i, d, t, j = l.rstrip("\n").split("|", 3); dres[i] = (d, t, j)
pend = [r["Article_ID"] for r in csv.DictReader(open(CSVP, encoding="utf-8-sig")) if r["Descargado"] == "No"]
assert len(pend) == 175
TAG = " [Evaluado con título y resumen por falta de acceso al texto completo (ajuste A17); Lucas, 2026-11-17, con asistencia de IA (Claude).]"
E5J = "El resumen no permite verificar un resultado desagregado para la fuerza bruta (I3) ni una métrica (I6), y no hay texto completo. Se excluye por E5 (no recuperado)."
for i in pend:
    r = rows[i]; assert T[f"C{r}"].value is None, i
    d, t, j = dres.get(i, ("EX", "E5", E5J))
    v = {"I1":"Sí","I2":"Sí","I3":"Sí","I4":"Sí","I5":"Sí","I6":"Sí","E1":"No","E2":"No","E3":"No","E4":"No","E5":"No","E6":"No","E7":"No","E8":"No"}
    if d == "IN":
        if t == "cual": v["I3"] = "?"
        if i == "R0835": v["I4"] = "?"
        U, V = "Incluir", None
    else:
        U = "Excluir"
        if t == "E5": v["E5"] = "Sí"; v["I3"] = "?"; v["I6"] = "?"; V = "E5"
        elif t == "E6": v["E6"] = "Sí"; v["I5"] = "No"; V = "E6"
        elif t == "E7": v["E7"] = "Sí"; v["I3"] = "No"; V = "E7"
        elif t == "I5": v["I5"] = "No"; V = None
    for k, col in TCOL.items(): T.cell(r, col).value = v[k]
    T[f"C{r}"] = "No recuperado"
    T[f"D{r}"] = "Sin texto completo: es de pago o no se descargó, y no hay acceso institucional. El 2026-11-17 la autora decidió no esperar las solicitudes a la biblioteca y a los autores y evaluar con título y resumen (A17)."
    T[f"S{r}"] = "Resumen"; T[f"U{r}"] = U; T[f"V{r}"] = V
    T[f"W{r}"] = j + TAG; T[f"X{r}"] = "Lucas"; T[f"Y{r}"] = F
    log[f"05 {U} {V or ''} {t if d=='IN' else ''}"] += 1

# ================= FASE 4: instrumento (07) =================
Q = wb["07_Instrumento_calidad"]
GUIA = {
 "QA01": ("Objetivo o aporte enunciado explícitamente en la introducción.", "Objetivo solo implícito (en el resumen o en el título).", "No se enuncia objetivo."),
 "QA04": ("El modelo se describe con arquitectura e hiperparámetros (al menos cuatro menciones de configuración).", "Se nombra el algoritmo con una configuración mínima.", "Solo se nombra la técnica."),
 "QA06": ("Las métricas se definen con fórmula (TP, FP, TN, FN).", "Las métricas se nombran sin definirse.", "No se indican métricas."),
 "QA07": ("Reporta métricas sensibles al desbalance (F1, recall, MCC o macro) o por clase.", "Solo exactitud global.", "Sin métricas pertinentes."),
 "QA09": ("El dataset se nombra y se cuantifica (número de flujos, registros o paquetes).", "Se nombra el dataset sin tamaño.", "No se describe el origen de los datos."),
 "QA13": ("Se describe el esquema de validación (división entrenamiento y prueba, validación cruzada o conjunto externo).", "—", "No se describe la validación."),
 "QA18": ("Controla la fuga de datos o los duplicados (división temporal o por grupos, deduplicación o estratificación).", "Solo trata el desbalance (SMOTE, pesos o muestreo).", "No controla los factores de confusión."),
 "QA23": ("Presenta errores o clases mal detectadas en los resultados (confusiones, falsos negativos o bajo desempeño).", "—", "Solo informa resultados favorables."),
 "QA27": ("Compara con trabajos previos o con el estado del arte en resultados o discusión.", "—", "No compara."),
 "QA30": ("Tiene una sección o párrafo de limitaciones o amenazas a la validez.", "Solo menciona trabajo futuro.", "No discute la validez."),
}
NOAP = {"QA02": "Redundante con QA07 (pertinencia de las medidas).", "QA03": "Los estudios de detección no justifican el tamaño de la muestra; se evalúa en QA09.",
        "QA05": "Redundante con QA06 y QA09.", "QA08": "No aplica a experimentos sobre datasets fijos.", "QA10": "Todos los estudios usan características numéricas de tráfico.",
        "QA11": "No hay participantes humanos.", "QA12": "Redundante con QA09.", "QA14": "El software rara vez se reporta y no afecta la validez de la detección.",
        "QA15": "No se usan pruebas estadísticas inferenciales.", "QA16": "Redundante con QA01.", "QA17": "No hay sistemas de puntuación (escalas).",
        "QA19": "No es verificable de forma sistemática.", "QA20": "Cubierto por QA18 (sesgo del dataset).", "QA21": "Redundante con QA01 y QA07.", "QA22": "Redundante con QA27 y QA30.",
        "QA24": "No se usan pruebas de significancia.", "QA25": "No hay hallazgos nulos que interpretar.", "QA26": "No es verificable de forma objetiva.", "QA28": "Redundante con QA27.", "QA29": "Cubierto por la síntesis (RQ6)."}
for r in range(5, 35):
    it = Q[f"A{r}"].value
    if it in GUIA:
        Q[f"E{r}"] = "Cuantitativo: APLICA (piloto 2026-11-17, A18)"
        Q[f"F{r}"], Q[f"G{r}"], Q[f"H{r}"] = GUIA[it]
    else:
        Q[f"E{r}"] = "NO APLICA (piloto 2026-11-17, A18): " + NOAP[it]

# ================= 08 y 09 =================
C8 = wb["08_Calidad"]; r = 5
for i in sorted(R):
    for it, resp, pg, note in R[i]["q"]:
        assert C8[f"A{r}"].value is None
        C8[f"A{r}"] = i; C8[f"B{r}"] = it; C8[f"D{r}"] = resp; C8[f"F{r}"] = pg or "NR"
        C8[f"G{r}"] = "Lucas"; C8[f"H{r}"] = F
        C8[f"I{r}"] = ((note + ". ") if note else "") + ("Evaluado solo con el resumen (A17)." if R[i]["nivel"] == "TA" else "Puntuación asistida por IA con la regla de 07 (A18).")
        r += 1
log["08 filas"] = r - 5
C9 = wb["09_Calidad_resumen"]
for k, i in enumerate(sorted(R)): C9[f"A{5 + k}"] = i
log["09 estudios"] = len(R)

# ================= FASE 5: extracción (11) =================
X = wb["11_Extraccion"]
VAL = re.compile(r"(F1|F|precisión|recall|exactitud|AUC|AUPRC|TPR|FPR|FAR|MCC|tasa de detección|reducción de costo)[^0-9;]{0,25}?(\d+(?:[.,]\d+)?\s?%?)", re.I)
def valores(j):
    j = re.sub(r"\b(pp?\.|Tablas?|Figs?\.)\s?[\dIVX]+(\s?[-,y]\s?[\dIVX]+)*", "", j)
    v = [f"{m.group(1)}={m.group(2).strip()}" for m in VAL.finditer(j)]
    return "; ".join(dict.fromkeys(v)) or "NR (resultado cualitativo)"
for k, i in enumerate(sorted(R)):
    r = 5 + k; x = R[i]["x"]; rr = R[i]
    X[f"A{r}"] = i
    for col, src in (("B", "D"), ("C", "F"), ("D", "G"), ("E", "H")):
        X[f"{col}{r}"] = f"=IFERROR(INDEX('03_Registros'!${src}:${src},MATCH($A{r},'03_Registros'!$A:$A,0)),\"\")"
    for col, fld in (("F","Protocolo"),("G","Tipo_ataque"),("H","Contexto_aplicacion"),("I","Datos_origen"),("J","Datos_nombre_tamano"),("K","Datos_anio"),
                     ("L","Fuente_evidencia"),("M","Preservacion_forense"),("N","Intervencion_tecnica"),("O","Intervencion_detalle"),("P","Linea_base_tipo"),
                     ("Q","Metricas"),("T","Esquema_validacion"),("U","Tratamiento_desbalance"),("V","Reproducibilidad"),("X","Aporte"),("Y","Limitacion"),
                     ("Z","Vacio"),("AA","Tipo_vacio"),("AB","Evidencia_paginas")):
        X[f"{col}{r}"] = x[fld]
    X[f"R{r}"] = valores(rr["just"])
    X[f"S{r}"] = "NR"
    X[f"W{r}"] = rr["just"] + (f" ({rr['pg']})" if rr["nivel"] == "TC" else " (Resumen)")
    X[f"AC{r}"] = f"=IFERROR(INDEX('09_Calidad_resumen'!$I:$I,MATCH($A{r},'09_Calidad_resumen'!$A:$A,0)),\"\")"
    X[f"AD{r}"] = f"=IFERROR(INDEX('09_Calidad_resumen'!$H:$H,MATCH($A{r},'09_Calidad_resumen'!$A:$A,0)),\"\")"
    X[f"AE{r}"] = f"=IFERROR(INDEX('09_Calidad_resumen'!$J:$J,MATCH($A{r},'09_Calidad_resumen'!$A:$A,0)),\"\")"
    X[f"AF{r}"] = "Lucas (asistido por IA, A19)" if rr["nivel"] == "TC" else "Lucas (desde el resumen, A17)"
    X[f"AG{r}"] = F
log["11 estudios"] = len(R)

# ================= 12: codificación =================
SUB = [("Desbalance de clases", r"imbalanc|minorit|desbalance|SMOTE"), ("Datasets sintéticos o antiguos", r"synthetic|outdated|old dataset|laboratory|simulated|sintétic"),
       ("Generalización entre datasets o entornos", r"generali|cross-dataset|unseen|real-world|drift|another dataset|entre días|entornos"),
       ("Tiempo real y recursos limitados", r"real-time|latency|edge|resource|lightweight|computational|tiempo real"),
       ("Explicabilidad", r"explainab|interpretab|SHAP|LIME"), ("Tráfico cifrado", r"encrypt|TLS|HTTPS|cifrad"),
       ("Fuga de datos y validez de la evaluación", r"leakage|duplicate|overfit|sobreajuste|fuga"), ("Ataques adversariales", r"adversarial"),
       ("Privacidad y aprendizaje federado", r"federated|privacy|federad"), ("Clase de fuerza bruta difícil de detectar", r"misclassif|difícil|confus|bajo|0,00|F1 = 0|recall del 28|solo en el 0")]
def subcat(t):
    for name, pat in SUB:
        if re.search(pat, t, re.I): return name
    return "General"
Z = wb["12_Codificacion"]; r = 5; n = 1; nuevas = set()
def frag(i, pag, txt, rq, cat, resp):
    global r, n
    sc = subcat(txt); nuevas.add(sc)
    Z[f"A{r}"] = f"F{n:04d}"; Z[f"B{r}"] = i; Z[f"C{r}"] = pag; Z[f"D{r}"] = txt[:600]; Z[f"E{r}"] = rq
    Z[f"F{r}"] = cat; Z[f"G{r}"] = sc; Z[f"H{r}"] = resp
    Z[f"I{r}"] = "Fragmento seleccionado con asistencia de IA (A19); categoría inductiva asignada por palabras clave; verificar."
    r += 1; n += 1
def pgof(field, ev):
    m = re.search(field + r":(p\.\d+)", ev); return m.group(1) if m else "NR"
for i in sorted(R):
    rr = R[i]; x = rr["x"]
    frag(i, rr["pg"] if rr["nivel"] == "TC" else "Resumen", rr["just"], "RQ4", "Desempeño de la detección de fuerza bruta", "Medido" if rr.get("tipo") != "cual" else "Afirmado")
    if x["Limitacion"] not in ("NR",) and rr["nivel"] == "TC":
        frag(i, pgof("Limitacion", x["Evidencia_paginas"]), x["Limitacion"], "RQ5", "Limitaciones y amenazas a la validez", "Afirmado")
    if x["Vacio"] not in ("NR",) and rr["nivel"] == "TC":
        frag(i, pgof("Vacio", x["Evidencia_paginas"]), x["Vacio"], "RQ6", "Vacíos y líneas futuras", "Afirmado")
    if x["Preservacion_forense"] in ("Sí", "Parcial"):
        frag(i, pgof("Preservacion_forense", x["Evidencia_paginas"]), f"El estudio trata la evidencia forense o su integridad (Preservacion_forense = {x['Preservacion_forense']}).", "RQ3", "Fuentes de evidencia y trazabilidad forense", "Inferido")
log["12 fragmentos"] = n - 1

# ================= 06: submuestras (solo revisor 1) =================
A = wb["06_Acuerdo"]
r = 5
while A[f"A{r}"].value: r += 1
rng = random.Random(2026)
evaluados = sorted(i for i in rows if T[f"C{rows[i]}"].value == "Recuperado")
k_tc = max(10, round(0.2 * len(evaluados))); sub_tc = sorted(rng.sample(evaluados, k_tc))
k_cal = max(10, round(0.2 * len(R))); sub_cal = sorted(rng.sample(sorted(R), k_cal))
for i in sub_tc:
    A[f"A{r}"] = "TC"; A[f"B{r}"] = i; A[f"C{r}"] = T[f"U{rows[i]}"].value
    A[f"G{r}"] = "Revisor 1 (Lucas) registrado el 2026-11-17. Revisor 2 (tutor, Velastegui): PENDIENTE, revisión ciega del texto completo sin ver 05!U-W."
    T[f"Z{rows[i]}"] = "Sí"; r += 1
for i in sub_cal:
    A[f"A{r}"] = "CAL"; A[f"B{r}"] = i; A[f"C{r}"] = R[i]["banda"]
    A[f"G{r}"] = "Revisor 1 (Lucas, banda calculada en 09) registrado el 2026-11-17. Revisor 2 (tutor): PENDIENTE, puntuar los 10 ítems de 07 sin ver 08."
    r += 1
log["06 TC"] = len(sub_tc); log["06 CAL"] = len(sub_cal)

# ================= 14: ajustes =================
J = wb["14_Ajustes_protocolo"]
def aj(row, id_, etapa, h, a, sec):
    assert J[f"A{row}"].value in (id_, None) and J[f"B{row}"].value is None, row
    J[f"A{row}"] = id_; J[f"B{row}"] = F; J[f"C{row}"] = etapa; J[f"D{row}"] = h; J[f"E{row}"] = a; J[f"F{row}"] = sec; J[f"G{row}"] = "Propuesto"
aj(21, "A17", "Texto completo",
   "La autora no tiene acceso a 128 artículos de pago y decidió no esperar las solicitudes a la biblioteca y a los autores previstas en A15, que no llegaron a enviarse. Los 175 registros sin texto completo se evalúan con título y resumen, como en la idea original de la revisión. Es una desviación de E5, que exige registrar esos intentos.",
   "Los 175 quedan con C = «No recuperado» y evidencia «Resumen». Se incluyen (U = Incluir; 55 registros) solo si el resumen permite verificar I3 (estudio centrado en la fuerza bruta, o resultado o afirmación explícita para la clase) e I6 (alguna métrica). En 26 casos el resultado es solo cualitativo (I3 = «?»). Se excluyen por contenido cuando el resumen lo muestra (E6 1, E7 1, I5 3) y por E5 cuando no es verificable (115). "
   "Los incluidos por resumen se evalúan en calidad con la misma escala, pero los ítems no verificables quedan como «No claro», así que caen en banda Baja y solo entran en el análisis total (sensibilidad), nunca en el principal. En PRISMA se informan aparte: no recuperados 175, de los cuales 55 se incluyen con evidencia de nivel de resumen.",
   "05_Elegibilidad_TC (C, D, S, U-Y); 08-11; 13_PRISMA")
aj(22, "A18", "Calidad",
   "Kitchenham y Charters (2007, p. 23) desaconsejan usar los 30 ítems. El piloto se hizo sobre el corpus completo (134 incluidos) y la puntuación se aplicó con asistencia de IA.",
   "Se retienen 10 ítems pertinentes para estudios de detección con ML (QA01, QA04, QA06, QA07, QA09, QA13, QA18, QA23, QA27 y QA30), con la guía Sí/Parcial/No de 07!F-H; los otros 20 se marcan como NO APLICA con su motivo. "
   "Para los 79 de texto completo, la respuesta y la página salen de reglas operativas aplicadas al texto del PDF (búsqueda de evidencias por ítem); para los 55 de resumen, de su resumen. La autora revisa, y el tutor puntúa una submuestra ciega del 20 % (06, CAL).",
   "07_Instrumento_calidad; 08_Calidad; 09_Calidad_resumen; 06_Acuerdo")
aj(23, "A19", "Extracción",
   "La extracción de 134 estudios se hizo con asistencia de IA: identificación de datasets, protocolos, modelos, métricas, validación, desbalance y reproducibilidad por patrones en el texto, con página. Los valores de la clase de fuerza bruta se toman de la justificación de elegibilidad, que lleva página.",
   "Columna Verificado_por (11!AH) vacía hasta la revisión humana. Limitaciones conocidas: puede listar datasets que solo se citan en tablas comparativas, y el protocolo queda NR cuando el texto no lo nombra (por ejemplo, la DictionaryBruteForce de CICIoT2023). "
   "En 11 se añadieron fórmulas para B-E (desde 03) y AC-AE (desde 09), que la hoja anunciaba como columnas verdes pero no tenían. 12_Codificacion: categorías deductivas por RQ; subcategorías inductivas nuevas: " + "; ".join(sorted(nuevas)) + ".",
   "10_Diccionario; 11_Extraccion; 12_Codificacion")
wb.calculation.fullCalcOnLoad = True
wb.save(DST)
for k, v in sorted(log.items()): print(k, v)


