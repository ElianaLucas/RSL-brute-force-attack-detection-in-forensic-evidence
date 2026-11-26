# Informe de avance de la revisión sistemática (17 de noviembre de 2026)

**Trabajo de titulación:** *Aplicación de la Inteligencia Artificial en la detección forense de ataques de fuerza bruta en sistemas informáticos: Revisión Sistemática de Literatura* (2021-2026; SSH, FTP, HTTP/HTTPS y MQTT).
**Autora:** Lucas. **Tutor:** Velastegui.
**Metodología:** Kitchenham y Charters (2007), PRISMA 2020 y PRISMA-S.
**Revista objetivo:** ADCAIJ (Q3).

**En resumen:** las seis fases están ejecutadas por la autora, con **134 estudios incluidos**. Falta su revisión como segundo revisor: Kappa, aprobación de los ajustes de protocolo y verificación de la extracción. El informe termina con una propuesta de agenda para la reunión.

---

## 1. Dónde está cada cosa

| Elemento | Ubicación |
|---|---|
| Libro de control de la RSL (todas las etapas) | `EVIDENCIAS Y CONTROL/Plantilla_RSL.xlsx` |
| Registro de cambios, por sesión y con fecha | `EVIDENCIAS Y CONTROL/Registro_cambios_Fase2.md` |
| Plan de investigación | `FAS2 -PLAN Y PROTOCOLO/Plan_investigacion_V3.docx` |
| Exportaciones de las bases (BibTeX) y capturas | `FASE 3 - BUSQUEDA INFORMACIÓN EN BDD/` (una carpeta por base) |
| Textos completos recuperados (126 PDF, `Rxxxx.pdf`) | `FASE 4 - TEXTOS COMPLETOS/` |
| Lista de textos no recuperados | `FASE 4 - TEXTOS COMPLETOS/Pendientes_texto_completo.csv` |
| Síntesis de resultados (RQ1-RQ6) | `FASE 6 - SINTESIS/Sintesis_RSL.md` |
| Scripts y datos de las fases 4-6 | `FASE 6 - SINTESIS/scripts_y_datos/` (sección 6) |
| Plantilla y normas de ADCAIJ | `EVIDENCIAS Y CONTROL/articuloQ3/ADCAIJ_template/` |

Cada hoja del libro equivale a un CSV del futuro paquete de datos en Zenodo. Las celdas verdes son fórmulas y las amarillas, datos de entrada.

## 2. Lo que se hizo, por fase

### Fase 1. Planificación (protocolo)
- **Protocolo en `01_Protocolo`:**
  - PICOC, preguntas RQ1-RQ6 y criterios de inclusión I1-I6 y de exclusión E1-E8.
  - Umbrales de calidad: Alta ≥ 0,80 y Media ≥ 0,60.
  - Submuestra de doble revisión del 20 % (mínimo 10) y Kappa mínimo de 0,60.
- **Cambios posteriores al protocolo:** están en `14_Ajustes_protocolo` (A1-A19), todos en estado **«Propuesto»** a la espera de su aprobación. Los principales se resumen en la sección 4.

### Fase 2. Búsqueda
- **Bases:** Scopus, Web of Science, IEEE Xplore y ACM Digital Library. Las cadenas ejecutadas, los filtros, las fechas, los conteos y las capturas están en `02_Busqueda`.
- **Registros:** 1121 identificados, 305 duplicados eliminados y 816 únicos (`03_Registros`).
- **Estudios de control (C1-C8):**
  - C6 y C7 se sustituyeron porque los originales no están indexados en las cuatro bases (A12).
  - Las cadenas recuperan los controles previstos.
  - C8 (Park et al., 2021) queda fuera por no usar IA, como estaba previsto.

> **Nota sobre la cadena de búsqueda.** El documento `Cadena búsqueda .docx` contiene una versión anterior, sin comodines. Las cadenas que realmente se ejecutaron son las de `02_Busqueda` (versión 1.0, con comodines y términos adicionales). Esas son las que se citarán en el artículo.

