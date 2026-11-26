# Síntesis de la RSL: IA para la detección forense de ataques de fuerza bruta (2021-2026)

Autora: Lucas. Fecha: 2026-11-17. Base de datos: `FASE 3 - BUSQUEDA INFORMACIÓN EN BDD/EVIDENCIAS Y CONTROL/Plantilla_RSL.xlsx` (hojas 05, 08-12). Las cifras salen de ese libro.

**Pendiente del tutor (Velastegui):**
- Kappa en TA, TC y CAL (`06_Acuerdo`).
- Aprobación de los ajustes A5-A19.
- Verificación de la extracción (`11_Extraccion`!AH).

Ninguna decisión del tutor está simulada.

## 1. Flujo PRISMA 2020

| Etapa | n |
|---|---|
| Registros identificados (Scopus, WoS, IEEE Xplore, ACM DL) | 1121 |
| Duplicados eliminados | 305 |
| Registros cribados por título y resumen | 816 |
| Excluidos en título y resumen | 515 |
| Informes buscados | 301 |
| Informes no recuperados (sin texto completo) | 175 |
| Informes evaluados a texto completo | 126 |
| Excluidos a texto completo | 47 (E7 42, E6 3, E8 1, I5 1) |
| **Incluidos con texto completo** | **79** |
| Evaluados con título y resumen entre los no recuperados (A17) | 175 → 55 incluidos y 120 excluidos (E5 115, E7 1, E6 1, I5 3) |
| **Total de estudios incluidos** | **134** |

En el diagrama, los 55 deben aparecer como «incluidos con evidencia de nivel de resumen», en una caja aparte de los 79. `13_PRISMA` B19 (47) solo cuenta las exclusiones de los recuperados; el desglose B20-B27 también suma las de los no recuperados (E5 115, más una de E6 y una de E7).

**Conjuntos de análisis (sensibilidad, `09_Calidad_resumen`):**
- **Principal:** 73 estudios con texto completo y calidad alta (39) o media (34).
- **Total:** 134 estudios. Suma los 6 de texto completo con calidad baja y los 55 de resumen, que quedan todos en banda baja porque los ítems no verificables puntúan 0.

## Guía rápida: ¿qué significan 0,6, 0,8 y «Principal»?

> Hay tres números del protocolo que se confunden con facilidad: **0,8 y 0,6** (bandas de calidad), **0,6** (Kappa mínimo) y **0,2** (submuestra). Están en `01_Protocolo`, filas 56 a 60.

### A. La calidad de cada estudio, en tres pasos

**Paso 1. Responder 10 preguntas sobre el estudio.** Son los ítems de Kitchenham que se conservaron en `07_Instrumento_calidad`:

| Ítem | Pregunta, en palabras simples |
|---|---|
| QA01 | ¿Dice claramente qué quiere lograr? |
| QA04 | ¿Explica el modelo y cómo lo configuró? |
| QA06 | ¿Define las métricas (fórmulas de precisión, recall…)? |
| QA07 | ¿Usa métricas adecuadas para clases desbalanceadas (F1, recall), no solo la exactitud? |
| QA09 | ¿Dice qué datos usó y cuántos? |
| QA13 | ¿Explica cómo validó (división entrenamiento-prueba, validación cruzada)? |
| QA18 | ¿Controla trampas como datos duplicados o fuga de información? |
| QA23 | ¿Muestra también lo que salió mal? |
| QA27 | ¿Compara con otros trabajos? |
| QA30 | ¿Reconoce sus limitaciones? |

**Paso 2. Convertir las respuestas en puntos y sacar la proporción.**

| Respuesta | Puntos |
|---|---|
| Sí | 1 |
| Parcial | 0,5 |
| No | 0 |
| No claro (no se puede comprobar) | 0 |

Proporción = puntos obtenidos ÷ 10 preguntas. Siempre da un número entre 0 y 1 (0 % a 100 %).

**Paso 3. Asignar la banda.**

| Proporción | Banda | Qué quiere decir |
|---|---|---|
| **0,80 o más** (≥ 80 %) | 🟢 **Alta** | Cumple casi todo; sus resultados son confiables. |
| **0,60 a 0,79** (60-79 %) | 🟡 **Media** | Cumple lo esencial, con algunas carencias. |
| **Menos de 0,60** (< 60 %) | 🔴 **Baja** | Faltan elementos importantes; sus resultados se toman con cautela. |

**Tres casos reales del corpus** (`08_Calidad` y `09_Calidad_resumen`):

