"""Fases 4 y 5: calidad (10 ítems de Kitchenham), extracción y codificación.
Salida: fases.json. Evidencia = página del PDF (texto completo) o 'Resumen' (nivel TA)."""
import sys, json, re, collections
sys.stdout.reconfigure(encoding="utf-8")
S = sys.argv[1]
C = {o["id"]: o for o in json.load(open(S + "/corpus816.json", encoding="utf-8"))}

# ---------------- decisiones ----------------
inc = {}   # id -> dict(nivel, just, pg)
for f in ("tc_decisiones.txt", "tc_decisiones2.txt"):
    for l in open(f"{S}/{f}", encoding="utf-8"):
        if not l.strip(): continue
        i, d, m, pg, j = l.rstrip("\n").split("|", 4)
        if d == "IN": inc[i] = {"nivel": "TC", "just": j, "pg": pg}
inc["R0079"] = {"nivel": "TC", "just": "Clase mqtt_bruteforce en clasificación multiclase con matriz de confusión (Fig. 3, p. 7); valores por clase solo en figura.", "pg": "pp. 6-7"}
for l in open(f"{S}/tc_resumen.txt", encoding="utf-8"):
    if not l.strip(): continue
    i, d, t, j = l.rstrip("\n").split("|", 3)
    if d == "IN": inc[i] = {"nivel": "TA", "just": j, "pg": "Resumen", "tipo": t}