### Fase 3. Selección

| Etapa | Resultado |
|---|---|
| Cribado por título y resumen (`04_Cribado_TA`) | 816 cribados: 301 pasan a texto completo y 515 se excluyen |
| Textos completos buscados | 301 |
| Recuperados (acceso abierto y suscripciones de la Biblioteca PUCE) | 126 |
| Evaluados a texto completo (`05_Elegibilidad_TC`) | 126: **79 incluidos**; 47 excluidos (E7 42, E6 3, E8 1 y 1 por no cumplir I5) |
| No recuperados | 175. No estaban en acceso abierto ni en las suscripciones de la biblioteca, y no se contactó a los autores. |
| No recuperados evaluados con título y resumen (A17) | **55 incluidos**; 120 excluidos (E5 115, E6 1, E7 1 y 3 por no cumplir I5) |
| **Total incluidos** | **134** (79 con texto completo y 55 con evidencia de nivel de resumen) |

- **Criterio clave aplicado (I3/E7):** en los estudios de IDS general, la fuerza bruta debe tener **resultados propios**, es decir, una tabla o matriz con su clase. Si solo se informa una métrica global, el estudio se excluye.
- **Evidencia de cada decisión:** está en `05_Elegibilidad_TC`, con la página (columna S) y la justificación (columna W).
- **Casos límite marcados con «?»:** quedan para que usted los revise. Son R0024, R0051, R0075, R0079, R0117, R0231, R0284 y R0947, además de los 26 incluidos por resumen que solo tienen un resultado cualitativo.

### Fase 4. Calidad
- **Instrumento (`07_Instrumento_calidad`):**
  - De los 30 ítems de Kitchenham y Charters (2007) se conservaron 10, pertinentes para estudios de detección con aprendizaje automático: QA01, QA04, QA06, QA07, QA09, QA13, QA18, QA23, QA27 y QA30.
  - Cada uno tiene su guía Sí/Parcial/No.
  - Los otros 20 están marcados «No aplica», con su motivo (A18).
- **Evaluación (`08_Calidad`):** 1340 respuestas (134 estudios × 10 ítems), con la página de evidencia.
- **Resultado (`09_Calidad_resumen`):**
  - Texto completo: 39 estudios de calidad Alta, 34 Media y 6 Baja.
  - Los 55 evaluados por resumen quedan en banda Baja, porque lo que no se puede comprobar en un resumen puntúa 0.
- **Uso de la calidad:** análisis de sensibilidad, no exclusión.
  - **Conjunto principal:** 73 estudios con texto completo y calidad Alta o Media.
  - **Conjunto total:** 134 estudios.
  - La explicación detallada de las bandas está en `Sintesis_RSL.md`, apartado «Guía rápida».

### Fase 5. Extracción y codificación
- **`10_Diccionario`:** el libro de códigos, con cada campo asociado a una RQ.
- **`11_Extraccion`:** una fila por estudio (134). Recoge:
  - protocolo, tipo de ataque, entorno;
  - origen, nombre y año del dataset;
  - fuente de evidencia y preservación forense;
  - técnica y modelo, línea base, métricas y valores para la clase de fuerza bruta;
  - validación, tratamiento del desbalance y reproducibilidad;
  - aporte, limitación y vacío.

  Cada valor lleva su página en `Evidencia_paginas`.
- **`12_Codificacion`:** 224 fragmentos con su página, clasificados por RQ y por subcategorías que surgieron de la lectura.

### Fase 6. Síntesis
El documento `FASE 6 - SINTESIS/Sintesis_RSL.md` responde RQ1-RQ6 para el total (134) y para el conjunto principal (73). Los hallazgos principales son:

- **RQ1 (protocolos y entornos):**
  - Predominan SSH (70 estudios) y FTP (61); le siguen HTTP/HTTPS (24) y MQTT (12).
  - El entorno más frecuente es IoT (68).
  - Variantes como el password spraying (1 estudio) y el credential stuffing (2) apenas se estudian.
