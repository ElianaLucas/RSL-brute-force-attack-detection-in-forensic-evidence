import sys, json, re, collections, statistics
sys.stdout.reconfigure(encoding="utf-8")
S = sys.argv[1]
R = json.load(open(S + "/fases.json", encoding="utf-8"))
P = {i for i, r in R.items() if r["nivel"] == "TC" and r["banda"] in ("Alta", "Media")}
print("TOTAL", len(R), "| PRINCIPAL (TC Alta+Media)", len(P), "| bandas", collections.Counter((r["nivel"], r["banda"]) for r in R.values()))
def tab(field, multi=True, top=12):
    for nombre, ids in (("total", R.keys()), ("principal", P)):
        c = collections.Counter()
        for i in ids:
            vals = [v.strip() for v in R[i]["x"][field].split(";")] if multi else [R[i]["x"][field]]
            for v in set(vals): c[v] += 1
        print(f"  {field} [{nombre} n={len(ids)}]:", ", ".join(f"{k} {v}" for k, v in c.most_common(top)))
print("AÑOS:", sorted(collections.Counter(r["y"] for r in R.values()).items()))
print("== RQ1"); tab("Protocolo"); tab("Contexto_aplicacion", False); tab("Tipo_ataque")
print("== RQ2"); tab("Intervencion_tecnica")
mods = collections.Counter(m.strip() for r in R.values() for m in r["x"]["Intervencion_detalle"].split(";") if m.strip() != "NR")
print("  modelos más frecuentes:", mods.most_common(15))
print("== RQ3")
ds = collections.Counter(d for r in R.values() for d in r["x"]["_ds"]); print("  datasets total:", ds.most_common(14))
dsP = collections.Counter(d for i in P for d in R[i]["x"]["_ds"]); print("  datasets principal:", dsP.most_common(10))
old = [i for i, r in R.items() if r["x"]["_ds"] and all(int(y) <= 2018 for y in r["x"]["Datos_anio"].split("; ") if y.isdigit())]
print("  estudios solo con datasets <=2018:", len(old))
tab("Datos_origen", False); tab("Fuente_evidencia", False); tab("Preservacion_forense", False)
print("  forense Sí/Parcial:", [(i, R[i]["x"]["Preservacion_forense"]) for i in sorted(R) if R[i]["x"]["Preservacion_forense"] != "No"])
print("== RQ4"); tab("Metricas"); tab("Linea_base_tipo")
print("  comparador no IA:", sorted(i for i, r in R.items() if re.search(r"Firmas|Umbral|Reglas|Limitación|Other:Detección", r["x"]["Linea_base_tipo"])))
# valores F1 / recall de la clase de fuerza bruta (de la justificación)
def nums(j, lab):
    j = re.sub(r"\b(pp?\.|Tablas?|Figs?\.)\s?[\dIVX]+(\s?[-,y]\s?[\dIVX]+)*", "", j)
    out = []
    for m in re.finditer("(?:" + lab + r")[^0-9;]{0,30}?(\d+(?:[.,]\d+)?)\s?(%?)", j, re.I):
        v = float(m.group(1).replace(",", ".")); v = v / 100 if (m.group(2) or v > 1) else v
        if 0 <= v <= 1: out.append(v)
    return out
for lab in ("F1", "recall|tasa de detección|TPR|detección de", "exactitud"):
    vals = {i: nums(R[i]["just"], lab) for i in R}
    v = [min(x) for x in vals.values() if x]
    vP = [min(vals[i]) for i in P if vals[i]]
    if v: print(f"  {lab}: n={len(v)} mediana={statistics.median(v):.3f} min={min(v):.3f} max={max(v):.3f} | principal n={len(vP)} mediana={statistics.median(vP) if vP else 0:.3f}")
low = sorted((min(nums(r["just"], "F1|recall|tasa de detección|TPR|detección|exactitud") or [9]), i) for i, r in R.items())
print("  10 resultados más bajos para la fuerza bruta:", [(i, round(v, 4)) for v, i in low[:12]])
# por dataset: mediana del mejor valor
byds = collections.defaultdict(list)
for i, r in R.items():
    v = nums(r["just"], "F1|recall|tasa de detección|TPR|exactitud|precisión")
    if v:
        for d in r["x"]["_ds"][:1]: byds[d].append(min(v))
print("  por dataset (valor mínimo reportado por estudio):", {d: (len(v), round(statistics.median(v), 3)) for d, v in byds.items() if len(v) >= 3})
print("== RQ5"); tab("Esquema_validacion", False); tab("Tratamiento_desbalance", False); tab("Reproducibilidad", False)
qi = collections.defaultdict(collections.Counter)
for i in R:
    if R[i]["nivel"] == "TC":
        for it, a, _, _ in R[i]["q"]: qi[it][a] += 1
print("  calidad por ítem (TC):", {k: dict(v) for k, v in sorted(qi.items())})
print("  leakage/duplicados mencionados (QA18 Sí):", qi["QA18"]["Sí"])
print("== RQ6 (indicadores de vacío)")
print("  tráfico cifrado:", sorted(i for i, r in R.items() if "HTTPS" in r["x"]["Protocolo"]))
print("  spraying/stuffing:", sorted(i for i, r in R.items() if re.search("spraying|stuffing", r["x"]["Tipo_ataque"])))
print("  bitácoras:", sorted(i for i, r in R.items() if r["x"]["Fuente_evidencia"] != "Tráfico de red"))
print("  real/propio:", sorted(i for i, r in R.items() if r["x"]["Datos_origen"] in ("Real", "Propio")))
print("  LLM/transformer:", sorted(i for i, r in R.items() if "Transformer" in r["x"]["Intervencion_tecnica"]))
print("  conjunto externo:", sorted(i for i, r in R.items() if r["x"]["Esquema_validacion"] == "Conjunto externo"))
print("  código público:", sorted(i for i, r in R.items() if r["x"]["Reproducibilidad"] in ("Código y datos", "Solo código")))
print("  subcategorías (12):")