# ---------------- utilidades de texto ----------------
REF = re.compile(r"\bReferences\b|\bREFERENCES\b|Bibliography")
def pages_of(i):
    if inc[i]["nivel"] == "TA":
        return None
    P = [re.sub(r"[\u2010-\u2015\u2212]", "-", re.sub(r"\s+", " ", p)) for p in json.load(open(f"{S}/txt/{i}.json", encoding="utf-8"))]
    n = len(P); refp = n + 1
    for p in range(n, n // 2, -1):
        if REF.search(P[p - 1]): refp = p; break
    return P[:refp - 1] if refp <= n else P
def find(P, pat, lo=0.0, hi=1.0, flags=re.I):
    """primera página (1-based) con coincidencia en el rango relativo [lo,hi]"""
    K = re.compile(pat, flags); n = len(P)
    for k, t in enumerate(P, 1):
        if (k - 1) / max(n, 1) < lo or (k - 1) / max(n, 1) > hi: continue
        m = K.search(t)
        if m: return k, m
    return None, None
def count(P, pat):
    K = re.compile(pat, re.I); return sum(len(K.findall(t)) for t in P)
def sent(t, m, L=260):
    a = t.rfind(". ", 0, m.start()); b = t.find(". ", m.end())
    s = t[a + 2 if a >= 0 else max(0, m.start() - 120): (b + 1) if b >= 0 else m.end() + 140]
    return (s[:L] + "…") if len(s) > L else s

# ---------------- catálogos ----------------
DS = [(r"CSE-?CIC-?IDS-?\s?2018|CIC-?IDS-?\s?2018", "CSE-CIC-IDS2018", 2018), (r"CIC-?IDS-?\s?2017|CICIDS\s?2017|CIC IDS 2017", "CICIDS2017", 2017),
      (r"CIC-?IoT-?\s?2023|CICIoT23|CIC IoT 2023", "CICIoT2023", 2023), (r"MQTT-?IoT-?IDS\s?2020", "MQTT-IoT-IDS2020", 2020),
      (r"MQTTset", "MQTTset", 2020), (r"MQTTEEB-?D", "MQTTEEB-D", 2024), (r"UNSW-?NB\s?15", "UNSW-NB15", 2015), (r"NSL-?KDD", "NSL-KDD", 2009),
      (r"TON_?-?IoT", "TON_IoT", 2020), (r"Edge-?IIoT", "Edge-IIoTset", 2022), (r"InSDN", "InSDN", 2020), (r"CIDDS-?001", "CIDDS-001", 2017),
      (r"IoT-?23", "IoT-23", 2020), (r"RT-?IoT\s?2022", "RT-IoT2022", 2022), (r"HIKARI", "HIKARI-2021", 2021), (r"CIC-?IoMT", "CIC-IoMT-2024", 2024), (r"IoT-?DIAD", "CIC-IoT-DIAD-2024", 2024),
      (r"MSCAD", "MSCAD", 2022), (r"ISCX\s?(IDS)?\s?2012", "ISCX2012", 2012), (r"Bot-?IoT", "BoT-IoT", 2019), (r"SNMP-?MIB", "SNMP-MIB", 2016),
      (r"MQTT Spectrum", "MQTT Spectrum", 2025), (r"KDD\s?(Cup)?\s?99", "KDD99", 1999), (r"CTU-?13", "CTU-13", 2014), (r"IEC 60870-5-104", "IEC104 (SCADA)", 2022),
      (r"NF-?UQ-?NIDS", "NF-UQ-NIDS", 2021), (r"IoTID20", "IoTID20", 2020), (r"WSN-?DS", "WSN-DS", 2016), (r"CIC-?DDoS\s?2019", "CICDDoS2019", 2019)]
FAM = [("Transformer o LLM", r"transformer|\bBERT\b|\bGPT|\bLLM|LLaMA|large language model|attention-based|self-attention|prompt engineering"),
       ("Refuerzo", r"reinforcement learning|\bDRL\b|\bDQN\b|Q-learning"),
       ("No supervisado", r"isolation forest|k-means|DBSCAN|one-class|OCSVM|unsupervised|autoencoder|\bVAE\b|clustering"),
       ("Ensamble", r"XGBoost|LightGBM|CatBoost|AdaBoost|gradient boosting|stacking|voting|ensemble|bagging"),
       ("Aprendizaje profundo", r"\bCNN\b|\bLSTM\b|\bGRU\b|\bDNN\b|\bMLP\b|\bRNN\b|deep learning|neural network|\bANN\b|BiLSTM|capsule|ResNet|GNN|graph neural"),
       ("Supervisado clásico", r"random forest|\bSVM\b|support vector|decision tree|\bKNN\b|k-nearest|naive bayes|logistic regression|\bJ48\b|\bLDA\b")]
MODELS = r"XGBoost|LightGBM|CatBoost|AdaBoost|Random Forest|\bRF\b|\bSVM\b|Decision Tree|\bDT\b|\bKNN\b|Naive Bayes|Logistic Regression|\bCNN\b|\bLSTM\b|\bGRU\b|\bDNN\b|\bMLP\b|\bRNN\b|BiLSTM|Autoencoder|Isolation Forest|Transformer|\bLLM\b|\bGANs?\b|TabNet|ResNet|\bGNN\b|DRL|Deep Forest|HMM"
METS = [("Accuracy", r"accuracy"), ("Precision", r"precision"), ("Recall", r"recall|sensitivity|detection rate|\bTPR\b"), ("F1", r"F1|F-measure|F-score"),
        ("FPR", r"false positive rate|\bFPR\b|false alarm|\bFAR\b"), ("AUC", r"\bAUC\b|ROC"), ("Tiempo_deteccion", r"latency|detection time|inference time|testing time"),
        ("Other:MCC", r"\bMCC\b|Matthews")]
BFW = r"brute[\s-]?forc\w*|bruteforc\w*|patator|dictionary|password|credential|login"

def extract(i, P, ab):
    T = P if P is not None else [ab]
    Tm = T if P is None else (T[max(2 if len(T) >= 5 else 1, int(0.3 * len(T))):] or T)   # método y resultados
    ev = []
    def pg(k): return "Resumen" if P is None else f"p.{k}"
    full = " ".join(T)
    # datasets
    dss = []; cnts = {}
    for pat, name, y in DS:
        n_ = count(Tm, pat)
        if n_: cnts[name] = (n_, y, find(T, pat)[0])
    if cnts:
        top = max(v[0] for v in cnts.values())
        thr = 1 if P is None else max(2, 0.4 * top)
        dss = [(nm, v[1], v[2]) for nm, v in sorted(cnts.items(), key=lambda kv: -kv[1][0]) if v[0] >= thr]
    # protocolo (ventanas alrededor de la fuerza bruta)
    win = " ".join(t[max(0, m.start() - 160): m.end() + 160] for t in Tm for m in re.finditer(BFW, t, re.I))
    prot = []
    for lab, pat in (("SSH", r"\bSSH\b|SSH-?Patator|Sparta"), ("FTP", r"\bFTP\b|FTP-?Patator"), ("HTTP", r"\bHTTP\b|Brute[ -]?Force[ -]*-?Web|Web[ _-]?Attack[ _–-]*Brute|WebAttack-BruteForce|WA.?Brute|web login|login (page|form)|\bAPI\b"),
                     ("HTTPS", r"HTTPS|TLS"), ("MQTT", r"MQTT"), ("Other:Telnet", r"Telnet"), ("Other:RTSP", r"RTSP"), ("Other:SNMP", r"SNMP"), ("Other:IEC 104", r"IEC 104|60870")):
        if len(re.findall(pat, win, re.I)) >= (1 if P is None else 2): prot.append(lab)
    names = [d[0] for d in dss]
    if not prot and any(n in names for n in ("CICIDS2017", "CSE-CIC-IDS2018")): prot = ["SSH", "FTP"]
    if not prot and "RT-IoT2022" in names: prot = ["SSH"]
    if not prot and any(n.startswith("MQTT") for n in names): prot = ["MQTT"]
    # tipo de ataque
    ta = ["Fuerza bruta"]
    if re.search(r"dictionary", win, re.I): ta.append("Diccionario")
    if re.search(r"password spray", full, re.I): ta.append("Password spraying")
    if re.search(r"credential stuff", full, re.I): ta.append("Credential stuffing")
    if re.search(r"username enumeration", full, re.I): ta.append("Other:Enumeración de usuarios")
    # contexto
    thr_ = 1 if P is None else 5
    cnt = {"IoT": count(T, r"\bIoT\b|IIoT|IoMT|smart home|MQTT"), "Nube": count(T, r"\bcloud\b"), "Web": count(T, r"web application|web server|\bAPI\b|website")}
    best = max(cnt, key=cnt.get)
    ctx = best if cnt[best] >= thr_ else ("Empresarial" if any(n in names for n in ("CICIDS2017", "CSE-CIC-IDS2018")) or count(T, r"enterprise|corporate|\bSOC\b") >= 2 else "Laboratorio")
    # origen de datos
    if dss: org = "Público"
    elif re.search(r"honeypot|backbone|production (network|traffic)", full, re.I): org = "Real"
    elif re.search(r"testbed|closed[- ]environment|we (collected|generated|created|captured)|our (own |generated )?dataset|generated dataset", full, re.I): org = "Propio"
    elif re.search(r"real[- ]world traffic|real traffic", full, re.I): org = "Real"
    elif re.search(r"synthetic", full, re.I): org = "Sintético"
    else: org = "NR"
    # tamaño (primer número con unidad)
    k, m = find(T, r"(\d[\d,\. ]{2,}\d)\s+(flows|records|samples|instances|packets|rows|events)")
    size = f"{m.group(1).strip()} {m.group(2)}" if k else "NR"
    dname = "; ".join(names) if names else ("NR" if org == "NR" else f"Other:{org}")
    if k: ev.append(f"Datos_nombre_tamano:{pg(k)}")
    elif dss: ev.append(f"Datos_nombre_tamano:{pg(dss[0][2])}")
    dyear = "; ".join(sorted({str(d[1]) for d in dss})) or "NR"
    # fuente de evidencia
    logs = count(T, r"auth\.log|syslog|log files?|audit log|honeypot logs?|authentication logs?|system logs?|access logs?|event logs?" + (r"|\blogs?\b" if P is None else ""))
    traffic = count(T, r"network traffic|flows?\b|packets?\b|pcap")
    lt = 1 if P is None else 3
    fe = "Híbrida" if logs >= lt and traffic >= lt else ("Bitácoras de autenticación" if logs >= lt else "Tráfico de red")
    # preservación forense
    kf, mf = find(T, r"chain of custody|forensic (readiness|integrity|soundness|evidence preservation)|evidence integrity|tamper-?proof|immutable (log|ledger)|hash(ed|ing)? (of|the) (evidence|logs)")
    kf2, mf2 = find(T, r"forensic")
    pf = "Sí" if kf else ("Parcial" if kf2 else "No")
    if kf: ev.append(f"Preservacion_forense:{pg(kf)}")
    elif kf2: ev.append(f"Preservacion_forense:{pg(kf2)}")
    # técnica
    fam = [f for f, pat in FAM if len(re.findall(pat, full, re.I)) >= (1 if P is None else 3)]
    mods = collections.Counter(m.group(0).upper() if len(m.group(0)) <= 4 else m.group(0).title() for t in T for m in re.finditer(MODELS, t, re.I))
    det = "; ".join(x for x, n_ in mods.most_common(5) if n_ >= (1 if P is None else 3)) or "NR"
    # comparador
    comp = []
    if re.search(r"\bSnort\b|Suricata|Zeek", full, re.I): comp.append("Firmas (Snort/Suricata)")
    if re.search(r"fail2ban|threshold-based|failed (login )?attempts? threshold|number of (failed )?(login )?attempts", full, re.I): comp.append("Umbral de intentos")
    if re.search(r"rate limit", full, re.I): comp.append("Limitación de tasa")
    if re.search(r"rule-based|signature-based", full, re.I) and not comp: comp.append("Reglas sobre bitácoras" if fe != "Tráfico de red" else "Other:Detección basada en reglas o firmas")
    if len(mods) >= 2 or re.search(r"compared (with|to)|outperform|baseline", full, re.I): comp.append("Otro modelo de IA")
    comp = comp or ["Ninguno"]
    # métricas
    mets = [lab for lab, pat in METS if re.search(pat, full, re.I)]
    # validación
    if len(re.findall(r"cross-dataset|cross dataset|inter-?dataset|external (test|dataset)|unseen dataset|cross-day", full, re.I)) >= (1 if P is None else 2): val = "Conjunto externo"
    elif re.search(r"cross-?validation|k-?fold|\d+-fold", full, re.I): val = "Validación cruzada"
    elif len(re.findall(r"real-world deployment|deployed in (a )?(real|production)|live (network|traffic)|field (test|deployment)|real-time (test|deployment)", full, re.I)) >= 2: val = "Campo"
    elif re.search(r"train(ing)?[- ](and|/)[- ]test|test set|split|hold-?out|\d0\s?%\s*(for )?(training|train)|\d0:\d0|\d0/\d0", full, re.I): val = "Holdout"
    else: val = "NR"
    kv, _ = find(T, {"Conjunto externo": r"cross-dataset|cross dataset|inter-?dataset|external|unseen dataset|another dataset|different dataset", "Validación cruzada": r"cross-?validation|k-?fold|\d+-fold",
                     "Campo": r"deploy|live network|field", "Holdout": r"train(ing)?[- ](and|/)[- ]test|test set|split|hold-?out|\d0\s?%|\d0:\d0|\d0/\d0", "NR": r"$^"}[val])
    if kv: ev.append(f"Esquema_validacion:{pg(kv)}")
    # desbalance
    if re.search(r"SMOTE", full): imb = "SMOTE"
    elif re.search(r"class[- ]weight|cost-sensitive|weighted loss|focal loss", full, re.I): imb = "Pesos de clase"
    elif re.search(r"under-?sampl|down-?sampl", full, re.I): imb = "Submuestreo"
    elif re.search(r"ADASYN|over-?sampl|GAN-based augment|data augmentation|synthetic (minority|samples)", full, re.I): imb = "Other:Sobremuestreo o aumento de datos"
    else: imb = "NR"
    # reproducibilidad
    code = re.search(r"github\.com|gitlab|code (is|are) (publicly )?available|source code (is )?available|zenodo", full, re.I)
    rep = ("Código y datos" if code else "Solo datos") if org == "Público" else ("Solo código" if code else ("NR" if P is None else "Ninguno"))
    # aporte, limitación, vacío (solo texto completo)
    def snip(pat, lo, hi):
        if P is None: return "NR", None
        k, m = find(T, pat, lo, hi)
        return (sent(T[k - 1], m), k) if k else ("NR", None)
    ap, ka = snip(r"(main |key |our )?contributions? (of this (paper|work|study) )?(are|is|include)|this (paper|study|work) (proposes|presents|introduces)", 0.0, 0.5)
    li, kl = snip(r"limitations?|threats? to validity|drawbacks?", 0.4, 1.0)
    va, kvv = snip(r"future (work|research|studies|directions)", 0.4, 1.0)
    for f, k in (("Aporte", ka), ("Limitacion", kl), ("Vacio", kvv)):
        if k: ev.append(f"{f}:p.{k}")
    if P is None:
        ap = "NR (evaluado con título y resumen)"; li = "Evidencia solo de título y resumen: sin texto completo (sesgo de disponibilidad)"; va = "NR"
    ev.insert(0, f"Valores_resultado:{inc[i]['pg']}")
    return {"Protocolo": "; ".join(prot) or "NR", "Tipo_ataque": "; ".join(ta), "Contexto_aplicacion": ctx, "Datos_origen": org,
            "Datos_nombre_tamano": f"{dname}; {size}" if size != "NR" else dname, "Datos_anio": dyear, "Fuente_evidencia": fe, "Preservacion_forense": pf,
            "Intervencion_tecnica": "; ".join(fam) or "NR", "Intervencion_detalle": det, "Linea_base_tipo": "; ".join(comp), "Metricas": "; ".join(mets) or "NR",
            "Esquema_validacion": val, "Tratamiento_desbalance": imb, "Reproducibilidad": rep, "Aporte": ap, "Limitacion": li, "Vacio": va,
            "Tipo_vacio": "Declarado" if va not in ("NR",) and P is not None else "Ausencia", "Evidencia_paginas": "; ".join(ev), "_ds": names, "_fam": fam}

# ---------------- calidad ----------------
ITEMS = ["QA01", "QA04", "QA06", "QA07", "QA09", "QA13", "QA18", "QA23", "QA27", "QA30"]
def quality(i, P, ab):
    out = []
    def add(q, r, k, note=""): out.append((q, r, ("Resumen" if P is None else (f"p.{k}" if k else "")), note))
    if P is None:
        A = [ab]
        add("QA01", "Sí" if re.search(r"propos|aim|this (paper|study|work)|we present|introduc", ab, re.I) else "No claro", 1)
        add("QA04", "Parcial" if re.search(MODELS, ab, re.I) else "No claro", 1)
        add("QA06", "No claro", 1, "No verificable en el resumen")
        add("QA07", "Parcial" if re.search(r"F1|recall|precision|AUC|MCC", ab, re.I) else "No claro", 1)
        add("QA09", "Parcial" if any(re.search(p, ab, re.I) for p, _, _ in DS) else "No claro", 1)
        add("QA13", "Parcial" if re.search(r"cross-?validation|fold|split|test set", ab, re.I) else "No claro", 1)
        add("QA18", "Parcial" if re.search(r"SMOTE|imbalanc|leakage|stratif", ab, re.I) else "No claro", 1)
        add("QA23", "Parcial" if re.search(r"misclassif|challeng|difficult|only|poor|fail|lower|shortfall|declin", ab, re.I) else "No claro", 1)
        add("QA27", "Parcial" if re.search(r"outperform|compared|baseline|state-of-the-art|better than", ab, re.I) else "No claro", 1)
        add("QA30", "No claro", 1, "No verificable en el resumen")
        return out
    k, _ = find(P, r"(aim|objective|purpose|goal)s? of (this|the|our) (paper|study|work|research)|this (paper|study|work) (proposes|presents|aims|introduces|investigates)|contributions? (of this|are|include)|we propose", 0, 0.35)
    add("QA01", "Sí" if k else "Parcial", k or 1, "" if k else "Objetivo solo implícito en el resumen")
    n4 = count(P, r"hyper-?parameter|learning rate|epochs?\b|batch size|n_estimators|max_depth|hidden layers?|neurons|optimizer|kernel|activation function|number of trees")
    k4, _ = find(P, r"hyper-?parameter|learning rate|epochs?\b|batch size|n_estimators|max_depth|hidden layers?|neurons|optimizer|kernel")
    add("QA04", "Sí" if n4 >= 4 else ("Parcial" if n4 >= 1 else "No"), k4)
    k6, _ = find(P, r"TP\s*\+\s*FP|TP\s*/|\(TP\s*\+|true positives? \(TP\)|= ?\\?frac|TP \+ TN")
    k6b, _ = find(P, r"precision|recall|F1")
    add("QA06", "Sí" if k6 else ("Parcial" if k6b else "No"), k6 or k6b)
    k7, _ = find(P, r"F1|recall|MCC|balanced accuracy|macro|per-?class|class-?wise|detection rate", 0.3, 1.0)
    add("QA07", "Sí" if k7 else "Parcial", k7, "" if k7 else "Solo exactitud global")
    kd = None; size = None
    for pat, _, _ in DS:
        kd, _ = find(P, pat)
        if kd: break
    ks, _ = find(P, r"\d[\d,\. ]{2,}\d\s+(flows|records|samples|instances|packets|rows|events)")
    add("QA09", "Sí" if (kd or ks) and ks else ("Parcial" if kd or re.search(r"dataset", " ".join(P), re.I) else "No"), ks or kd)
    k13, _ = find(P, r"cross-?validation|k-?fold|\d+-fold|train(ing)?[- ](and|/)[- ]test|test set|hold-?out|\d0\s?%\s*(of the data )?(for |was used for )?(training|testing)|\d0:\d0|\d0/\d0|training \(\d0\s?%\)|\d0\s?% (and|/) \d0\s?%|training and testing (sets|data)|train_test_split|testing set|validation set")
    add("QA13", "Sí" if k13 else "No", k13)
    k18, _ = find(P, r"data leakage|leakage|temporal split|time-based split|duplicate|group-aware|stratif")
    k18b, _ = find(P, r"SMOTE|imbalanc|class weight|oversampl|undersampl|cost-sensitive")
    add("QA18", "Sí" if k18 else ("Parcial" if k18b else "No"), k18 or k18b)
    k23, _ = find(P, r"misclassif|confused with|fail(s|ed)? to detect|lower (performance|recall|accuracy|precision)|performed poorly|struggl|difficult(y)? (to|in) (detect|distinguish|classif)|false negatives", 0.4, 1.0)
    add("QA23", "Sí" if k23 else "No", k23)
    k27, _ = find(P, r"compar(ed|ison) (with|to) (existing|previous|state|other|prior|recent|related)|state-of-the-art|existing (methods|approaches|models|works)|previous (studies|works)", 0.4, 1.0)
    add("QA27", "Sí" if k27 else "No", k27)
    k30, _ = find(P, r"limitations?|threats? to validity", 0.4, 1.0)
    k30b, _ = find(P, r"future (work|research|studies)", 0.4, 1.0)
    add("QA30", "Sí" if k30 else ("Parcial" if k30b else "No"), k30 or k30b)
    return out

res = {}
for i in sorted(inc):
    P = pages_of(i); ab = re.sub(r"\s+", " ", C[i].get("ab") or "")
    res[i] = {"nivel": inc[i]["nivel"], "just": inc[i]["just"], "pg": inc[i]["pg"], "tipo": inc[i].get("tipo", ""),
              "q": quality(i, P, ab), "x": extract(i, P, ab), "y": C[i].get("y"), "t": C[i]["t"]}
SC = {"Sí": 1, "Parcial": 0.5, "No": 0, "No claro": 0}
for i, r in res.items():
    s = sum(SC[a] for _, a, _, _ in r["q"]) / len(r["q"]); r["score"] = s
    r["banda"] = "Alta" if s >= 0.8 else ("Media" if s >= 0.6 else "Baja")
json.dump(res, open(S + "/fases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("incluidos:", len(res), collections.Counter(r["nivel"] for r in res.values()))
print("bandas TC:", collections.Counter(r["banda"] for r in res.values() if r["nivel"] == "TC"), "| TA:", collections.Counter(r["banda"] for r in res.values() if r["nivel"] == "TA"))
for q in ITEMS:
    print(q, collections.Counter(a for r in res.values() if r["nivel"] == "TC" for qq, a, _, _ in r["q"] if qq == q))