| Estudio | Respuestas | Proporción | Banda |
|---|---|---|---|
| R0082 (texto completo) | 8 Sí; No en QA23 y QA30 | 8 ÷ 10 = **0,80** | 🟢 Alta |
| R0024 (texto completo) | 2 Sí, 5 Parcial y 3 No | (2 + 2,5) ÷ 10 = **0,45** | 🔴 Baja |
| R0162 (solo resumen) | 1 Sí, 3 Parcial y 6 No claro | (1 + 1,5) ÷ 10 = **0,25** | 🔴 Baja |

Por eso **todos los estudios evaluados solo con el resumen quedan en banda Baja**: en un resumen no se puede comprobar casi nada (validación, limitaciones, definición de métricas), y lo que no se comprueba vale 0.

### B. Para qué sirven las bandas: el análisis de sensibilidad

La calidad **no se usa para excluir estudios** (`01_Protocolo`, fila 55: «Análisis y sensibilidad»). Sirve para revisar si las conclusiones dependen de los estudios débiles. Para eso se comparan dos conjuntos:

- **Principal (73 estudios):** texto completo con calidad Alta o Media. Es la evidencia más sólida.
- **Total (134 estudios):** todos, incluidos los de calidad Baja y los evaluados por resumen.

Si los dos conjuntos dicen lo mismo, la conclusión es **robusta**. En esta revisión coinciden:

| Indicador | Principal (73) | Total (134) |
|---|---|---|
| F1 mediano para la fuerza bruta | 0,961 | 0,975 |
| Protocolos más estudiados | SSH y FTP | SSH y FTP |
| Técnica más usada | Aprendizaje profundo y supervisado clásico | Aprendizaje profundo y supervisado clásico |

### C. El otro 0,6: el Kappa de Cohen (acuerdo entre revisores)

Este 0,6 **no tiene que ver con la calidad**. El Kappa mide cuánto coinciden dos revisores (tú y el tutor) cuando deciden por separado sobre los mismos estudios, descontando las coincidencias que se darían por azar.

| Kappa | Interpretación (Landis y Koch, 1977) |
|---|---|
| menos de 0,40 | Acuerdo débil |
| 0,41 a 0,60 | Moderado |
| **0,61 a 0,80** | **Sustancial**: el mínimo que exige el protocolo es 0,6 |
| más de 0,80 | Casi perfecto |

- **Cómo se calcula:** κ = (acuerdo observado − acuerdo esperado por azar) ÷ (1 − acuerdo esperado por azar).
- **Dónde:** la hoja `06_Acuerdo` lo calculará cuando el tutor llene su columna D.
- **Si sale menor que 0,6:** se discuten las diferencias, se aclaran los criterios y se repite la revisión.

### D. El 0,2: la submuestra para el tutor

El tutor no revisa todo: revisa a ciegas el **20 %** de cada etapa (mínimo 10 estudios). En `06_Acuerdo` ya están elegidos al azar: **164** registros de cribado, **25** de texto completo y **27** de calidad.

### E. Qué falta comprobar

Las respuestas de calidad **no son inventadas**: cada una salió de buscar la evidencia en el texto del PDF (o en el resumen) y lleva su página en `08_Calidad`!F. Pero **todavía no las ha revisado una persona**. Antes de presentar los resultados conviene que tú revises la evidencia de cada ítem, empezando por los 27 estudios de la submuestra de calidad, y corrijas lo que no coincida.

## 2. Características del corpus

- **Años:**

| 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| 7 | 9 | 9 | 17 | 42 | 50 |

  El 69 % de los estudios es de 2025-2026: la producción se acelera.
- **Calidad (79 con texto completo):** 39 alta, 34 media y 6 baja. Los ítems más débiles son:
  - QA27, comparación con trabajos previos: 35 «No».
  - QA30, limitaciones o amenazas a la validez: 27 «No» y 11 «Parcial».
  - QA23, hallazgos negativos: 24 «No».
  - QA18, control de fuga de datos o confusores: 15 «No» y 20 «Parcial».
  - QA13, validación descrita: 13 «No».

## 3. Respuestas por pregunta de investigación

Cada respuesta indica el valor del total (n = 134) y, entre corchetes, el del conjunto principal (n = 73).

### RQ1. Protocolos, ataques y entornos