- **RQ2 (técnicas):** aprendizaje profundo (97) y modelos supervisados clásicos (95), seguidos de ensambles (64). Los transformers y LLM empiezan a aparecer (18).
- **RQ3 (evidencia y trazabilidad):**
  - Los datasets más usados son CICIDS2017 (43), CSE-CIC-IDS2018 (25) y CICIoT2023 (23). El 46 % de los estudios usa solo datasets de 2018 o anteriores.
  - Casi todos analizan tráfico de red (129); solo 5 usan bitácoras de autenticación.
  - Solo 4 estudios tratan la trazabilidad o la preservación forense.
- **RQ4 (desempeño):**
  - El F1 mediano para la clase de fuerza bruta es 0,975, pero depende mucho del dataset: 0,99 en CSE-CIC-IDS2018 frente a 0,74 en CICIoT2023, con casos de F1 = 0.
  - Hay evidencia de cifras infladas por datos duplicados (R0701, R0107).
  - **Solo 2 estudios** se comparan con una referencia sin IA (Snort; un cortafuegos de aplicaciones web basado en reglas, ModSecurity).
- **RQ5 (limitaciones):**
  - Poca validación con datasets externos (14 estudios).
  - El desbalance no se trata o no se informa en 71.
  - Solo 4 estudios publican su código.
  - Casi no se evalúa tráfico cifrado (3 estudios).
- **RQ6 (vacíos y criterios DFIR):** se proponen seis criterios para elegir un modelo en un contexto forense; ningún estudio del corpus cumple todos.
- **Sensibilidad:** las conclusiones se mantienen en el conjunto principal (F1 mediano de 0,961 frente a 0,975 en el total).

## 3. Uso de herramientas de IA (declaración)

PRISMA 2020 (ítem 8) exige declarar las herramientas automatizadas. Se usó un asistente de IA (Claude) como apoyo:
- en la lectura de títulos y resúmenes durante el cribado (A13);
- en la evaluación por resumen de los no recuperados (A17);
- en la localización de la evidencia de calidad mediante reglas por ítem (A18);
- en la extracción y la codificación (A19).

Las reglas y los resultados están documentados y son trazables (sección 6). La autora es la responsable de las decisiones.

**Pendiente:** la autora revisa la calidad y la extracción generadas con reglas, antes de cerrar los resultados. Su revisión ciega de las submuestras servirá además para medir la validez del proceso.

## 4. Ajustes al protocolo que requieren su aprobación (`14_Ajustes_protocolo`)

| ID | Tema | Resumen |
|---|---|---|
| A5-A8 | Búsqueda | Particularidades de los filtros de ACM, WoS y Scopus; los registros afectados se resolvieron en el cribado. |
| A9-A11 | Cribado y listas | Precribado por reglas como sugerencia; menús desplegables del libro. |
| A12 | Controles | Sustitución de C6 y C7 (originales no indexados). C7 se eligió después de la búsqueda (limitación declarada). |
| A13 | Cribado | Cribado de título y resumen con asistencia de IA. |
| A14-A15 | Texto completo | Problemas de descarga y procedimiento de solicitud (A15 quedó sustituido por A17). |
| A16 | Texto completo | Cuatro estudios no cumplen I5 (usan energía, hardware o señales Wi-Fi, no tráfico ni bitácoras) y no hay un código E que lo recoja. Se propone añadir un motivo de exclusión. |
| **A17** | Texto completo | **Evaluación con título y resumen de los 175 no recuperados.** Se incluyen solo si el resumen verifica I3 e I6; en PRISMA se informan aparte. |
| A18 | Calidad | Selección de 10 ítems de Kitchenham, guía de puntuación y puntuación asistida. |
| A19 | Extracción | Extracción y codificación asistidas; fórmulas añadidas en `11_Extraccion`. |

## 5. Lo que falta