- **Protocolos atacados:**
  - SSH en 70 estudios [38] y FTP en 61 [36].
  - HTTP en 18 [11] y HTTPS en 6 [4].
  - MQTT en 12 [8].
  - Otros: Telnet, SNMP e IEC 104, uno cada uno.
  - En 41 [24] el protocolo no se informa. Ocurre sobre todo con la clase DictionaryBruteForce de CICIoT2023 y en los estudios evaluados por resumen.
- **Tipo de ataque:** casi todo es fuerza bruta genérica. El diccionario aparece en 11 [10], el credential stuffing en 2 (R0051, R0335) y el password spraying en 1 (R0335). La enumeración de usuarios SSH aparece en R0024.
- **Entorno:** IoT 68 [45], empresarial 39 [20], laboratorio 18 [3], nube 5 [3] y web 4 [2].

### RQ2. Técnicas de IA

- **Familias:** aprendizaje profundo 97 [64], supervisado clásico 95 [64], ensambles 64 [50], no supervisado 46 [33], transformers o LLM 18 [13] y refuerzo 4 [3]. Casi todos los estudios comparan varios modelos.
- **Modelos más frecuentes:** Random Forest, CNN, LSTM, SVM, XGBoost, árboles de decisión, regresión logística, autoencoders, MLP y LightGBM.
- **LLM aplicados a la fuerza bruta:**
  - R0310: prompt engineering para FTP, con F1 y exactitud del 99 %.
  - R0065: LLM con SDN y Kubernetes para SSH.
  - R0078: LLM en el borde.

### RQ3. Fuentes de evidencia, datasets y trazabilidad forense

- **Datasets:** CICIDS2017 en 43 estudios [27], CSE-CIC-IDS2018 en 25 [12] y CICIoT2023 en 23 [16]. Les siguen NSL-KDD 7, TON_IoT 6, RT-IoT2022 5, MQTT-IoT-IDS2020 5, IoT-23 4 y UNSW-NB15 4.
  - **61 de 134 estudios (46 %)** se evalúan solo con datasets publicados en 2018 o antes.
  - El origen es público en 112 [65], real en 8 (honeypots o red troncal), propio en 4 y sintético en 2.
- **Fuente de evidencia:** tráfico de red en 129 estudios [72]. Las bitácoras de autenticación solo aparecen en 3 (R0155, R0241, R0304) y la evidencia híbrida en 2.
- **Trazabilidad forense:**
  - Solo 4 estudios la tratan (R0060, R0155, R0187, R0228) y otros 8 la mencionan de forma parcial.
  - R0228 es el único que acota la preservación de la evidencia forense de forma explícita (Tabla VII, p. 8).
  - En los demás, la «detección forense» se reduce a clasificar flujos: no se trata la cadena de custodia, la integridad (hash) ni la reproducibilidad pericial.

### RQ4. Desempeño frente a referencias sin IA

- **Métricas reportadas:** exactitud 116 [72], recall 108 [73], AUC 106 [72], F1 101 [69], precisión 96 [69], FPR 62 [51], tiempo de detección 49 [45] y MCC 13 [10].
- **Desempeño en la clase de fuerza bruta** (peor valor reportado por estudio):

| Métrica | Total | Principal |
|---|---|---|
| F1 | mediana 0,975 (n = 36, rango 0-1) | 0,961 (n = 25) |
| Recall | mediana 0,987 (n = 34) | 0,982 |

- **Fuerte dependencia del dataset** (mediana del peor valor por estudio):

| Dataset | Mediana | Estudios |
|---|---|---|
| CSE-CIC-IDS2018 | 0,993 | 13 |
| CICIDS2017 | 0,97 | 15 |
| CICIoT2023 | 0,744 | 12 |

  En los datasets IoT multiclase la fuerza bruta es una clase minoritaria que los modelos detectan mal:
  - R0328: F1 = 0 (Metasploit Brute Force SSH, RT-IoT2022).
  - R0127: recall 0,0004 (autoencoder por flujo).
  - R0171: tasa de detección del 1,3 %.
  - R0228: F1 0,085.
  - R0855: recall de 0,24 a 0,56.
  - R0286: recall del 28 %.
  - R0061: F1 0,50.
  - R0298: F1 0,708.

  La exactitud global, por encima del 99 %, oculta estos fallos (R0298, R0855).
- **Las cifras casi perfectas pueden estar infladas:**
  - **R0701:** la clase de fuerza bruta FTP de CSE-CIC-IDS2018 son 54 flujos distintos repetidos en 193 360 filas, y quitar la marca de tiempo multiplica los duplicados.
  - **R0107:** con una división por grupos, SSH-Patator se detecta solo en el 0,49 % de las instancias de ataque.
- **Referencias sin IA (umbral de intentos, Snort o Suricata, reglas, Fail2Ban):** solo 2 de 134 estudios las usan como línea base experimental:
  - R0051 se compara con un cortafuegos de aplicaciones web basado en reglas (ModSecurity) y mejora el tiempo de detección en un 93 %.
  - R0217 muestra que Snort no detecta FTP-Patator y que las reglas derivadas por ML llegan al 100 % en la fuerza bruta.

  El resto compara solo contra otros modelos de IA. Por eso no se puede estimar con la evidencia disponible la mejora de la IA sobre los controles tradicionales, que es justamente la pregunta de RQ4.

### RQ5. Limitaciones y amenazas a la validez

- **Validación:**
  - Holdout en 43 estudios [36], validación cruzada en 26 [18], conjunto externo o entre datasets en 14 [10] y prueba de campo en 2.
  - En 49 no se informa; son sobre todo los evaluados por resumen [7 en el principal].
- **Desbalance:** SMOTE en 43 [31], pesos de clase en 9, otros sobremuestreos en 8 y submuestreo en 3. En 71 [28] no se informa.
- **Reproducibilidad:**
  - Solo 4 estudios publican el código (R0104, R0228, R0264, R0326).
  - Los demás dependen de datasets públicos sin el código del preprocesamiento.
- **Amenazas recurrentes** (codificación en `12_Codificacion`):
  - datasets antiguos o sintéticos de laboratorio;
  - fuga de datos y duplicados;
  - desbalance de la clase de fuerza bruta;
  - poca generalización entre datasets;
  - casi no se evalúa tráfico cifrado (solo R0211, R0214 y R0907 con HTTPS o TLS);
  - escasez de tráfico real.
- **Sesgo de esta revisión:**
  - El 41 % de los incluidos (55) solo tiene evidencia de resumen, y la pérdida de textos completos se concentra en IEEE.
  - El análisis de sensibilidad (principal frente a total) no cambia las conclusiones: el F1 mediano es 0,961 frente a 0,975, con las mismas distribuciones de protocolos y técnicas.

### RQ6. Vacíos y criterios de selección para DFIR

**Vacíos:**
1. **Trazabilidad forense.** Casi ningún estudio vincula la detección con la preservación de la evidencia (4 de 134).
2. **Bitácoras de autenticación.** Solo 5 estudios las usan, aunque son la fuente primaria en un incidente de fuerza bruta.
3. **Referencias sin IA.** Hay 2 comparaciones experimentales.
4. **Variantes modernas.** Password spraying y credential stuffing aparecen en 1 y 2 estudios, y la fuerza bruta distribuida o lenta no tiene resultados en el corpus incluido: los estudios que la tratan (R0016 y R0032) quedaron fuera por E5 o E7.
5. **Tráfico cifrado.** Hay 3 estudios.
6. **Datasets.** Faltan datasets recientes y reales sin duplicados.
7. **Reproducibilidad.** Solo 4 estudios publican el código.

**Criterios propuestos para elegir un modelo en DFIR** (derivados de la evidencia):
1. Reporta F1 o recall de la clase de fuerza bruta, no solo la exactitud global.
2. Se valida sin fuga de datos (división temporal o por grupos y deduplicación) y en un conjunto externo.
3. Opera sobre evidencia que el analista puede preservar (flujos y bitácoras de autenticación) y produce salidas explicables (por ejemplo, SHAP).
4. Informa la latencia y los recursos para su despliegue.
5. Documenta la integridad de la evidencia (hash y registro de acciones).
6. Publica el código y los datos.

Ningún estudio del corpus cumple los seis criterios.

## 4. Limitaciones del proceso

- **Asistencia de IA (Claude), declarada por PRISMA 2020, ítem 8:**
  - en el cribado (A13);
  - en la elegibilidad por resumen (A17);
  - en la puntuación de calidad con reglas operativas (A18);
  - en la extracción y la codificación (A19).
- **Extracción automatizada:** tiene errores conocidos. Puede listar datasets que solo se citan en tablas comparativas, y el protocolo queda NR cuando el texto no lo nombra. La columna Verificado_por está vacía.
- **Doble revisión:** las submuestras para el tutor ya están en `06_Acuerdo` (TA 164, TC 25, CAL 27), pero sin su revisión no hay Kappa.