**Tareas que le corresponden a usted (segundo revisor):**
1. **Revisión ciega de las submuestras de `06_Acuerdo`**, sin ver las decisiones de la autora. Con eso se calcula el Kappa, que debe ser ≥ 0,60.

   | Etapa | Registros | Qué se decide |
   |---|---|---|
   | Cribado TA | 164 | Incluir o Excluir |
   | Texto completo | 25 | Incluir o Excluir |
   | Calidad | 27 | Banda Alta, Media o Baja con los 10 ítems |

2. **Aprobar o rechazar los ajustes A5-A19**, sobre todo A17 (evidencia por resumen) y A16 (motivo de exclusión por I5).
3. **Revisar los casos límite** señalados en la fase 3.
4. **Verificar la extracción** de una muestra (columna `Verificado_por` de `11_Extraccion`).

**Tareas de la autora:**
1. Revisar la calidad (`08`) y la extracción (`11`) generadas por reglas, empezando por las submuestras, y corregir lo que no coincida.
2. Si alguna decisión cambia por el consenso, actualizar las cifras de la síntesis.
3. Preparar el diagrama PRISMA 2020 con la caja aparte para los 55 estudios evaluados por resumen.
4. Redactar el artículo con la plantilla de ADCAIJ.

**Una consulta sobre el artículo:** la plantilla de ADCAIJ indica «Please write your text in good English». Hay que confirmar si la revista acepta manuscritos en español o si se redacta en inglés.

## 6. Contenido de `FASE 6 - SINTESIS/`

| Archivo | Qué contiene |
|---|---|
| `Sintesis_RSL.md` | Flujo PRISMA, respuestas a RQ1-RQ6, análisis de sensibilidad, criterios DFIR, limitaciones y guía para leer la calidad. |
| `scripts_y_datos/tc_decisiones.txt` y `tc_decisiones2.txt` | Decisiones de elegibilidad a texto completo de los 126 recuperados: ID, decisión, motivo, páginas y justificación. Son las mismas que están en `05_Elegibilidad_TC`. |
| `scripts_y_datos/tc_resumen.txt` | Los 60 casos evaluados con título y resumen que tienen un resultado de contenido: 55 inclusiones y 5 exclusiones (E6, E7 y por I5). Los otros 115 se excluyeron por E5. Incluye si el resultado es cuantitativo o cualitativo. |
| `scripts_y_datos/ta_decisiones.json` | Decisiones del cribado por título y resumen de los 816 registros. |
| `scripts_y_datos/fase45.py` | Aplica, a cada estudio incluido, las reglas de evidencia de los 10 ítems de calidad (con su página) y las reglas de extracción del diccionario: datasets, protocolos, modelos, métricas, validación, desbalance, reproducibilidad, aporte, limitación y vacío. Genera `fases.json`. |
| `scripts_y_datos/fases.json` | Resultado de `fase45.py`: por estudio, las respuestas de calidad, la banda, los campos de extracción y las páginas de evidencia. |
| `scripts_y_datos/escribir5.py` | Escribe en el libro las decisiones por resumen (05), el instrumento (07), las puntuaciones (08-09), la extracción (11), la codificación (12), las submuestras (06) y los ajustes (14). No modifica ninguna fórmula. |
| `scripts_y_datos/synth.py` | Calcula las estadísticas de la síntesis por RQ, para el total y para el conjunto principal: frecuencias, medianas de F1 y recall por dataset y resultados más bajos. |

**Limitación de reproducibilidad.** Los scripts necesitan además el texto extraído de los PDF y la tabla de los 816 registros, que no se guardaron en la carpeta. Por ahora no pueden ejecutarse tal cual; documentan cómo se obtuvieron los datos. Si se publica el paquete en Zenodo, conviene añadir esos insumos.

## 7. Propuesta de agenda para la reunión

1. Validar los criterios I3/E7 y los casos límite.
2. Discutir la aprobación de A17, la evidencia por resumen y cómo presentarla en PRISMA.
3. Acordar el calendario de la revisión ciega y el cálculo del Kappa.
4. Revisar los hallazgos principales de la síntesis y el enfoque del artículo.
5. Decidir el idioma del manuscrito y la fecha objetivo de envío.
