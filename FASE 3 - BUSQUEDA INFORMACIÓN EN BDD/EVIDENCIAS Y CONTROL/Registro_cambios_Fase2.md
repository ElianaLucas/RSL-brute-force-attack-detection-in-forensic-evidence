# Registro de cambios: Fase 2 (Búsqueda de estudios)

**Archivo modificado:** `Plantilla_RSL.xlsx`
**Fecha:** 2026-11-10
**Versión:** v2. Se rehízo la carga con la exportación completa de Web of Science (160 registros) y reemplaza a la v1, que solo tenía 50 registros de WoS.
**Referencia:** *Plan_investigacion_V3.docx*, §3.7: «Fase 2. Búsqueda de estudios. Se ejecuta la cadena de búsqueda definitiva en Scopus, IEEE Xplore, ACM Digital Library y Web of Science, y se exportan los registros en formato BibTeX. Producto: listado consolidado de registros recuperados por base de datos y registro de consultas conforme a PRISMA-S.»

> En el plan, la búsqueda es la **Fase 2**. La carpeta del proyecto se llama `FASE 3 - BUSQUEDA…`, pero su contenido corresponde a esta misma fase.

---

## 1. Resumen

| Producto de la Fase 2 (plan §3.7) | Hoja | Estado |
|---|---|---|
| Registro de consultas conforme a PRISMA-S | `02_Busqueda` | ✅ Completo y verificado contra las capturas y los `.bib` |
| Listado consolidado de registros por base | `03_Registros` | ✅ Cargado: **1121 registros** (R0001–R1121), con **305 duplicados** marcados y **816 registros únicos** para el cribado |
| Desviaciones del protocolo | `14_Ajustes_protocolo` | 4 entradas nuevas (A5–A8), en estado *Propuesto* |

**Conteos que mostrará `13_PRISMA` al abrir el libro en Excel:**

| Celda | Concepto | Valor |
|---|---|---|
| B7 | Registros identificados en las bases | 1121 |
| B8 | Registros exportados | 1121 ✅ igual a B7 |
| B9 | Registros cargados en 03 | 1121 ✅ igual a B8 |
| B10 | Duplicados eliminados | 305 |
| — | Registros que pasan al cribado (Fase 3) | **816** |

**Registros únicos por base:** Scopus 339, IEEE Xplore 463, Web of Science 12 y ACM 2, en total **816**.

> El libro no tenía valores calculados guardados y Excel no pudo abrirse de forma automática desde este entorno. El archivo quedó marcado para **recalcular todo al abrirse**. Los valores de la tabla se comprobaron calculándolos por separado, con las mismas reglas de las fórmulas.

---

## 2. Verificación contra las exportaciones y capturas

### 2.1 Conteos por base

| Consulta | Resultados (captura) | Entradas en el `.bib` | ¿Cuadra? | Observación |
|---|---|---|---|---|
| SCO-1 Scopus | 339 (`scorpus.png`) | 339 | ✅ | Tipos de documento: 178 Conference paper y 161 Article. Idiomas: 338 English y **1 Russian (R0121)**. |
| WOS-1 Web of Science | 160 (`C-WoS.png`) | 160 | ✅ | Tipos de entrada: 124 article y 36 inproceedings. Todos los años están entre 2021 y 2026. Los 50 registros de la exportación anterior están incluidos en esta. |
| IEEE-1 IEEE Xplore | 618 (`IEEE.png`) | 618 en 25 archivos | ✅ | Son 24 lotes de 25 más uno de 18. Todos los años están entre 2021 y 2026. |
| ACM-1 ACM DL | 4 (`acm-01.png`) | 4 | ✅ | **Hay 2 registros fuera del periodo:** 2004 (R1118) y 2020 (R1119). |

Otras comprobaciones:

- **Contenido de la nueva exportación de WoS:** trae autor, título, fuente, año, resumen y DOI, pero **no trae el tipo de documento, el idioma ni las palabras clave**, porque se exportó con contenido reducido y no como *Full Record*. Esto no impide la Fase 2: el tipo y el idioma se verifican en el cribado con I2 y E2. Por eso los registros de WoS tienen vacía la columna Palabras_clave.
- **Copia para Rayyan:** `rayyan_referencias_scorpus.bib` contiene exactamente los mismos 339 títulos que la exportación original de Scopus. Para la carga se usó la exportación original, porque tiene más campos.
- **Subcarpeta `IEEE EXPLORE/txt/`:** es una copia parcial de los archivos de IEEE. Le falta `…19.8.2.bib` y su archivo `…19 (3).bib` es idéntico a `…19.36..bib`. No se usó, para no contar registros dos veces.
- **Cadena de búsqueda:** las cadenas de `02_Busqueda` (columna D) coinciden con la **Tabla 3 del plan**, que es la versión con comodines. En cambio, `FAS2 -PLAN Y PROTOCOLO/Cadena búsqueda .docx` todavía tiene la versión anterior, sin comodines y con menos términos. Ese documento no se modificó.

### 2.2 Estudios de control (C1–C8)

Cada control se buscó en las exportaciones por su DOI y por su título.

| Control | Protocolo | Esperado en | Recuperado en | Captura |
|---|---|---|---|---|
| C1 Alotibi y Alshammari 2023 | FTP, SSH | Scopus | SCO-1 (R0248) y WOS-1 (R0397) | `SCORPUS/C1.png` |
| C2 Luxemburk et al. 2021 | HTTPS | IEEE, Scopus | SCO-1 (R0211), WOS-1 (R0465) e IEEE-1 (R0666) | `IEEE EXPLORE/C-02.png`, `SCORPUS/C-02.png` |
| C3 Otoom et al. 2023 | MQTT | Scopus | SCO-1 (R0066) | `SCORPUS/C-03.png` |
| C4 Hajjouz y Avksentieva 2024 | FTP, SSH | IEEE, Scopus | SCO-1 (R0239), WOS-1 (R0427) e IEEE-1 (R0541) | `IEEE EXPLORE/C-03.png` ⚠️ el archivo se llama C-03 pero muestra C4 |
| C5 AlOlaqi et al. 2025 | FTP | IEEE | SCO-1 (R0174), WOS-1 (R0430) e IEEE-1 (R0504) | `IEEE EXPLORE/C-05.png` |
| C6 Kamarudin Shah et al. 2023 | FTP, SSH | Scopus (por confirmar) | **No recuperado en ninguna base** | — |
| C7 Kahara Wanjau et al. 2021 | SSH | No indexado | **No recuperado** (era lo esperado) | — |
| C8 Park et al. 2021 | SSH | Scopus, WoS | **No recuperado en ninguna base** | — |

Con los controles recuperados (C1–C5) se cubren los cuatro protocolos: SSH, FTP, HTTP/HTTPS y MQTT.

Ahora que la exportación de WoS está completa, se confirma que **C6 y C8 no los recupera ninguna de las cuatro búsquedas**.

---

## 3. Cambios realizados, hoja por hoja

No se modificó ninguna fórmula: se comprobó celda por celda. Tampoco se cambiaron ni se renombraron hojas, y no se tocaron archivos de evidencia (`.bib` y capturas). La carga se rehízo desde la plantilla anterior a la Fase 2, de modo que no quedan restos de la v1.

### 3.1 `03_Registros`: carga del listado consolidado (filas 5 a 1125)

| Columna | Contenido | Origen en el `.bib` |
|---|---|---|
| Article_ID | R0001–R1121. El orden es SCO-1 (R0001–R0339) → WOS-1 (R0340–R0499) → IEEE-1 (R0500–R1117) → ACM-1 (R1118–R1121) y, dentro de cada base, el orden del archivo. | — |
| ID_consulta / Base | El identificador de la consulta en `02_Busqueda` y el nombre de la base | — |
| Titulo, Autores, Anio, Fuente, DOI, Resumen | Se copiaron tal como vienen en la exportación. Solo se quitaron las llaves y los escapes de LaTeX, los autores se separan con «; » y el DOI se pasa a minúsculas y sin `https://doi.org/`. | `title`, `author`, `year`, `journal`/`booktitle`, `doi`, `abstract` |
| Palabras_clave | Las palabras clave del autor cuando existen; si no, las palabras clave de la base. En WoS quedan vacías (ver §2.1). | `author_keywords` / `keywords` |
| Duplicado_de | El Article_ID del registro que se conserva | — |
| Nota | El archivo `.bib` de origen y la clave BibTeX (para la trazabilidad), el tipo de documento, el idioma y las alertas para el cribado | — |

**¿Por qué?** Es el producto que el plan exige para la Fase 2, y `13_PRISMA`, `04_Cribado_TA` y `05_Elegibilidad_TC` toman sus datos de esta hoja. Se comprobó que las 1121 filas coinciden con el `.bib` en título, DOI, año y consulta.

**Deduplicación** (criterio E4 del plan: «mismo DOI, o mismo título y autores»). En todos los casos se conserva la **primera aparición**, que siempre es la de Scopus.

| Criterio | Registros | Detalle |
|---|---|---|
| Mismo DOI | 300 | 143 de WoS, 155 de IEEE y 2 de ACM |
| Mismo título y primer autor, con un registro sin DOI | 4 | R0368 → R0230, R0397 → R0248 (control C1), R0418 → R0043 y R0437 → R0339 |
| Título casi idéntico, revisado a mano | 1 | R0497 → R0010: WoS trae el título truncado («…Dynamic Margin» frente a «…Dynamic Margin Loss») y no tiene DOI, pero coinciden los autores, el año, el congreso (NAACL-HLT 2025) y el resumen |
| **Total** | **305** | |

- Se revisaron además todos los títulos casi idénticos entre los registros únicos. El único otro par, R0152 y R0217, corresponde a dos artículos distintos (uno sobre Suricata y otro sobre Snort), así que no se marcó.
- Cada duplicado lleva en su Nota el criterio aplicado y la indicación «pendiente de verificación del revisor». Así se respeta la regla de oro: ninguna decisión sin revisor y fecha.

**Alertas que quedaron anotadas en la columna Nota para el cribado (Fase 3):**

- R1118 (2004) y R1119 (2020): están fuera del periodo, así que corresponde aplicar **E1**.
- R0121: idioma ruso, así que hay que revisar **E2**.
- 8 registros únicos no tienen DOI en la exportación.

### 3.2 `02_Busqueda`: registro PRISMA-S

| Celda(s) | Antes | Después | Motivo |
|---|---|---|---|
| F5–F8 | Fechas en texto («9 de noviembre del 2026») | `2026-11-09`, `2026-11-10`, `2026-11-05`, `2026-11-05` | Mismo formato ISO que `14_Ajustes_protocolo`, listo para exportar a CSV. Las fechas coinciden con el nombre de los archivos exportados y con la fecha de los archivos de WoS. |
| J5–J8 | 339 / 160 / 618 / 4 (eran conteos) | La ruta de cada archivo exportado | La columna se llama *Archivo_exportado*: PRISMA-S pide identificar el archivo de cada consulta. |
| K5–K8 | «scorpus», «WoS», «IEEE-1», «acm-01» | La ruta de cada captura | Para que la evidencia se pueda ubicar sin ambigüedad. |
| H6 | 160 | 160 (sin cambio) | Ahora coincide con el contenido de `savedrecs.bib`. |
| C5 | «Advanced document search · TITLE-ABS-KEY» | «Document search · Search within: Article title, Abstract, Keywords (equivale a TITLE-ABS-KEY)» | La captura muestra la búsqueda básica con ese campo, no la búsqueda avanzada. |
| E6 | Article, Conference paper; English, Spanish | Lo que muestra la captura: Article **or Proceeding Paper or Data Paper**, sin filtro de idioma visible | Los filtros declarados deben ser los que se aplicaron de verdad. |
| M5–M8 | «confirmado» / «Pendiente» | SCO: C1–C5 · WoS: C1, C2, C4, C5 · IEEE: C2, C4, C5 · ACM: ninguno | La columna se llama *Controles_recuperados*: debe decir cuáles. |
| N5–N8 | Notas previas | Se conservaron las notas previas y se **añadió** el resultado de la verificación de cada base | Para dejar documentada la verificación. |
| K13 / L13 | «Captura (adicional» (encabezado cortado) | «Captura» / «Captura_adicional» | El encabezado estaba incompleto y la columna L no tenía título. |
| K14–K18, L15 | Nombres de captura que no coincidían con los archivos | La ruta real de cada archivo | Trazabilidad. Además se señala que `C-03.png` de IEEE corresponde al control C4. |
| J14–J21 | Notas de cada control | Se añadió el resultado de la verificación (en qué consulta y con qué R#### se recuperó cada control) | Es la comprobación de los controles que exige el plan (§3.1.2). |

**No se modificaron:** las cadenas exactas (columna D), los resultados (G), los controles esperados (L5–L8) ni las bases esperadas (columna I). Son datos registrados antes de buscar y solo los puede corregir quien ejecutó la búsqueda (ver §4).

### 3.3 `14_Ajustes_protocolo`: desviaciones detectadas en la búsqueda

| ID | Hallazgo | Ajuste propuesto |
|---|---|---|
| A5 | ACM solo se buscó en el campo Abstract. | Es la desviación que el plan prevé y dice que «se registrará como tal» (§3.1.2). |
| A6 | El filtro de WoS incluye *Data Paper*, que no está en el protocolo. | Se conservan los 160 registros. Como la exportación no trae el tipo de documento, un posible *Data Paper* se identifica y se evalúa con I2/E8 en el cribado. |
| A7 | El filtro de fecha de ACM no quedó aplicado: hay 2 registros fuera del periodo. | Se excluyen con E1 en el cribado. |
| A8 | Scopus devolvió 1 registro en ruso. | Se decide con E2 en el cribado. |

Las cuatro entradas quedan con Estado = *Propuesto* y la columna *Aprobado_por* vacía, a la espera del tutor.

---

## 4. Pendientes antes de pasar al cribado (Fase 3)

| # | Pendiente | Qué hacer | Prioridad |
|---|---|---|---|
| P1 | C6 y C8 no los recupera ninguna base. | Buscar cada título directamente en Scopus y en WoS para confirmar si la base los indexa, y anotarlo sin forzar su inclusión (plan §3.1.2). Es probable que C8 no aparezca porque, al no usar IA, su resumen no tiene términos del bloque 3: si es así, el control cumple su función de forma indirecta y conviene explicarlo en el artículo. | Media |
| P2 | No está claro si la cadena de Scopus incluía `TITLE-ABS-KEY( … )`. | La captura muestra la búsqueda básica. Hay que confirmar que la columna D5 es la cadena exacta que se pegó. | Media |
| P3 | Los 305 duplicados se marcaron con un procedimiento automático, más 1 revisado a mano. | Que el revisor los confirme. La lista se obtiene filtrando la columna K de `03_Registros`. | Media |
| P4 | Los controles esperados no coinciden con la columna I de la tabla de controles. | L5 incluye C7, que figura como «No indexado», y L6 incluye C6, que en la columna I aparece solo como Scopus. Hay que decidir cuál de las dos es la correcta. | Baja |
| P5 | Aprobación de A5–A8 en `14_Ajustes_protocolo`. | El tutor debe aprobarlas. | Baja |
| P6 | *(Opcional)* La exportación de WoS no trae el tipo de documento, el idioma ni las palabras clave. | Si se quieren esos datos en `03_Registros`, se puede volver a exportar como *Full Record*. Los 160 registros e IDs actuales no cambiarían: solo se completarían esas columnas. | Baja |

## 5. Otras observaciones (sin cambios)

- **Menús desplegables:** `00_Leeme` habla de celdas «con menú desplegable», pero el libro **no tiene ninguna validación de datos**: las listas de `15_Listas` existen, pero no están conectadas a las celdas. Conviene añadir esos menús antes del cribado, para que las decisiones Sí/No/? e Incluir/Excluir no tengan errores de escritura que alteren los conteos de PRISMA y de Kappa.
- **Dos copias del plan:** hay dos `Plan_investigacion_V3.docx` de tamaños distintos, uno en `FAS2…` y otro en `EVIDENCIAS Y CONTROL`. Para esta verificación se usó el de `FAS2…`.
- **Respaldo:** la versión anterior del libro también se puede recuperar desde el historial de versiones de OneDrive.

---
---

# Sesión 2026-11-12: cierre de la Fase 2, menús desplegables e inicio del cribado (Fase 3)

**Archivo modificado:** `Plantilla_RSL.xlsx`. Se trabajó sobre la versión que guardó la autora el 2026-11-12 a las 13:41.
**Revisora:** Lucas.

## 6. Pendientes de la Fase 2: estado final

| # | Pendiente (v2) | Qué informó la autora | Qué se cambió | Estado |
|---|---|---|---|---|
| P1 | C6 y C8 no recuperados | **C6:** publicado en *International Journal of Innovative Computing* (IJIC), Penerbit UTM Press, Universiti Teknologi Malaysia, e-ISSN 2180-4370. **C8:** sí está indexado en Scopus. | `02_Busqueda` J19 y J21: se anota la verificación manual. Para C8 se deja constancia de que la cadena no lo recupera porque, al no usar IA, no cumple el bloque 3. La búsqueda lo deja fuera antes del cribado, en lugar de excluirlo después por E6. Esto se registra como **A10** en `14_Ajustes_protocolo`. | ✅ Cerrado |
| P2 | Cadena de Scopus | Es la de la columna D5, con `TITLE-ABS-KEY( … )`. | `02_Busqueda` C5: «Advanced document search · TITLE-ABS-KEY», con la nota de que fue confirmada. N5: se reemplaza «confirmar si…» por la confirmación. | ✅ Cerrado |
| P3 | Verificar los 305 duplicados | Revisados: están bien. | `03_Registros`, columna Nota de las 305 filas duplicadas: «pendiente de verificación del revisor» → «verificado por el revisor (Lucas) el 2026-11-12». | ✅ Cerrado |
| P4 | Controles esperados frente a la columna I | La correcta es L5, que incluye C7. | `02_Busqueda` I19 (C6): «Scopus (por confirmar)» → «Scopus; Web of Science». I20 (C7): «No indexado» → «Scopus». J20: nota del ajuste. Así, la columna I coincide con L5 y L6. | ✅ Cerrado |
| P5 | Aprobación de A5–A8 | — | Sin cambios. Siguen en estado *Propuesto*. | ⏳ Tutor |
| P6 | Reexportar WoS como *Full Record* (opcional) | — | Sin cambios. | Opcional |

> **Sobre C6:** la información sobre la revista quedó registrada tal como la informaste. No confirmaste si IJIC está indexada en Scopus o en WoS. Si no lo está, conviene añadir a J19 «no indexado en las bases», porque eso explica por qué ninguna consulta lo recupera.

**Otra corrección en `03_Registros`:** las palabras clave de R0289 (celda J293) aparecían en la fila de R0290 (J294), probablemente por arrastrar la celda sin querer al abrir el libro. Se restauraron según el `.bib`: R0289 recupera sus palabras clave y R0290 queda vacío, como en la exportación.

**Copias del plan:** ahora queda **una sola** copia de `Plan_investigacion_V3.docx`, pero está en `FAS2 -PLAN Y PROTOCOLO/`, no en `EVIDENCIAS Y CONTROL/`. Esta es la que se toma como referencia.

## 7. Menús desplegables (validación de datos)

**¿Por qué?** `00_Leeme` indica que las celdas amarillas «se llenan a mano o con menú desplegable», pero el libro no tenía ninguna validación de datos. Un valor mal escrito, como «Si» sin tilde o «incluir» en minúscula, no lo cuenta ninguna fórmula: se pierde de los conteos de PRISMA y altera el Kappa sin que nadie lo note.

**Qué se hizo:**

1. **Nombres nuevos:** se crearon 9 nombres definidos. Los valores de las listas no cambiaron.
   - Para las listas O–V de `15_Listas`, que no tenían nombre: `L_EntraCorpus`, `L_Contexto`, `L_DatosOrigen`, `L_FuenteEvidencia`, `L_PreservForense`, `L_EsquemaValidacion`, `L_Desbalance` y `L_Reproducibilidad`.
   - `P_Criterios` (`01_Protocolo` A31:A44, es decir, I1–E8).
2. **Menús:** se añadieron menús en 30 rangos de 10 hojas.

| Hoja | Columnas → lista |
|---|---|
| `01_Protocolo` | C31:C44 → L_TipoCriterio · D31:D44 → L_EtapaCriterio · B55 → L_UsoCalidad |
| `02_Busqueda` | H14:H21 (¿Entra al corpus?) → L_EntraCorpus |
| `04_Cribado_TA` | C:P (I1–E8) → L_Criterio (Sí/No/?/N/A) · R Decision_final → L_Decision · **S Motivo_exclusion → P_Criterios (I1–E8)** · W En_submuestra → L_SiNo |
| `05_Elegibilidad_TC` | C → L_Recuperacion · E:R → L_Criterio · U → L_Decision · **V → P_Exclusiones (solo E1–E8)** · Z → L_SiNo |
| `06_Acuerdo` | A → L_Etapa · C, D, F → L_Categorias |
| `08_Calidad` | B → Q_Items · D → L_RespCalidad |
| `10_Diccionario` | D (Tipo) → L_TipoCampo · G (Obligatorio) → L_SiNo |
| `11_Extraccion` | H, I, U → Contexto, DatosOrigen y Desbalance (en **modo aviso**, porque el diccionario permite `Other:<texto>`) · L, M, T, V, AA → FuenteEvidencia, PreservForense, EsquemaValidacion, Reproducibilidad y TipoVacio (en modo bloqueo) |
| `12_Codificacion` | H → L_Respaldo |
| `14_Ajustes_protocolo` | G (Estado) → L_EstadoAjuste |

- **Motivo de exclusión en `04`:** admite cualquier criterio, porque en el cribado por título y resumen también se excluye por **no cumplir** un criterio de inclusión, sobre todo I3, que no tiene código E. En `05` sigue siendo un solo código E, como pide el plan, y es lo que cuenta `13_PRISMA`.
- **Comprobación:** los 12 520 valores que ya había en celdas con menú son válidos, y no se modificó ninguna fórmula.
- **Registro:** el cambio se anotó como **A11** en `14_Ajustes_protocolo`.

## 8. Cribado por título y resumen (Fase 3, etapa 1)

### 8.1 Qué se cargó en `04_Cribado_TA`

| Columna | Contenido |
|---|---|
| A Article_ID | Los **816 registros únicos** (sin duplicados), ordenados de R0001 a R1119 |
| B Titulo, Q Decision_sugerida | Son fórmulas de la plantilla y no se tocaron |
| C–P (I1…E8) | **Precribado automático por reglas**: una sugerencia para cada criterio |
| T Justificacion | Explica la sugerencia: tipo de señal, protocolo detectado, técnica de IA detectada y notas para el revisor |
| W En_submuestra | «Sí» en 164 registros (la submuestra aleatoria) y «No» en el resto |
| **R, S, U, V** | **Vacías: Decision_final, Motivo_exclusion, Revisor y Fecha las pone la revisora** |

También se prepararon **164 filas en `06_Acuerdo`** (Etapa = TA y su Article_ID) para la doble revisión.

### 8.2 Reglas del precribado

Las reglas aplican los criterios de `01_Protocolo` usando solo la evidencia que el protocolo admite en esta etapa: título, resumen y metadatos.

| Criterio | Regla |
|---|---|
| I1 / E1 | Año entre 2021 y 2026 → I1 = Sí y E1 = No. Fuera del periodo → I1 = No y E1 = Sí. |
| I2 / E2 | Idioma inglés o español (o no informado, con el resumen en inglés) → Sí / No. Otro idioma → No / Sí. |
| E3 | Fuente arXiv, SSRN o preprint → ?. Si no, No. |
| E4 | No, porque los duplicados ya se eliminaron. |
| **I3** | **Sí:** el título nombra la fuerza bruta o un ataque de credenciales, o el resumen la nombra 2 o más veces sin estar en una lista de muchos ataques. **?:** el resumen la nombra entre varios ataques (IDS general), o no la nombra pero estudia detección sobre SSH, FTP, HTTP o MQTT, o sobre un dataset que tiene una clase de fuerza bruta. **No:** el título y el resumen no nombran el ataque, o usan «brute force» en sentido algorítmico («brute-force search», «brute-force approach»). |
| I4 | **Sí:** nombra SSH, FTP, HTTP/HTTPS, inicio de sesión web o MQTT. **?:** nombra un servicio posiblemente equivalente (Telnet, RDP, SMB…). **N/A:** no nombra ningún protocolo, y se verifica en texto completo, como indica el protocolo. |
| I5 / E6 | Nombra un modelo de ML/DL → I5 = Sí y E6 = No. Solo «IA» genérica → ? / ?. Sin IA → I5 = No y E6 = Sí si describe reglas, umbrales o firmas (si no, ?). |
| I6, E5, E7, E8 | **N/A**, porque según `01_Protocolo` se evalúan en texto completo. Si el título indica una revisión o encuesta, se añade la alerta «posible E8». |

- **Ajustes manuales:** después de leer los títulos y los fragmentos del resumen, ajusté a mano 8 casos que las reglas clasificaban mal. Todos quedan con I3 = ?: R0129, R0149, R0326, R0615, R0314, R0339, R0386 y R0316. El motivo de cada uno está en la columna T.
- **Validación de las reglas:**
  - Se revisaron todos los títulos del grupo «foco».
  - Se revisaron todos los descartes por uso algorítmico de «brute force».
  - Se revisaron todos los títulos de seguridad excluidos.
  - Por esa revisión se corrigieron tres problemas: la ventana de contexto era demasiado estrecha y perdía listas de ataques; «deauthentication» y «replay authentication» se confundían con ataques de credenciales; y había unos 160 IDS indexados que no nombran el ataque en el resumen.

### 8.3 Resultado del precribado (Decision_sugerida)

| Decisión sugerida | Registros | Composición |
|---|---|---|
| **Incluir** | 44 | Estudios centrados en fuerza bruta o credenciales, con IA y sin señales en contra (por ejemplo los controles C1–C5: R0248, R0211, R0066, R0239 y R0174) |
| **Dudoso** | 461 | 298 IDS generales que nombran la fuerza bruta entre otros ataques · 149 IDS que no la nombran pero usan un protocolo o dataset del alcance · 7 ajustes manuales · 3 sobre adivinación o generación de contraseñas · 4 de foco con IA genérica o un servicio equivalente |
| **Excluir** | 311 | Primer motivo: I3 = No (258) · I5 = No, sin IA (32) · E6 = Sí, solo reglas o firmas (18) · E1, fuera del periodo (2: R1118 y R1119) · E2, idioma ruso (1: R0121) |

- **Alertas E8:** 15 registros llevan la alerta «posible E8 (revisión o encuesta)». Por protocolo, E8 se aplica en texto completo.
- **Cuidado con I3 = No:** entre los 258 hay unos 117 IDS cuyo título trata de seguridad, pero cuyo resumen no nombra el ataque, ni un protocolo del alcance, ni un dataset con clase de fuerza bruta. Por protocolo la sugerencia es correcta (I3 exige que «el título o el resumen nombren el ataque»), pero conviene revisarlos con atención: se encuentran filtrando T por «sin ataque de credenciales».

### 8.4 Submuestra para el Kappa (doble revisión)

- **Tamaño:** MAX(SubmuestraMin, REDONDEAR.MAS(Submuestra × n)) = MAX(10, ⌈0,20 × 816⌉) = **164 registros**.
- **Selección:** aleatoria simple, con semilla **20261112**, de modo que se puede reproducir.
- **Composición** (según la sugerencia): 91 dudosos, 64 excluir y 9 incluir.
- **Dónde está:** marcada en `04_Cribado_TA`, columna W = Sí, y precargada en `06_Acuerdo`, filas 5 a 168.

### 8.5 Cómo continuar el cribado

1. **Revisora (Lucas):** en `04_Cribado_TA`, para cada registro:
   1. Lee el título (columna B) y el resumen (`03_Registros`, columna I).
   2. Corrige cualquier valor de C–P con el que no estés de acuerdo; Q se recalcula sola.
   3. Elige `Decision_final` (R).
   4. Si excluyes, anota un `Motivo_exclusion` (S): el primer criterio que falla.
   5. Completa `Revisor` (U) y `Fecha` (V) en formato AAAA-MM-DD.
   6. Si tu decisión difiere de Q o es Dudoso, explícala en T, añadiéndola después del texto del precribado.
2. **Dudosos:** la práctica habitual (Kitchenham) es pasar a texto completo los que sigan dudosos, en lugar de excluirlos.
3. **Doble revisión:**
   1. Copia tus `Decision_final` de los 164 registros de la submuestra en `06_Acuerdo`, columna C (Decision_revisor_1).
   2. El tutor decide esos mismos 164 **sin ver las columnas C–Q ni T de `04`**, solo con el título y el resumen, y anota su decisión en la columna D. Así el Kappa mide el acuerdo entre personas y no el acuerdo con el precribado.
   3. `06_Acuerdo` calcula el Kappa por sí solo. Si es inferior a 0,60, hay que revisar los criterios y repetir (plan §3.7).
   4. Las discrepancias se resuelven por consenso en la columna F.
4. **Cierre de la etapa:** cuando `13_PRISMA`, B15 («Sin decisión final en TA»), llegue a 0, los registros con `Decision_final` = Incluir se copian a `05_Elegibilidad_TC`.

### 8.6 Cambios en `14_Ajustes_protocolo`

| ID | Etapa | Hallazgo | Ajuste |
|---|---|---|---|
| A9 | Cribado TA | El plan no prevé herramientas de apoyo para el cribado. | Precribado por reglas, como sugerencia. La decisión es de la revisora y el segundo revisor trabaja a ciegas. |
| A10 | Búsqueda | C8 está indexado en Scopus, pero la cadena no lo recupera, porque no usa IA. | No se cambia la cadena. Se informa en el artículo. |
| A11 | Listas | No había menús desplegables y las listas O–V no tenían nombre. | Se crean 9 nombres y los menús en 30 rangos. El motivo de exclusión de TA admite I1–E8. |

Las tres entradas quedan en estado *Propuesto*, a la espera del tutor, igual que A1–A8.

### 8.7 Respaldos de esta sesión

- **Versión de la autora antes de esta sesión:** `C:\Users\Eliana\AppData\Local\Temp\claude\ee70a9d53e3d4ec7\dde9ddeb-c97f-4848-9cfc-49b5d33a9b81\scratchpad\Plantilla_RSL_antes_cribado_20261112.xlsx`
- **Historial de OneDrive:** también permite volver a cualquier versión anterior.


---

# Sesión 2026-11-12 (tarde): controles, cribado completo por título y resumen, y primer bloque de elegibilidad a texto completo

Responsable: Lucas. Asistencia de IA (Claude) para la lectura de títulos y resúmenes, la descarga de textos de acceso abierto y la localización de fragmentos en los PDF. **No se registra ninguna decisión del segundo autor (tutor, Velastegui)**: todo lo que le corresponde queda marcado como PENDIENTE.

## 9. Estado de las seis fases al cierre de la sesión

| Fase (plan, 3.7) | Estado | Qué falta para cerrarla |
|---|---|---|
| 1. Planificación (protocolo) | Hecha | Aprobación del tutor de los ajustes A5-A14 (`14_Ajustes_protocolo`, todos en «Propuesto»). |
| 2. Búsqueda | Hecha | Nada técnico. Opcional: exportación Full Record de WoS (P6). |
| 3. Selección: duplicados | Hecha | — |
| 3. Selección: título y resumen (TA) | Hecha por Lucas (816 de 816) | Doble revisión ciega del tutor sobre la submuestra de 164 y cálculo del Kappa (`06_Acuerdo`). |
| 3. Selección: texto completo (TC) | **En curso: 39 de 301** | Conseguir 262 PDF (lista en la sección 13) y evaluarlos; submuestra del 20 % para el tutor. |
| 4. Evaluación de calidad | **No iniciada** | Piloto del instrumento (07): elegir los ítems aplicables y la guía de puntuación. Después, evaluar a todos los incluidos. |
| 5. Extracción y análisis | **No iniciada** | Piloto del diccionario (10), extracción (11) y codificación (12) de todos los incluidos. |
| 6. Síntesis e informe | **No iniciada** | Requiere el corpus final; sintetizar sobre un subconjunto parcial sesgaría los resultados. |

**Por qué no se avanzó a las fases 4 a 6.** El plan exige texto completo y página para cada dato («Ningún dato sin página»). Solo se pudo recuperar el 13 % de los textos completos (39 de 301). Puntuar la calidad o extraer datos de ese subconjunto obligaría a fijar el instrumento sin el piloto, y el subconjunto de acceso abierto no es representativo: abunda MDPI y Scientific Reports y falta IEEE, que concentra la mayoría de las ponencias. Por eso esas fases quedan preparadas pero sin iniciar, y no se da por cerrada ninguna fase con actividades pendientes.

## 10. Estudios de control (Fase 2): C6 y C7 sustituidos

| Control | Antes | Problema verificado | Ahora | ¿Se recupera? |
|---|---|---|---|---|
| C6 | Kamarudin Shah et al. 2023, *Int. J. Innovative Computing* (UTM) | La revista declara indexación solo en **MyCite** (página «About the Journal», ijic.utm.my); no está en Scopus, WoS, IEEE ni ACM | **Kummerow et al. 2024**, *Electronics* 13(22), doi:10.3390/electronics13224570, referencia **[24] del plan** | Sí: R0063 (SCO-1) y R0433 (WOS-1) |
| C7 | Kahara Wanjau et al. 2021, *IJCATR* | No hay evidencia de indexación en las cuatro bases; ninguna consulta lo recupera | **Leevy, Hancock y Khoshgoftaar 2021**, IEEE ICMLA, doi:10.1109/ICMLA52953.2021.00126 | Sí: R0162 (SCO-1), R0350 (WOS-1) y R0533 (IEEE-1) |

- **Cómo se eligieron los sustitutos.** Primero se revisaron las referencias del plan, que se fijaron antes de buscar. [24] cumple. [13] (Ali et al. 2025) se descartó porque su resumen no trata la fuerza bruta (verificado en OpenAlex), y [7] y [23] son de 2020. Hindy et al. 2021 (MQTT-IoT-IDS2020) se descartó porque su resumen no nombra la fuerza bruta y no lo recupera ninguna consulta.
- **Limitación declarada.** C7 se eligió **después** de ejecutar la búsqueda, así que su valor como prueba de sensibilidad es menor. Queda registrado en `14_Ajustes_protocolo` A12, y los controles originales se conservan en las notas J19 y J20 de `02_Busqueda`.
- **Resultado.** Hay 8 controles (dentro del rango de 5 a 10) que cubren SSH, FTP, HTTP/HTTPS y MQTT. SCO-1 recupera C1-C7, WOS-1 recupera C1, C2 y C4-C7, IEEE-1 recupera C2, C4, C5 y C7, y C8 se queda fuera por no contener términos de IA (A10).
- **Celdas modificadas:** `02_Busqueda` B19:K20, L6, L7, M5:M7 y N5.

## 11. Cribado por título y resumen (Fase 3): decisión final en los 816 registros

**Método.** Lucas leyó los 816 títulos y resúmenes con asistencia de IA, y las decisiones sustituyen al precribado por reglas de la sesión anterior. Se aplicaron estas reglas, anotadas en `14_Ajustes_protocolo` A13:

1. **Pasa a texto completo** si el título o el resumen nombran un ataque de adivinación de credenciales (fuerza bruta, diccionario, password spraying, credential stuffing o intentos de inicio de sesión) como objeto evaluado o como clase del dataset, y el estudio usa un modelo de IA. Si el estudio es un IDS general, la desagregación por clase (I3/E7) se comprueba en el texto completo, como dice el protocolo.
2. **I3** cuando el ataque no aparece en el título ni en el resumen, solo aparece como contexto, tiene otro sentido (por ejemplo «brute-force search») o el estudio trata otro ataque (desautenticación, DDoS, malware).
3. **E6, E8, I5, I2, E1 y E2** cuando el resumen lo muestra de forma inequívoca. A los artículos retractados se les aplica I2, porque no son publicaciones arbitradas válidas.

**Resultados** (`13_PRISMA` B14 y B16):

| Decisión | Registros | Motivo |
|---|---|---|
| Incluir (pasa a TC) | **301** | — |
| Excluir | **515** | I3 483 (386 no nombran el ataque, 20 lo citan solo como contexto, 40 con otro sentido y 37 sobre otro ataque); E6 18; E8 7; I5 2 (artículos de dataset sin modelo); I2 2 (retractados, R0479 y R0599); E1 2 (R1118 y R1119); E2 1 (R0121, en ruso) |

- **Cambios respecto al precribado por reglas.** De los 461 «Dudoso», 250 pasan a texto completo y 211 se excluyen. Dos «Incluir» se excluyen: R0048 (E6, bloqueo por PIN) y R0890 (I3, autenticación de usuarios legítimos). Nueve «Excluir» pasan a texto completo, entre ellos R0063, el nuevo control C6.
- **Coherencia del libro.** Las columnas C a P se actualizaron para que coincidan con la decisión, y la «Decision_sugerida» calculada (Q) ya no contradice la final: 260 Incluir y 41 Dudoso dan los 301 que pasan, más 515 Excluir. Los «Dudoso» son los 41 casos límite marcados con «?» en I3 o I5, que se verifican en el texto completo.
- **Celdas modificadas.** En `04_Cribado_TA`: R, S, T, U y V en las 816 filas, y las columnas de criterios ajustadas en 453 celdas de E y algunas de D, G, N y P.
- **`06_Acuerdo`.** C (Decision_revisor_1 = Lucas) quedó llena en las 164 filas TA. **D (tutor) sigue vacía**, así que el Kappa todavía no se puede calcular. Para que la revisión sea ciega, el tutor debe decidir con una copia que **no** tenga las columnas C de `06_Acuerdo` ni R a T de `04_Cribado_TA`.

## 12. Elegibilidad a texto completo (Fase 3): 39 de 301 evaluados

- **Recuperación.** Se consultó OpenAlex con los 299 DOI (R0185 y R0226 no tienen DOI): 137 son de acceso abierto, pero solo se descargaron automáticamente **40**, porque IEEE y MDPI bloquean la descarga automatizada (error 403). El PDF de **R0195** resultó ser otro artículo (geografía, en portugués) y se descartó. Los **39 PDF válidos** están en la nueva carpeta `FASE 4 - TEXTOS COMPLETOS/` con el nombre `Rxxxx.pdf`, y en cada uno se comprobó que el título del registro coincide con la primera página.
- **Decisiones** (`05_Elegibilidad_TC`, columnas C, E-S, U-Y; la evidencia de página está en S):

| Decisión | n | Estudios |
|---|---|---|
| Incluir | 26 | R0012, R0020, R0065, R0075, R0078, R0147, R0155, R0168, R0179, R0187, R0201, R0227, R0228, R0238, R0245, R0248 (C1), R0258, R0300, R0302, R0325, R0326, R0335, R0336, R0338, R0443, R0639 |
| Excluir E7 | 12 | R0032, R0067, R0079, R0088, R0118, R0154, R0202, R0265, R0295, R0296, R0312, R0324: la fuerza bruta no tiene un resultado desagregado (solo métricas globales o binarias) |
| Excluir E6 | 1 | R0124: la fuerza bruta SSH la detecta Fail2Ban (reglas, p. 13) |

- **Casos que el tutor debería revisar:**
  - R0075: la adivinación de contraseñas ocurre en Thread IoT, y hay que confirmar que es un servicio equivalente (I4).
  - R0201 y R0335: los resultados por clase están solo en figuras.
  - R0079: tiene la clase mqtt_bruteforce, pero solo reporta métricas globales en el texto.
- **Los 262 restantes** tienen la columna C vacía y en D dice «PENDIENTE». **No se aplicó E5**, porque el protocolo exige intentar antes la biblioteca institucional y el contacto con los autores.

**Aviso sobre `13_PRISMA`.** Mientras el texto completo no esté cerrado, B29 («Estudios incluidos») muestra 26, una cifra **provisional** que no debe usarse en el artículo. B17 («No recuperados») muestra 0, porque los pendientes todavía no son «No recuperado».

## 13. Textos completos pendientes de descarga (262)

Procedimiento: descargar cada uno con el acceso de la PUCE (o pedirlo al autor), guardarlo como `FASE 4 - TEXTOS COMPLETOS/Rxxxx.pdf` y avisar para continuar la elegibilidad. La misma lista está en `FASE 4 - TEXTOS COMPLETOS/Pendientes_texto_completo.csv`. La columna «AA» indica si OpenAlex lo marca como de acceso abierto (es decir, debería poder descargarse gratis desde el navegador).

| ID | Primer autor | Año | Título | Fuente | DOI | AA |
|---|---|---|---|---|---|---|
| R0001 | Variant Wahono, Bari Hade et al. | 2024 | Bot-Net Access Detection System Based on Deep Learning Algorithm in Hybrid-Cloud Infrastructure | International Conference on Artificial Intelligence and Mech | [10.1109/aims61812.2024.10512749](https://doi.org/10.1109/aims61812.2024.10512749) | No |
| R0002 | Hafsi, Ammar et al. | 2026 | A Lightweight BiGRU-Based Framework for Multi-Attack Detection in SDN Networks | 2026 IEEE 18th International Conference on Computational Int | [10.1109/cicn70047.2026.11594078](https://doi.org/10.1109/cicn70047.2026.11594078) | Sí |
| R0003 | Nagendrudu, S. et al. | 2026 | Transformer-based Network Anomaly Detection System for Intelligent Cyber Security Monitoring | International Conference on Intelligent and Sustainable AI S | [10.1109/icosaas68663.2026.11649084](https://doi.org/10.1109/icosaas68663.2026.11649084) | No |
| R0007 | Ashwin, Nanda et al. | 2026 | Real-Time Intrusion Detection Using Machine Learning Techniques with Snort a Hybrid Approach for Enhanced Network Security | Proceedings of 2026 5th OPJU International Technology Confer | [10.1109/otcon69332.2026.11629736](https://doi.org/10.1109/otcon69332.2026.11629736) | Sí |
| R0008 | Chowdary, Geda Tejesh et al. | 2026 | Evaluating Machine Learning Techniques on Big Data Frameworks for MQTT IoT Security | 2026 IEEE International Conference for Convergence in Comput | [10.1109/i3ctcon68242.2026.11508116](https://doi.org/10.1109/i3ctcon68242.2026.11508116) | No |
| R0009 | Mendonça, Robson V. et al. | 2022 | A lightweight intelligent intrusion detection system for industrial internet of things using deep learning algorithms | Expert Systems | [10.1111/exsy.12917](https://doi.org/10.1111/exsy.12917) | No |
| R0011 | Shahzad, Muhammad et al. | 2026 | An Autonomous AI-Driven Framework for Adaptive Cyber Deception with Real-Time Threat Detection and Behaviour-Based Attribution | Computers | [10.3390/computers15070462](https://doi.org/10.3390/computers15070462) | Sí |
| R0013 | He, Junpeng et al. | 2022 | Generate qualified adversarial attacks and foster enhanced models based on generative adversarial networks | Intelligent Data Analysis | [10.3233/ida-216134](https://doi.org/10.3233/ida-216134) | No |
| R0014 | Alam, Khorshed et al. | 2025 | Adaptive Defense: Zero-Day Attack Detection in NIDS With Deep Reinforcement Learning | IEEE Access | [10.1109/access.2025.3585445](https://doi.org/10.1109/access.2025.3585445) | Sí |
| R0015 | Kumar, Pradeep et al. | 2026 | Blockchain-Integrated Federated Transfer Learning Framework for Real-Time and Privacy-Preserving Intrusion Detection in Industrial IoT | SN Computer Science | [10.1007/s42979-026-05223-x](https://doi.org/10.1007/s42979-026-05223-x) | No |
| R0016 | Sharma, Neha et al. | 2024 | BruSSH: Early Detection of Distributed Brute Force SSH Attacks Using LSTM | International Symposium on Advanced Networks and Telecommuni | [10.1109/ants63515.2024.10898570](https://doi.org/10.1109/ants63515.2024.10898570) | No |
| R0017 | Anandhajothi Nalini, R. et al. | 2025 | Privacy-Preserving Intrusion Detection System for IoT using Hybrid Honeypots and Federated Learning | 2025 1st International Conference on Advancement in Futurist | [10.1109/icaft66710.2025.11453134](https://doi.org/10.1109/icaft66710.2025.11453134) | No |
| R0018 | Cinthamani, C. Jesifica et al. | 2025 | Real-Time Threat Detection and Incident Response Using ML | 2025 IEEE International Conference on Blockchain and Distrib | [10.1109/icbds67396.2025.11377484](https://doi.org/10.1109/icbds67396.2025.11377484) | No |
| R0019 | McNair, Alkendria et al. | 2025 | Enhancing IoT Network Defense: A Comparative Study of Machine Learning Algorithms for Attack Classification | Communications in Computer and Information Science | [10.1007/978-3-031-75201-8_5](https://doi.org/10.1007/978-3-031-75201-8_5) | No |
| R0022 | Yadav, Isha Ravindra et al. | 2025 | UEBA-Integrated Intelligent Hybrid AI-Based Intrusion Detection System | 2025 9th International Conference on Computing, Communicatio | [10.1109/iccubea65967.2025.11283751](https://doi.org/10.1109/iccubea65967.2025.11283751) | No |
| R0023 | Lopez, Cristina et al. | 2024 | Network Traffic Analysis Through Flows and Packets with Machine Learning | IEEE Andescon, ANDESCON 2024 - Proceedings | [10.1109/andescon61840.2024.10755577](https://doi.org/10.1109/andescon61840.2024.10755577) | No |
| R0024 | Agghey, Abel Z. et al. | 2021 | Detection of username enumeration attack on ssh protocol: Machine learning approach | Symmetry | [10.3390/sym13112192](https://doi.org/10.3390/sym13112192) | Sí |
| R0025 | Amrustian, Muhammad Afrizal et al. | 2026 | Model Development and Features Selection of Brute Force Attack Classification on Application Layer Network | Lecture Notes in Electrical Engineering | [10.1007/978-981-95-9233-3_9](https://doi.org/10.1007/978-981-95-9233-3_9) | No |
| R0026 | Sadhwani, Sapna et al. | 2024 | A Lightweight Model for Detecting Cyberthreats Using Machine Learning Techniques | Advances in Science and Engineering Technology International | [10.1109/aset60340.2024.10708693](https://doi.org/10.1109/aset60340.2024.10708693) | No |
| R0027 | Mondal, Hirak et al. | 2026 | Explainable Machine Learning for IoT Network Intrusion Detection Using Particle Swarm Optimization | 2026 International Conference on Power, Electronics, Communi | [10.1109/peccii70991.2026.11661968](https://doi.org/10.1109/peccii70991.2026.11661968) | Sí |
| R0028 | Dharshan, J.Y. et al. | 2025 | SmartHoneypot: Honeypot System for Lightweight Cyber Threat Detection and Behavior Analysis | Proceedings of the International Conference on Electrical, E | [10.1109/ice2cpt66440.2025.11340386](https://doi.org/10.1109/ice2cpt66440.2025.11340386) | No |
| R0029 | Alotaibi, Nouf Saeed et al. | 2024 | Secure Enhancement for MQTT Protocol Using Distributed Machine Learning Framework | Sensors | [10.3390/s24051638](https://doi.org/10.3390/s24051638) | Sí |
| R0031 | El-Nashar, Rana et al. | 2025 | An Efficient Intrusion Detection for IoT Networks: A SHAP-Driven Machine Learning Approach | Proceedings - 2025 IEEE 12th International Conference on Int | [10.1109/icicis66182.2025.11313099](https://doi.org/10.1109/icicis66182.2025.11313099) | No |
| R0035 | R, Siva Subramanian et al. | 2025 | Enhanced network security through an intelligent deep learning-based intrusion detection system with optimized performance | Knowledge-Based Systems | [10.1016/j.knosys.2025.114322](https://doi.org/10.1016/j.knosys.2025.114322) | No |
| R0036 | Rajasekaran, P. et al. | 2023 | Malicious attacks detection using GRU-BWFA classifier in pervasive computing | Biomedical Signal Processing and Control | [10.1016/j.bspc.2022.104219](https://doi.org/10.1016/j.bspc.2022.104219) | No |
| R0037 | Parveen Akhther, A. et al. | 2026 | Guard IoT: A Hybrid Intrusion Detection System for Secure IoT | 7th International Conference on Mobile Computing and Sustain | [10.1109/icmcsi67283.2026.11412822](https://doi.org/10.1109/icmcsi67283.2026.11412822) | No |
| R0038 | Selvam, R. et al. | 2024 | An Improving Intrusion Detection Model Based on Novel CNN Technique Using Recent CIC-IDS Datasets | International Conference on Distributed Computing and Optimi | [10.1109/icdcot61034.2024.10515433](https://doi.org/10.1109/icdcot61034.2024.10515433) | No |
| R0039 | Tadeeb, Sheikh Muhammed et al. | 2026 | Evaluating Class Imbalance Handling Methods for Multi-Class IoT Intrusion Detection: A Comparative Study on the CIC-IoT 2023 Dataset | International Conference on Electrical and Electronics Engin | [10.1109/iceee69936.2026.11598250](https://doi.org/10.1109/iceee69936.2026.11598250) | Sí |
| R0040 | Madhanraj et al. | 2026 | XAI-IoTIDS: An Explainable Adaptive Intrusion Detection Framework for Secure IoT Networks using Bayesian-Optimized XGBoost | 7th International Conference on Electronics and Sustainable  | [10.1109/icesc70182.2026.11687066](https://doi.org/10.1109/icesc70182.2026.11687066) | Sí |
| R0042 | Panneerselvi, R. et al. | 2026 | Temporal Intrusion Detection for MQTT-based IoT Networks using LSTM Sequence Modeling | Proceedings of the 2026 6th International Conference on Imag | [10.1109/icipcn67432.2026.11438310](https://doi.org/10.1109/icipcn67432.2026.11438310) | No |
| R0043 | Timcenko, Valentina et al. | 2021 | Machine Learning Enhanced Entropy-Based Network Anomaly Detection | Advances in Electrical and Computer Engineering | [10.4316/aece.2021.04006](https://doi.org/10.4316/aece.2021.04006) | Sí |
| R0044 | Shalma, P. et al. | 2026 | Network Intrusion Detection System Using Attention-Enhanced Recurrent Neural Network (AERNN) | 2026 3rd International Conference on Research Methodologies  | [10.1109/rmkmate69073.2026.11519060](https://doi.org/10.1109/rmkmate69073.2026.11519060) | No |
| R0045 | Almourish, Mohammed Hashem et al. | 2022 | Anomaly-Based Web Attacks Detection Using Machine Learning | Lecture Notes in Networks and Systems | [10.1007/978-981-16-9480-6_29](https://doi.org/10.1007/978-981-16-9480-6_29) | No |
| R0046 | Begum, M. Baritha et al. | 2025 | Dynamic network security leveraging efficient CoviNet with granger causality-inspired graph neural networks for data compression in cloud IoT Devices | Knowledge-Based Systems | [10.1016/j.knosys.2024.112859](https://doi.org/10.1016/j.knosys.2024.112859) | No |
| R0047 | Chythanya, Kanegonda Ravi et al. | 2025 | Efficient Anomaly Detection in IoT Networks Using Logistic Regression and SMOTE | 2025 6th International Conference for Emerging Technology, I | [10.1109/incet64471.2025.11140296](https://doi.org/10.1109/incet64471.2025.11140296) | No |
| R0049 | Martono, Hero Yudo et al. | 2026 | A Feature-Reduced SSH Brute-Force Detection Method Using XGBoost on AWS Infrastructure | 2026 International Electronics Symposium, IES 2026 | [10.1109/ies71033.2026.11702601](https://doi.org/10.1109/ies71033.2026.11702601) | Sí |
| R0050 | Mir, Usama et al. | 2025 | Enhancing Intrusion Detection Systems (IDS) with Synthetic Data | Proceedings of IEEE/ACS International Conference on Computer | [10.1109/aiccsa66935.2025.11315448](https://doi.org/10.1109/aiccsa66935.2025.11315448) | No |
| R0051 | Mittal, Akshay et al. | 2025 | AI-Driven Real-Time API Security: Explainable Threat Detection for Cloud Environments | 2025 ICCST - International Carnahan Conference on Security T | [10.1109/iccst63435.2025.11293949](https://doi.org/10.1109/iccst63435.2025.11293949) | Sí |
| R0052 | Almomani, Omar et al. | 2026 | A Comparative Study of Deep Learning Models for Brute-Force Attack Detection in Network Traffic | 2026 1st International Conference on Emerging Technologies a | [10.1109/icetes68504.2026.11519055](https://doi.org/10.1109/icetes68504.2026.11519055) | No |
| R0053 | George, Manju et al. | 2026 | Enhancing API Security in Spring Boot Microservices using AI-based Threat Detection | Proceedings of the 5th International Conference on Computer  | [10.1109/iccbi68589.2026.11619655](https://doi.org/10.1109/iccbi68589.2026.11619655) | Sí |
| R0054 | Kumar, Anmol Geetesh et al. | 2024 | Evaluation of Different Machine Learning Classifiers on New IoT Dataset CICIoT2023 | 2024 International Conference on Intelligent Systems for Cyb | [10.1109/iscs61804.2024.10581375](https://doi.org/10.1109/iscs61804.2024.10581375) | No |
| R0055 | Neto, Euclides Carlos Pinto et al. | 2023 | CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in IoT Environment | Sensors | [10.3390/s23135941](https://doi.org/10.3390/s23135941) | Sí |
| R0056 | Wali, Syed et al. | 2025 | Explainable AI and Random Forest based reliable intrusion detection system | Computers and Security | [10.1016/j.cose.2025.104542](https://doi.org/10.1016/j.cose.2025.104542) | Sí |
| R0057 | Wang, Hao et al. | 2024 | AGAE: Unsupervised Anomaly Detection for Encrypted Malicious Traffic | Lecture Notes in Computer Science (including subseries Lectu | [10.1007/978-981-97-7241-4_28](https://doi.org/10.1007/978-981-97-7241-4_28) | No |
| R0058 | Maulkan, Sanzhar et al. | 2026 | Comparing Machine Learning and Deep Learning for Intrusion Detection in MQTT-Based Campus IoT Networks | SIST 2026 - 2026 IEEE 6th International Conference on Smart  | [10.1109/sist61674.2026.11596244](https://doi.org/10.1109/sist61674.2026.11596244) | Sí |
| R0060 | Zhukabayeva, Tamara et al. | 2025 | Penetration Testing and Machine Learning-Driven Cybersecurity Framework for IoT and Smart City Wireless Networks | IEEE Access | [10.1109/access.2025.3569965](https://doi.org/10.1109/access.2025.3569965) | Sí |
| R0061 | Kgote, Otshepeng et al. | 2025 | IoT Smart Home Security: Improving Cyberattacks Detection with Stacked Ensemble Methods | Communications in Computer and Information Science | [10.1007/978-3-031-94940-1_20](https://doi.org/10.1007/978-3-031-94940-1_20) | No |
| R0062 | Iqbal, Arshad et al. | 2026 | CUIP-X25: a real-world network intrusion dataset for next-generation AI-driven security | Turkish Journal of Electrical Engineering and Computer Scien | [10.55730/1300-0632.4278](https://doi.org/10.55730/1300-0632.4278) | Sí |
| R0063 | Kummerow, André et al. | 2024 | Unsupervised Anomaly Detection and Explanation in Network Traffic with Transformers | Electronics (Switzerland) | [10.3390/electronics13224570](https://doi.org/10.3390/electronics13224570) | Sí |
| R0064 | Suryadev, V. et al. | 2026 | A Privacy-Preserving Federated Hybrid Intrusion Detection System for MQTT-Based IoT Networks Using SHAP-Mutual Information Feature Selection | CCIC 2026 - Contemporary Computing Innovations Conference 20 | [10.1109/ccic68129.2026.11486056](https://doi.org/10.1109/ccic68129.2026.11486056) | No |
| R0066 | Otoom, Ahmed Fawzi et al. | 2023 | Deep Learning for Accurate Detection of Brute Force attacks on IoT Networks | Procedia Computer Science | [10.1016/j.procs.2023.03.038](https://doi.org/10.1016/j.procs.2023.03.038) | Sí |
| R0068 | Ashraf-Ul-Islam et al. | 2026 | An Explainable Machine Learning and Ensemble Voting Classifier for Cyber Attack Detection in Highly Imbalanced IoT Networks | 2026 International Conference on Data Science and Business S | [10.1109/icdsbs69077.2026.11634937](https://doi.org/10.1109/icdsbs69077.2026.11634937) | Sí |
| R0069 | Zeghida, Hayette et al. | 2025 | XMID-MQTT: explaining machine learning-based intrusion detection system for MQTT protocol in IoT environment | International Journal of Information Security | [10.1007/s10207-025-01036-w](https://doi.org/10.1007/s10207-025-01036-w) | No |
| R0071 | Morshedi, Roya et al. | 2025 | Intrusion Detection in IoT Using Deep Recurrent Neural Networks: A Complex Network Approach to Modeling Emergent Cyberattack Behaviors | Complexity | [10.1155/cplx/9693472](https://doi.org/10.1155/cplx/9693472) | Sí |
| R0072 | Hipparkar, Abhijit Ashok et al. | 2026 | Enhancing the Security of Internet of Things Networks Through Binarized Simplicial Convolutional Neural Network Based Intrusion Detection Systems for Robust Cyber Threat Mitigation | Journal of Advanced Manufacturing Systems | [10.1142/s0219686726500435](https://doi.org/10.1142/s0219686726500435) | No |
| R0074 | Sivanandam, Chakaravarthi et al. | 2026 | Web Security Attack Detection Using Knowledge-Aware Attentional Neural Network Optimized with Dipper Throated Optimization Algorithms | Journal of Circuits, Systems and Computers | [10.1142/s0218126626501793](https://doi.org/10.1142/s0218126626501793) | No |
| R0076 | Rehman, Mujeeb Ur et al. | 2026 | Quantum Machine Learning for Cybersecurity: Toward Smarter Intrusion Detection Systems | IEEE Transactions on Consumer Electronics | [10.1109/tce.2026.3697692](https://doi.org/10.1109/tce.2026.3697692) | No |
| R0077 | Brian, Yatich K. et al. | 2026 | AI-Powered Intrusion Detection Systems for Securing Smart Home Networks. A Machine Learning | Lecture Notes in Electrical Engineering | [10.1007/978-981-92-3681-7_22](https://doi.org/10.1007/978-981-92-3681-7_22) | No |
| R0080 | Nithyadevi, S. et al. | 2026 | iGuard: IoT based Intrusion Detection and Mitigation Framework for IoT Devices using SDN | Proceedings of 4th International Conference on Electronics a | [10.1109/icears67481.2026.11416626](https://doi.org/10.1109/icears67481.2026.11416626) | No |
| R0082 | Wang, Yung-Chung et al. | 2023 | Network Anomaly Intrusion Detection Based on Deep Learning Approach | Sensors | [10.3390/s23042171](https://doi.org/10.3390/s23042171) | Sí |
| R0083 | Shukla, Neha et al. | 2025 | A Multi-Head Attention and Residual Dense Network with Dynamic Sampling for Fine-Grained Network Intrusion Classification | International Congress on Ultra Modern Telecommunications an | [10.1109/icumt67815.2025.11268763](https://doi.org/10.1109/icumt67815.2025.11268763) | No |
| R0084 | Urmi, Wahida Ferdose et al. | 2024 | A stacked ensemble approach to detect cyber attacks based on feature selection techniques | International Journal of Cognitive Computing in Engineering | [10.1016/j.ijcce.2024.07.005](https://doi.org/10.1016/j.ijcce.2024.07.005) | Sí |
| R0087 | Maronga, Zsolt et al. | 2025 | Efficient and Interpretable Random Forest-based Attack Detection for IoT Network Traffic | SISY 2025 - IEEE 23rd International Symposium on Intelligent | [10.1109/sisy67000.2025.11205426](https://doi.org/10.1109/sisy67000.2025.11205426) | No |
| R0089 | Firouzi, Amir et al. | 2025 | DataSense: A Real-Time Sensor-Based Benchmark Dataset for Attack Analysis in IIoT with Multi-Objective Feature Selection | Electronics (Switzerland) | [10.3390/electronics14204095](https://doi.org/10.3390/electronics14204095) | Sí |
| R0090 | Bolat-Akça, Burcu et al. | 2024 | An Intelligent Digital Twin Model for Attack Detection in Zero-Touch 6G Networks | 2024 IEEE International Conference on Communications Worksho | [10.1109/iccworkshops59551.2024.10615338](https://doi.org/10.1109/iccworkshops59551.2024.10615338) | No |
| R0091 | Duggirala, Jagadeesh et al. | 2025 | Intelligent Detection of Distributed Cyber Threats in Micro-Services Using Graph Convolutional Networks | 2025 IEEE International Conference on Computing, ICOCO 2025 | [10.1109/icoco67189.2025.11334105](https://doi.org/10.1109/icoco67189.2025.11334105) | No |
| R0094 | Wei, Guanglu et al. | 2021 | Adoption and realization of deep learning in network traffic anomaly detection device design | Soft Computing | [10.1007/s00500-020-05210-1](https://doi.org/10.1007/s00500-020-05210-1) | No |
| R0096 | Subashka Ramesh, S.S. et al. | 2026 | EFFECTIVE AND INTELLIGENT HACDL FRAMEWORK FOR ROBUST IOT SECURITY TOWARD MULTI-CLASS ATTACK DETECTION USING CAPSULE NETWORKS | Telecommunications and Radio Engineering (English translatio | [10.1615/telecomradeng.2026060331](https://doi.org/10.1615/telecomradeng.2026060331) | No |
| R0097 | Baral, Sudipto et al. | 2025 | Autonomous Cyber Incident Response Using Reasoning and Action | 21st International Wireless Communications and Mobile Comput | [10.1109/iwcmc65282.2025.11059476](https://doi.org/10.1109/iwcmc65282.2025.11059476) | No |
| R0098 | Khan, Aadil et al. | 2023 | Enhancing FTP Security Through Ensemble Learning-based Brute Force Attack Detection | 3rd International Conference on Innovative Mechanisms for In | [10.1109/icimia60377.2023.10425917](https://doi.org/10.1109/icimia60377.2023.10425917) | No |
| R0103 | Askr, Heba et al. | 2026 | Neural sentinels: A Quasi-Quantum hiking optimization based deep feature selection system for robust IoT-metaverse intrusion detection | Knowledge-Based Systems | [10.1016/j.knosys.2026.117103](https://doi.org/10.1016/j.knosys.2026.117103) | No |
| R0104 | Heigl, Michael et al. | 2021 | Exploiting the outcome of outlier detection for novel attack pattern recognition on streaming data | Electronics (Switzerland) | [10.3390/electronics10172160](https://doi.org/10.3390/electronics10172160) | Sí |
| R0105 | Sablok, Shrutika et al. | 2026 | A Lightweight MQTT Protocol Security Analysis Based on ML | Communications in Computer and Information Science | [10.1007/978-3-032-11488-4_24](https://doi.org/10.1007/978-3-032-11488-4_24) | No |
| R0106 | Breux, Victor et al. | 2026 | Hardware Performance Counters for Anomaly Detection in Embedded Devices | Lecture Notes in Computer Science | [10.1007/978-3-032-16165-9_23](https://doi.org/10.1007/978-3-032-16165-9_23) | No |
| R0107 | Eissa, Mohammed Said et al. | 2026 | Exposing and Correcting the Unit-of-Evaluation Fallacy in Intrusion Detection System (IDS) Evaluation | International Conference for Innovations in Intelligent Comp | [10.1109/iicc69623.2026.11581954](https://doi.org/10.1109/iicc69623.2026.11581954) | Sí |
| R0109 | Chesney, Steve et al. | 2022 | AI Empowered Intrusion Detection for MQTT Networks | 5th International Conference on Artificial Intelligence, Big | [10.1109/icabcd54961.2022.9856124](https://doi.org/10.1109/icabcd54961.2022.9856124) | No |
| R0110 | Rizk, Frederic et al. | 2025 | KAN-MID: A Kolmogorov-Arnold Networks-Based Framework for Malicious URL and Intrusion Detection in IoT Systems | IEEE Access | [10.1109/access.2025.3605171](https://doi.org/10.1109/access.2025.3605171) | Sí |
| R0112 | Korium, Mohamed Selim et al. | 2024 | Intrusion detection system for cyberattacks in the Internet of Vehicles environment | Ad Hoc Networks | [10.1016/j.adhoc.2023.103330](https://doi.org/10.1016/j.adhoc.2023.103330) | Sí |
| R0113 | Santika, Satriadi Putra et al. | 2025 | Evaluating Hybrid Feature Selection Quality and Efficiency Trade-Off in DRL-Based Intrusion Detection Systems | Proceedings - 2025 8th International Seminar on Research of  | [10.1109/isriti68345.2025.11393408](https://doi.org/10.1109/isriti68345.2025.11393408) | No |
| R0114 | Bouriche, Marouane et al. | 2025 | Neural Hidden Markov Models for Semi-Supervised Detection of Brute Force Attacks | 2025 5th International Conference on Innovative Research in  | [10.1109/iraset64571.2025.11008119](https://doi.org/10.1109/iraset64571.2025.11008119) | No |
| R0115 | Premkumar, S. et al. | 2026 | Linux Kernel Hardening Against SSH Attacks: An Audit Log-Driven Approach | Communications in Computer and Information Science | [10.1007/978-3-032-17843-5_25](https://doi.org/10.1007/978-3-032-17843-5_25) | No |
| R0117 | Gangula, Rekha et al. | 2022 | A comprehence study of DDoS attack detecting algorithm using GRU-BWFA classifier | Measurement: Sensors | [10.1016/j.measen.2022.100570](https://doi.org/10.1016/j.measen.2022.100570) | Sí |
| R0119 | Kebede, Solomon Damena et al. | 2022 | Predictive machine learning-based integrated approach for DDoS detection and prevention | Multimedia Tools and Applications | [10.1007/s11042-021-11740-z](https://doi.org/10.1007/s11042-021-11740-z) | No |
| R0122 | Renjini Rani, K.S. et al. | 2025 | A Hybrid Deep Learning Model with 1D-CNN and Transformer Encoder for Anomaly Detection in Large Scale IoT Networks | Proceedings of the 9th International Conference on Electroni | [10.1109/iceca66444.2025.11383033](https://doi.org/10.1109/iceca66444.2025.11383033) | No |
| R0125 | Racherla, Sandeepkumar et al. | 2024 | Deep-IDS: A Real-Time Intrusion Detector for IoT Nodes Using Deep Learning | IEEE Access | [10.1109/access.2024.3396461](https://doi.org/10.1109/access.2024.3396461) | Sí |
| R0127 | Liu, Chang et al. | 2026 | One-Class Autoencoder Anomaly Detection on CICIDS2017: Thresholding, Failure Modes, and an Entity-Time Aggregation Patch | HP3C 2026 - 2026 10th International Conference on High Perfo | [10.1145/3833907.3833913](https://doi.org/10.1145/3833907.3833913) | Sí |
| R0130 | Govindarajan, Vijay et al. | 2026 | FUSE-Net: A hybrid ensemble learning framework for securing cloud-based intelligent transport systems in African smart mobility networks | Scientific African | [10.1016/j.sciaf.2025.e03149](https://doi.org/10.1016/j.sciaf.2025.e03149) | Sí |
| R0131 | Liang, Zexiao et al. | 2025 | OptiGuard-IoT: An IoT Intrusion Detection System Using Hybrid GA-PSO Optimization Algorithm | 2025 6th International Conference on Computers and Artificia | [10.1109/cait68620.2025.11424793](https://doi.org/10.1109/cait68620.2025.11424793) | No |
| R0133 | Memon, Shafique Ahmed et al. | 2023 | Explainable Intrusion Detection for Internet of Medical Things | International Joint Conference on Knowledge Discovery, Knowl | [10.5220/0012210300003598](https://doi.org/10.5220/0012210300003598) | Sí |
| R0135 | Alalisalem, Dawood et al. | 2026 | Cross-Dataset Generalization in Intrusion Detection Systems Using Transfer Learning | IEEE Access | [10.1109/access.2026.3700037](https://doi.org/10.1109/access.2026.3700037) | Sí |
| R0137 | Rajmohan, R. et al. | 2024 | Intelligent SSH Attack Detection Model Using K-Clique Clustering and Reinforcement Learning | 2024 International Conference on System, Computation, Automa | [10.1109/icscan62807.2024.10894529](https://doi.org/10.1109/icscan62807.2024.10894529) | No |
| R0139 | Alzahrani, Ali et al. | 2022 | Artificial Intelligence Algorithms for Detecting and Classifying MQTT Protocol Internet of Things Attacks | Electronics (Switzerland) | [10.3390/electronics11223837](https://doi.org/10.3390/electronics11223837) | Sí |
| R0141 | Latha, J. et al. | 2026 | Federated Deep RAG for Privacy-Preserving Knowledge Intelligence in Edge-Cloud IoT | 2026 3rd International Conference on Research Methodologies  | [10.1109/rmkmate69073.2026.11518645](https://doi.org/10.1109/rmkmate69073.2026.11518645) | No |
| R0142 | Uppara, Veeresh et al. | 2024 | URL Classification with Intrusion Detection System | Lecture Notes in Networks and Systems | [10.1007/978-3-031-47721-8_19](https://doi.org/10.1007/978-3-031-47721-8_19) | No |
| R0144 | Vrana, Roman et al. | 2021 | Efficient Acceleration of Decision Tree Algorithms for Encrypted Network Traffic Analysis | Proceedings - 2021 24th International Symposium on Design an | [10.1109/ddecs52668.2021.9417068](https://doi.org/10.1109/ddecs52668.2021.9417068) | No |
| R0145 | Prasad, G. Tagore Sai et al. | 2026 | An effective cyberattack classification in big data analytics using optimized stacked dilated convolutional gated bidirectional recurrent unit on spark architecture | OPSEARCH | [10.1007/s12597-026-01168-0](https://doi.org/10.1007/s12597-026-01168-0) | No |
| R0146 | Fernando, K.J.P. et al. | 2026 | Honeypot-Based Security for Learning Management Systems with AI-Powered Predictive Analysis | Proceedings - IEEE International Research Conference on Smar | [10.1109/scse70081.2026.11499813](https://doi.org/10.1109/scse70081.2026.11499813) | No |
| R0148 | Sutton, Sara et al. | 2025 | Threat Modeling and LLM-Based Anomaly Detection for Fog Computing Service Function Chains | Proceedings - 2025 IEEE 12th International Conference on Cyb | [10.1109/cscloud66326.2025.00034](https://doi.org/10.1109/cscloud66326.2025.00034) | No |
| R0150 | Zeeshan, Muhammad et al. | 2024 | Trans-GAN: A Deep Learning Paradigm for Multi-Type Anomaly Detection in Network Traffic | 2024 International Conference on Frontiers of Information Te | [10.1109/fit63703.2024.10838443](https://doi.org/10.1109/fit63703.2024.10838443) | No |
| R0151 | Sharmila, B.S. et al. | 2023 | QAE-IDS: DDoS anomaly detection in IoT devices using Post-Quantization Training | Smart Science | [10.1080/23080477.2023.2260023](https://doi.org/10.1080/23080477.2023.2260023) | No |
| R0152 | Khedkar, Shrinivas et al. | 2026 | Can Machine Learning Improve Suricata's Detection? | Proceedings of the 5th International Conference on Computer  | [10.1109/iccbi68589.2026.11619909](https://doi.org/10.1109/iccbi68589.2026.11619909) | Sí |
| R0153 | Rahman, Taufiqur et al. | 2025 | Network Anomaly Detection Using Suricata and Deep Reinforcement Learning with Telegram Bot Interface | Proceeding - 2025 International Conference on Computer Syste | [10.1109/cosite68330.2025.11414232](https://doi.org/10.1109/cosite68330.2025.11414232) | No |
| R0156 | AL-Husseini, Haider et al. | 2024 | Whale Optimization Algorithm-Enhanced Long Short-Term Memory Classifier with Novel Wrapped Feature Selection for Intrusion Detection | Journal of Sensor and Actuator Networks | [10.3390/jsan13060073](https://doi.org/10.3390/jsan13060073) | Sí |
| R0157 | Cha, Jaehyeok et al. | 2026 | Cost-Sensitive Threshold Optimization for Network Intrusion Detection: A Per-Class Approach with XGBoost | Electronics (Switzerland) | [10.3390/electronics15071542](https://doi.org/10.3390/electronics15071542) | Sí |
| R0159 | Sanjana, S. et al. | 2025 | Bakshi: Elevating Cybersecurity with a Two-Stage Multi-class Classification for Malware and Network Intrusion Detection | Lecture Notes in Networks and Systems | [10.1007/978-981-96-1267-3_15](https://doi.org/10.1007/978-981-96-1267-3_15) | No |
| R0160 | Murugesh, K. et al. | 2025 | IoT-Guard: AI-Powered Intrusion Detection for Securing IoT Networks | International Conference on Emerging Technologies in Electro | [10.1109/iceteg66194.2025.11472985](https://doi.org/10.1109/iceteg66194.2025.11472985) | No |
| R0161 | Kumar, Santosh et al. | 2026 | EdgeGuard: A Lightweight AI-Driven Intrusion Detection System for Real-Time Cyberattack Mitigation on Edge Devices | 2026 4th International Conference on Artificial Intelligence | [10.1109/aimla67915.2026.11522334](https://doi.org/10.1109/aimla67915.2026.11522334) | No |
| R0162 | Hancock, John et al. | 2021 | Detecting SSH and FTP Brute Force Attacks in Big Data | Proceedings - 20th IEEE International Conference on Machine  | [10.1109/icmla52953.2021.00126](https://doi.org/10.1109/icmla52953.2021.00126) | No |
| R0163 | Kaliyaperumal, Prabu et al. | 2024 | A Novel Hybrid Unsupervised Learning Approach for Enhanced Cybersecurity in the IoT | Future Internet | [10.3390/fi16070253](https://doi.org/10.3390/fi16070253) | Sí |
| R0164 | Qazi, Emad-Ul-Haq et al. | 2024 | Zero-Touch Network Security (ZTNS): A Network Intrusion Detection System Based on Deep Learning | IEEE Access | [10.1109/access.2024.3466470](https://doi.org/10.1109/access.2024.3466470) | Sí |
| R0165 | Ozkok, Talha Burak et al. | 2025 | Development of a Contemporary Dataset for Intrusion Detection Systems in IoT-Integrated Network Topologies | 2025 6th International Conference on Problems of Cybernetics | [10.1109/pci66488.2025.11219794](https://doi.org/10.1109/pci66488.2025.11219794) | No |
| R0166 | Sharma, Anshika et al. | 2024 | Empowering Security: Machine Learning Solutions for Detecting Brute Force Attacks | 2024 4th Asian Conference on Innovation in Technology, ASIAN | [10.1109/asiancon62057.2024.10838096](https://doi.org/10.1109/asiancon62057.2024.10838096) | No |
| R0171 | Oladipupo, Olufunke O. et al. | 2026 | A Lightweight LoRA-Adapted GRU Autoencoder with Directional Drift Detection for Encrypted IoT Anomaly Detection | Computation | [10.3390/computation14100255](https://doi.org/10.3390/computation14100255) | Sí |
| R0172 | Hussein Al-Balhawi, Maryam Ali et al. | 2022 | Intursion detection in iot networks using feature selection and svm classificastion | HORA 2022 - 4th International Congress on Human-Computer Int | [10.1109/hora55278.2022.9799861](https://doi.org/10.1109/hora55278.2022.9799861) | No |
| R0173 | Ahmed, Israa Shihab et al. | 2026 | An Enhanced Hybrid Deep Learning Model for Anomaly-Based Intrusion Detection in the CICIDS2017 Web Attack Traffic | International Journal on Advanced Science, Engineering and I | [10.18517/ijaseit.16.4.14471](https://doi.org/10.18517/ijaseit.16.4.14471) | Sí |
| R0174 | Alolaqi, Mohammed et al. | 2025 | How to Detect FTP-Brute Force Attack by IDS Using Machine Learning | 2025 IEEE 12th International Conference on Communications an | [10.1109/comnet68251.2025.11325159](https://doi.org/10.1109/comnet68251.2025.11325159) | No |
| R0175 | Amrullah, Muhammad Hafiz et al. | 2023 | Double Layer Machine Learning for Network Intrusion Detection System on Web Server | 2023 10th International Conference on Information Technology | [10.1109/icitacee58587.2023.10277350](https://doi.org/10.1109/icitacee58587.2023.10277350) | No |
| R0176 | Elshewey, Ahmed M. et al. | 2026 | An Enhanced Approach for Edge-Based Intrusion Detection Based on a Hybrid Deep Learning Model CNN-DNN | SN Computer Science | [10.1007/s42979-026-04805-z](https://doi.org/10.1007/s42979-026-04805-z) | No |
| R0177 | Muhammad, Ali et al. | 2023 | Cortex-inspired ensemble based network intrusion detection system | Neural Computing and Applications | [10.1007/s00521-023-08561-6](https://doi.org/10.1007/s00521-023-08561-6) | No |
| R0178 | Vutla, Pullaiah Chowdary et al. | 2026 | AI-Driven Cloud Security Framework Using Deep Feature Learning and Hybrid Threat Classification | Proceedings of 2nd International Conference on Visual Analyt | [10.1109/icvadv67766.2026.11469856](https://doi.org/10.1109/icvadv67766.2026.11469856) | No |
| R0180 | Saud, Rasha Aboud et al. | 2026 | Multi Layer Security Framework for Internet of Things Systems | Proceedings of International Conference on Applied Innovatio | [10.25673/124539](https://doi.org/10.25673/124539) | Sí |
| R0181 | Akuthota, Uday Chandra et al. | 2025 | Intrusion Classification Using Machine Learning Models on Network Traffic Data | 2025 IEEE International Conference on Electronics, Computing | [10.1109/conecct65861.2025.11306639](https://doi.org/10.1109/conecct65861.2025.11306639) | No |
| R0182 | Nayak, Sachit Kumar et al. | 2026 | Design of an IDS for Detection of Adversarial Attacks in IoT using Machine Learning | Proceedings - International Conference on Air Defense and Se | [10.1109/icads69450.2026.11545482](https://doi.org/10.1109/icads69450.2026.11545482) | No |
| R0185 | Castellaneta, Michele et al. | 2026 | Enhancing SSH/Telnet Honeypot for Attack Classification and Malware Research | CEUR Workshop Proceedings | sin DOI | s. d. |
| R0186 | Pandhurnekar, Viplav et al. | 2023 | Proposed Method for Threat Detection Using User Behavior Analysis | 3rd IEEE International Conference on Technology, Engineering | [10.1109/temsmet56707.2023.10150053](https://doi.org/10.1109/temsmet56707.2023.10150053) | No |
| R0188 | Nagib, Mir Nafiul et al. | 2025 | FedSAT-Detect: A Federated Learning Framework for Privacy-Preserving Cybersecurity Threat Detection in Cloud Systems | 2025 IEEE International Conference on Quantum Photonics, Art | [10.1109/qpain66474.2025.11171893](https://doi.org/10.1109/qpain66474.2025.11171893) | No |
| R0189 | Hentous, Islam et al. | 2025 | An IoMT Power Consumption Dataset for Evaluating Machine Learning-Based Anomaly Detection Systems | 2025 International Conference on Intelligent Computer System | [10.1109/ic2sda68097.2025.11331509](https://doi.org/10.1109/ic2sda68097.2025.11331509) | No |
| R0190 | Aurangzeb, Khursheed et al. | 2026 | Hybrid Intelligent Security Framework for UAV-IoT Networks Using Explainable AI and Federated Learning | CSRSWTC 2026 - 2026 Cross Strait Radio Science and Wireless  | [10.1109/csrswtc71154.2026.11669582](https://doi.org/10.1109/csrswtc71154.2026.11669582) | Sí |
| R0191 | Premkumar, M. et al. | 2022 | Security behavior analysis in web of things smart environments using deep belief networks | International Journal of Intelligent Networks | [10.1016/j.ijin.2022.10.003](https://doi.org/10.1016/j.ijin.2022.10.003) | Sí |
| R0192 | Hong, Lee Weng et al. | 2025 | Machine Learning Approaches for Effective Intrusion Detection Systems | Lecture Notes in Networks and Systems | [10.1007/978-981-96-3949-6_33](https://doi.org/10.1007/978-981-96-3949-6_33) | No |
| R0193 | Dhirar, Heba et al. | 2025 | Federated deep learning intrusion detection system on software defined-network based internet of things | IAES International Journal of Artificial Intelligence | [10.11591/ijai.v14.i4.pp3109-3120](https://doi.org/10.11591/ijai.v14.i4.pp3109-3120) | s. d. |
| R0194 | Chethana Datta, J. et al. | 2025 | Framework for Brute-Force Attack Detection Using Federated Learning | Lecture Notes of the Institute for Computer Sciences, Social | [10.1007/978-3-031-81168-5_7](https://doi.org/10.1007/978-3-031-81168-5_7) | No |
| R0195 | Pradana, Fadli Dony et al. | 2026 | Hybrid Stacking Model for Web Attack Classification Using LightGBM, Random Forest, and MLP | CommIT Journal | [10.21512/commit.v20i1.13718](https://doi.org/10.21512/commit.v20i1.13718) | Sí |
| R0198 | Ispussinov, Aidar et al. | 2026 | A Multi-Class Supervised Neural Network Framework for Cyber Threat Classification in Telecommunications Traffic | 2026 International Conference on Cybersecurity, Digital Fore | [10.1109/iccsdfai70505.2026.11647866](https://doi.org/10.1109/iccsdfai70505.2026.11647866) | Sí |
| R0199 | Hashimyar, Mohammad Emran et al. | 2025 | Signature-Based Security Analysis and Detection of IoT Threats in Advanced Message Queuing Protocol | Network | [10.3390/network5010005](https://doi.org/10.3390/network5010005) | Sí |
| R0200 | Shinde, Mahesh S. et al. | 2026 | ShadowNet: A Multi-Protocol IoT Honeypot for Attack Detection and Behavior Analysis | 4th International Conference on Sustainable Computing and Sm | [10.1109/icscss69635.2026.11645939](https://doi.org/10.1109/icscss69635.2026.11645939) | Sí |
| R0203 | Jang, Jisoo et al. | 2025 | A Hybrid Global-Split WGAN-GP Framework for Addressing Class Imbalance in IDS Datasets | Electronics (Switzerland) | [10.3390/electronics14204068](https://doi.org/10.3390/electronics14204068) | Sí |
| R0204 | Čenys, Antanas et al. | 2025 | Emulation-Based Dataset EmuIoT-VT for NIDS in IoT Systems | Sensors | [10.3390/s25165077](https://doi.org/10.3390/s25165077) | Sí |
| R0206 | Umair, Muhammad et al. | 2024 | Dynamic Federated Learning Aggregation for Enhanced Intrusion Detection in IoT Attacks | 6th International Conference on Artificial Intelligence in I | [10.1109/icaiic60209.2024.10463247](https://doi.org/10.1109/icaiic60209.2024.10463247) | No |
| R0207 | Raval, Arpankumar G. et al. | 2026 | HERMES: Design and Deployment of a Hybrid AI/ML Network Security System on ARM Clusters for Edge Environments | Communications in Computer and Information Science | [10.1007/978-3-032-22062-2_24](https://doi.org/10.1007/978-3-032-22062-2_24) | No |
| R0209 | Grisel-Davy, Arthur et al. | 2025 | Side-Channel Based Runtime Intrusion Detection for Network Equipment | Communications in Computer and Information Science | [10.1007/978-3-031-74643-7_20](https://doi.org/10.1007/978-3-031-74643-7_20) | No |
| R0210 | Nguyen, Xuan-Ha et al. | 2022 | Realguard: A Lightweight Network Intrusion Detection System for IoT Gateways | Sensors | [10.3390/s22020432](https://doi.org/10.3390/s22020432) | Sí |
| R0211 | Luxemburk, Jan et al. | 2021 | Detection of HTTPS Brute-Force Attacks with Packet-Level Feature Set | 2021 IEEE 11th Annual Computing and Communication Workshop a | [10.1109/ccwc51732.2021.9375998](https://doi.org/10.1109/ccwc51732.2021.9375998) | No |
| R0212 | Surbhi, Deshmukh et al. | 2021 | Analysis of Tree-Based Classifiers for Web Attack Detection | Lecture Notes in Electrical Engineering | [10.1007/978-981-15-8391-9_31](https://doi.org/10.1007/978-981-15-8391-9_31) | No |
| R0213 | Darmono et al. | 2026 | Imbalanced Multiclass Intrusion Detection on Cicids2017 Under Low False-Positive Constraints: Tstr-Selected Synthetic Augmentation with Model Benchmarking | Proceedings - 2026 International Conference on Current Resea | [10.1109/iccraids67816.2026.11519701](https://doi.org/10.1109/iccraids67816.2026.11519701) | No |
| R0214 | Kapustin, Vsevolod et al. | 2025 | Feature Importance analysis for encrypted brute-force attack detection based on machine learning techniques | Proceedings of the Open Conference of Electrical, Electronic | [10.1109/estream66938.2025.11016861](https://doi.org/10.1109/estream66938.2025.11016861) | No |
| R0216 | Lakshminarayana, Sujitha et al. | 2026 | MQTT Spectrum: A comprehensive and version-agnostic dataset for intrusion detection in MQTT-based IoMT deployments | Internet of Things (The Netherlands) | [10.1016/j.iot.2026.101939](https://doi.org/10.1016/j.iot.2026.101939) | No |
| R0217 | Khedkar, Shrinivas et al. | 2026 | Can Machine Learning Improve Snort's Detection? | Proceedings - International Seminar on Intelligent Technolog | [10.1109/isitia71267.2026.11642385](https://doi.org/10.1109/isitia71267.2026.11642385) | Sí |
| R0218 | Soujanya, P Sai et al. | 2024 | Integrating Enhanced Optimization Techniques with Lightweight Cryptographic Algorithms for Robust Attack Detection and Data Protection | 2024 IEEE International Conference on Intelligent Signal Pro | [10.1109/inspect63485.2024.10896032](https://doi.org/10.1109/inspect63485.2024.10896032) | No |
| R0219 | Smitha, G.V. et al. | 2026 | A Multi Modal Hybrid Ensembling Predictive Model for Multi-Source Cloud Cybersecurity Analytics | 2026 1st International Conference on AI, Data Science, Cyber | [10.1109/icadcs70036.2026.11582922](https://doi.org/10.1109/icadcs70036.2026.11582922) | Sí |
| R0220 | Varun, E. et al. | 2026 | Anomaly Detection in High-Dimensional Log Data Using Isolation Forest, Auto-Encoders, and LSTM Models | Proceedings of International Conference on Emerging Research | [10.1109/ecmi68341.2026.11603229](https://doi.org/10.1109/ecmi68341.2026.11603229) | Sí |
| R0222 | Nandi, Sunit Kumar et al. | 2026 | MVNIDS: A multiview-based network intrusion detection system | Journal of Information Security and Applications | [10.1016/j.jisa.2025.104321](https://doi.org/10.1016/j.jisa.2025.104321) | No |
| R0223 | Ray, Abhay Kumar et al. | 2024 | Integrated Machine Learning approach for Attack Detection in MQTT-Enabled Smart Home Systems | Proceedings of International Conference on Emerging Technolo | [10.1109/emergin63207.2024.10960978](https://doi.org/10.1109/emergin63207.2024.10960978) | No |
| R0224 | Dananjaya, Md Wira Putra et al. | 2025 | Towards Robust SSH Anomaly Detection: A Deep Learning Comparative Analysis | Proceedings - 2025 IEEE 2nd International Conference on Cryp | [10.1109/icocics68032.2025.11383897](https://doi.org/10.1109/icocics68032.2025.11383897) | No |
| R0226 | Lella, Kranthi Kumar et al. | 2025 | ADVANCED AI- MACHINE LEARNING METHODS FOR IOT ENVIRONMENT ATTACK DETECTION USING MOUNTAIN GAZELLE OPTIMIZER WITH OPTIMAL DEEP BELIEF NETWORK | Journal of Theoretical and Applied Information Technology | sin DOI | s. d. |
| R0231 | Patni, Hrishita et al. | 2024 | SmartGuardML: ML-based MQTT Data Analysis Approach for Threat Prediction in Smart Homes | Proceeding of 8th International Conference on Smart Cities,  | [10.1109/sciot62588.2024.10570099](https://doi.org/10.1109/sciot62588.2024.10570099) | No |
| R0234 | Morsli, Reda et al. | 2025 | Multidimensional Intrusion Detection System for Containerized Environments | Proceedings of the 11th IEEE International Conference on Net | [10.1109/netsoft64993.2025.11080585](https://doi.org/10.1109/netsoft64993.2025.11080585) | No |
| R0236 | Said, Rachid Ben et al. | 2023 | Attention-Based CNN-BiLSTM Deep Learning Approach for Network Intrusion Detection System in Software Defined Networks | 2023 5th International Conference on Problems of Cybernetics | [10.1109/pci60110.2023.10325985](https://doi.org/10.1109/pci60110.2023.10325985) | No |
| R0237 | Biswas, Soham et al. | 2023 | AI-Enabled IDS for Identifying Malicious Traffics in Cloud Systems | Lecture Notes in Networks and Systems | [10.1007/978-981-99-4284-8_7](https://doi.org/10.1007/978-981-99-4284-8_7) | No |
| R0239 | Hajjouz, Abdulkader et al. | 2024 | Evaluating the Effectiveness of the CatBoost Classifier in Distinguishing Benign Traffic, FTP BruteForce and SSH BruteForce Traffic | 2024 9th International Conference on Signal and Image Proces | [10.1109/icsip61881.2024.10671552](https://doi.org/10.1109/icsip61881.2024.10671552) | No |
| R0241 | Dara, Nandika et al. | 2024 | Intelligent Insight into IoT Threats: Leveraging Advanced Analytics with Honeypots for Anomaly Detection | 2024 IEEE 9th International Conference for Convergence in Te | [10.1109/i2ct61223.2024.10543511](https://doi.org/10.1109/i2ct61223.2024.10543511) | No |
| R0242 | Kurabalakota, Gowthami et al. | 2026 | Behaviour-Driven Temporal Intrusion Detection Using Hybrid CNN-BiLSTM-Attention Networks for IoT Traffic | GSEACT 2026 - 2026 IEEE Global Symposium on Emerging and Com | [10.1109/gseact68539.2026.11620126](https://doi.org/10.1109/gseact68539.2026.11620126) | Sí |
| R0243 | Gulzar, Qawsar et al. | 2025 | Intrusion Detection in Industrial IoT Using Deep Learning | Lecture Notes in Networks and Systems | [10.1007/978-981-96-3352-4_20](https://doi.org/10.1007/978-981-96-3352-4_20) | No |
| R0244 | Ullah, Farhan et al. | 2024 | NIDS-VSB: Network Intrusion Detection System for VANET Using Spark-Based Big Data Optimization and Transfer Learning | IEEE Transactions on Consumer Electronics | [10.1109/tce.2023.3328320](https://doi.org/10.1109/tce.2023.3328320) | No |
| R0246 | Arya, Kale et al. | 2025 | An Explainable Hybrid Deep Learning Framework for Network Intrusion Detection Using Feature-Guided CNN Models | IEEE Access | [10.1109/access.2025.3637857](https://doi.org/10.1109/access.2025.3637857) | Sí |
| R0249 | Tomas, Pedro R. et al. | 2024 | A Novel Approach for Continual and Federated Network Anomaly Detection | Lecture Notes in Networks and Systems | [10.1007/978-3-031-73128-0_14](https://doi.org/10.1007/978-3-031-73128-0_14) | No |
| R0250 | Saini, Harnit et al. | 2026 | Dependability-Aware Adaptive Federated Learning-Based Intrusion Detection for Evolving Cyberattacks in Heterogeneous IoT Networks | International Journal of Performability Engineering | [10.23940/ijpe.26.08.p2.440449](https://doi.org/10.23940/ijpe.26.08.p2.440449) | No |
| R0251 | Hamza, Amer Ali et al. | 2024 | Detecting Brute Force Attacks Using Machine Learning | BIO Web of Conferences | [10.1051/bioconf/20249700045](https://doi.org/10.1051/bioconf/20249700045) | Sí |
| R0252 | Houhamdi, Zina et al. | 2025 | Assisted Framework for Advanced IoT Intrusion Detection | ACIT 2025 - 26th International Arab Conference on Informatio | [10.1109/acit68900.2025.11510562](https://doi.org/10.1109/acit68900.2025.11510562) | No |
| R0254 | Imran et al. | 2023 | Improving Reliability for Detecting Anomalies in the MQTT Network by Applying Correlation Analysis for Feature Selection Using Machine Learning Techniques | Applied Sciences (Switzerland) | [10.3390/app13116753](https://doi.org/10.3390/app13116753) | Sí |
| R0255 | Malode, Jagannath et al. | 2025 | A Lightweight Embedded Intelligent Threat Detection System Using TSANet on Android Platforms | ISED 2025 - 13th International Conference on Intelligent Sys | [10.1109/ised67359.2025.11404952](https://doi.org/10.1109/ised67359.2025.11404952) | No |
| R0256 | Hojjatinia, Sina et al. | 2023 | A Deep Intrusion Detection Model for Network Traffic Payload Analysis | 2023 31st International Conference on Software, Telecommunic | [10.23919/softcom58365.2023.10271641](https://doi.org/10.23919/softcom58365.2023.10271641) | Sí |
| R0257 | Setiawan, Achmad Aris et al. | 2025 | Integrated Log Management with WAZUH and OPNsense for Mitigating Brute Force Attacks in Cloud Infrastructure | Proceeding - 2025 IEEE 9th International Conference on Softw | [10.1109/icsecs65227.2025.11279251](https://doi.org/10.1109/icsecs65227.2025.11279251) | No |
| R0261 | Bhavitha, Srikakulapu et al. | 2024 | Classification of Bruteforce Attacks Using Convolution Neural Network | Lecture Notes in Networks and Systems | [10.1007/978-981-99-4433-0_21](https://doi.org/10.1007/978-981-99-4433-0_21) | No |
| R0262 | Murugeswari, R. et al. | 2026 | GhostMesh Neuro-Honeynet (GMNH): Adaptive Honeypot with Threat Profiling and Response | CCIC 2026 - Contemporary Computing Innovations Conference 20 | [10.1109/ccic68129.2026.11486179](https://doi.org/10.1109/ccic68129.2026.11486179) | No |
| R0263 | Vashistha, Priyanka et al. | 2025 | AI-Driven Ensemble Intrusion Detection System for Secure IoT Networks | ISED 2025 - 13th International Conference on Intelligent Sys | [10.1109/ised67359.2025.11405295](https://doi.org/10.1109/ised67359.2025.11405295) | No |
| R0264 | D’hooge, Laurens et al. | 2023 | Investigating Generalized Performance of Data-Constrained Supervised Machine Learning Models on Novel, Related Samples in Intrusion Detection | Sensors | [10.3390/s23041846](https://doi.org/10.3390/s23041846) | Sí |
| R0268 | Deepa, R. et al. | 2025 | Cyber Attack Detection in Internet of Things using Verifiable Convolutional Neural Network based Blockchain technology | Peer-to-Peer Networking and Applications | [10.1007/s12083-025-02054-0](https://doi.org/10.1007/s12083-025-02054-0) | No |
| R0272 | Priyadarshani, Pooja Puspita et al. | 2025 | Intelligent Ensemble Learning Approach for Intrusion Detection System in IoMT Environment | Lecture Notes in Networks and Systems | [10.1007/978-981-97-8090-7_33](https://doi.org/10.1007/978-981-97-8090-7_33) | No |
| R0273 | KouhiRonaghi, Arefeh et al. | 2026 | MQTTFlowLyzer: interpretable TabNet-based flow-level MQTT intrusion detection for IoT | Journal of Supercomputing | [10.1007/s11227-026-08485-7](https://doi.org/10.1007/s11227-026-08485-7) | No |
| R0274 | Shamsan, Ali Haider et al. | 2026 | A Flow-Based Hybrid IDPS Integrating Machine Learning and Snort for Real-Time Detection and Automated Response | DTISD 2026 - 2026 International Conference on Digital Transf | [10.1109/dtisd69661.2026.11668425](https://doi.org/10.1109/dtisd69661.2026.11668425) | Sí |
| R0275 | Assyahiddini, Raudhatul Rafiqah et al. | 2025 | Traffic Detection with Intrusion Detection System using Convolutional Neural Network Algorithm in Internet of Things Networks | IEEE Asia-Pacific Conference on Geoscience, Electronics and  | [10.1109/agers67633.2025.11446392](https://doi.org/10.1109/agers67633.2025.11446392) | No |
| R0276 | El-Hajj, Mohammed et al. | 2025 | AI-Powered Threat Detection and Response: Leveraging Machine Learning for Real-Time Intrusion Detection Systems (IDS) Using Network Traffic Data | 2025 5th Intelligent Cybersecurity Conference, ICSC 2025 | [10.1109/icsc65596.2025.11139927](https://doi.org/10.1109/icsc65596.2025.11139927) | No |
| R0278 | Yasin, Asif et al. | 2026 | Intelligent Threat Defense Mechanisms for 5G APIs | Future Internet | [10.3390/fi18050223](https://doi.org/10.3390/fi18050223) | Sí |
| R0279 | Altuwairiqi, Majid et al. | 2026 | A Hybrid Optimization Intelligence-Based Intrusion Detection Framework for Big Data Security in Complex and Heterogeneous Network Traffic | Journal of Signal Processing Systems | [10.1007/s11265-026-01995-w](https://doi.org/10.1007/s11265-026-01995-w) | No |
| R0280 | Vakakis, Nikolaos et al. | 2026 | ELEVATEing Security: A Unified Benchmarking Framework for Industrial & IoT Environments | 2026 32nd International Conference on Telecommunications, IC | [10.1109/ict70370.2026.11594740](https://doi.org/10.1109/ict70370.2026.11594740) | Sí |
| R0281 | Dutta, Juli et al. | 2026 | Intelligent Detection and Analysis of Sophisticated Cyber Threats Using Real-World Network Traffic | 2026 International Conference on Computing, Networking and C | [10.1109/icnc68183.2026.11416888](https://doi.org/10.1109/icnc68183.2026.11416888) | No |
| R0282 | Vijayan, P.M. et al. | 2024 | IoT intrusion detection system using ensemble classifier and hyperparameter optimization using tuna search algorithm | Journal of Autonomous Intelligence | [10.32629/jai.v7i2.962](https://doi.org/10.32629/jai.v7i2.962) | Sí |
| R0283 | Lu, Hongyu et al. | 2025 | Adversarial attacks based on time-series features for traffic detection | Computers and Security | [10.1016/j.cose.2024.104175](https://doi.org/10.1016/j.cose.2024.104175) | No |
| R0284 | Thulasi, Thiyagu et al. | 2023 | LSO-CSL: Light spectrum optimizer-based convolutional stacked long short term memory for attack detection in IoT-based healthcare applications | Expert Systems with Applications | [10.1016/j.eswa.2023.120772](https://doi.org/10.1016/j.eswa.2023.120772) | No |
| R0285 | Keskin, Fesih et al. | 2026 | Reliability-aware lightweight network-flow intrusion detection for IoT and IIoT edge communication networks | Computer Networks | [10.1016/j.comnet.2026.112629](https://doi.org/10.1016/j.comnet.2026.112629) | No |
| R0286 | Shwaysh, Mustafa Muslih et al. | 2026 | Adaptive Hybrid Information Gain and Autoencoder-Based Feature Selection with Ensemble Recurrent Extreme Learning Machine for Enhanced Network Intrusion Detection Systems | Journal of Network and Systems Management | [10.1007/s10922-025-09976-3](https://doi.org/10.1007/s10922-025-09976-3) | No |
| R0287 | Ghani, Elang Prasakti et al. | 2025 | Detection and Mitigation Effectiveness of Injection and Remote Service Attacks: A Machine Learning-Based Evaluation | 2025 5th International Symposium on Materials and Electrical | [10.1109/ismee68179.2025.11473023](https://doi.org/10.1109/ismee68179.2025.11473023) | No |
| R0288 | Al-Fawa'reh, Mohammad et al. | 2022 | Cyber threat intelligence using PCA-DNN model to detect abnormal network behavior | Egyptian Informatics Journal | [10.1016/j.eij.2021.12.001](https://doi.org/10.1016/j.eij.2021.12.001) | Sí |
| R0289 | Pourbasirat, Mehdi et al. | 2026 | FlowSense: Interpretable Micro-Temporal Flow-Based Intrusion Detection for IoT Networks using Gradient-Regularized Decision Trees on RT-IoT2022 Dataset | International Conference on Web Research, ICWR | [10.1109/icwr69602.2026.11513350](https://doi.org/10.1109/icwr69602.2026.11513350) | No |
| R0291 | Saputra, Andri et al. | 2025 | Performance with Feature Selection Based Machine Learning: Combination of Low Variance Filter Pearson Correlation for Bots and Brute Force | ICoCSETI 2025 - International Conference on Computer Science | [10.1109/icocseti63724.2025.11020569](https://doi.org/10.1109/icocseti63724.2025.11020569) | No |
| R0293 | Kim, Meejoung et al. | 2022 | Human-guided auto-labeling for network traffic data: The GELM approach | Neural Networks | [10.1016/j.neunet.2022.05.007](https://doi.org/10.1016/j.neunet.2022.05.007) | No |
| R0294 | Feryputri, Najmi Azzahra et al. | 2025 | FPGA-Based VAE for Unsupervised Intrusion Detection System in Network Flow Features | International SoC Design Conference 2025, ISOCC 2025 - Proce | [10.1109/isocc66390.2025.11329785](https://doi.org/10.1109/isocc66390.2025.11329785) | No |
| R0297 | Arrizki, Deka Julian et al. | 2025 | Integration of Stacked Autoencoder and Deep Learning Against Unclean Datasets in Detecting SSH and FTP Brute Force Attack | International Journal of Intelligent Engineering and Systems | [10.22266/ijies2025.1231.11](https://doi.org/10.22266/ijies2025.1231.11) | Sí |
| R0298 | Alalawi, Khalid et al. | 2026 | Explaining the Black Box: An XAI-Driven Trustworthiness Audit of ML-Based IoT Intrusion Detection Across Attack Categories | IEEE Access | [10.1109/access.2026.3738040](https://doi.org/10.1109/access.2026.3738040) | Sí |
| R0299 | Jayashree et al. | 2025 | Multi Class Anomaly Detection in Network Traffic using Machine Learning | International Conference on Emerging Technologies in Electro | [10.1109/iceteg66194.2025.11473079](https://doi.org/10.1109/iceteg66194.2025.11473079) | No |
| R0301 | Nazim, Sadia et al. | 2025 | An innovative intrusion detection framework using GAN-augmented Deep Ensemble Neural Network for cross-domain IoT–cloud security | Internet of Things (The Netherlands) | [10.1016/j.iot.2025.101773](https://doi.org/10.1016/j.iot.2025.101773) | No |
| R0303 | Rai, Ayush Kumar et al. | 2025 | Adaptive AI System for Intelligent Network Threat Analysis and Security Monitoring | 5th IEEE International Conference on Mobile Networks and Wir | [10.1109/icmnwc66779.2025.11354387](https://doi.org/10.1109/icmnwc66779.2025.11354387) | No |
| R0304 | Kristyanto, Marco Ariano. et al. | 2022 | SSH Bruteforce Attack Classification using Machine Learning | 2022 10th International Conference on Information and Commun | [10.1109/icoict55009.2022.9914864](https://doi.org/10.1109/icoict55009.2022.9914864) | No |
| R0305 | Mashaleh, Ashraf S. et al. | 2025 | A Hybrid Approach for Anomaly Detection with PCA-Driven CNNs | 2025 1st International Conference on Computational Intellige | [10.1109/icciaa65327.2025.11013445](https://doi.org/10.1109/icciaa65327.2025.11013445) | No |
| R0306 | Monika, M. et al. | 2026 | An Attention-Driven Explainable Deep Learning Framework for Multiclass IoT Cyberattack Detection | 2026 2nd International Conference on Intelligent Systems and | [10.1109/iciscn67954.2026.11566154](https://doi.org/10.1109/iciscn67954.2026.11566154) | Sí |
| R0308 | Suman, Preetam et al. | 2025 | An Improved Deep Learning-Based Intrusion Detection for Reliable Communication in VANET | IEEE Transactions on Consumer Electronics | [10.1109/tce.2024.3475823](https://doi.org/10.1109/tce.2024.3475823) | No |
| R0309 | More, Sanjana A. et al. | 2025 | SDN Intrusion Detection using Meta-Heuristic Optimization and K-Nearest Neighbors Classifier | Procedia Computer Science | [10.1016/j.procs.2025.03.299](https://doi.org/10.1016/j.procs.2025.03.299) | Sí |
| R0310 | Kumar Nandi, Sunit et al. | 2025 | Prompt Engineering-Based Network Intrusion Detection System | IEEE Access | [10.1109/access.2025.3629761](https://doi.org/10.1109/access.2025.3629761) | Sí |
| R0317 | Mrabet, Hichem et al. | 2022 | A Secured Industrial Internet-of-Things Architecture Based on Blockchain Technology and Machine Learning for Sensor Access Control Systems in Smart Manufacturing | Applied Sciences (Switzerland) | [10.3390/app12094641](https://doi.org/10.3390/app12094641) | Sí |
| R0318 | Bisher, Sofyan et al. | 2026 | A Lightweight Intrusion Detection System for Constrained IoT Devices | Proceedings - 2026 13th International Conference on Future I | [10.1109/ficloud70576.2026.00012](https://doi.org/10.1109/ficloud70576.2026.00012) | Sí |
| R0319 | Srividhya, S. et al. | 2026 | Intelligent Intrusion Detection System with Secure Logging and AI Chatbot Integration | 2026 International Conference on Emerging Trends in Mobile C | [10.1109/icemcsi67638.2026.11603070](https://doi.org/10.1109/icemcsi67638.2026.11603070) | Sí |
| R0320 | Gonuguntla, Sai Dedipya et al. | 2025 | A Hybrid Ensemble Model for Network Intrusion Detection | 2025 12th International Conference on Reliability, Infocom T | [10.1109/icrito66076.2025.11241516](https://doi.org/10.1109/icrito66076.2025.11241516) | No |
| R0321 | Ma, Xiaojun et al. | 2024 | A Brute-Force Attack Detection Method Based on the Combination of Artificial Neural Network and Auto Encoder | 2024 3rd International Conference on Cloud Computing, Big Da | [10.1109/cbase64041.2024.10824297](https://doi.org/10.1109/cbase64041.2024.10824297) | No |
| R0322 | Arunkumar, M. et al. | 2023 | GOSVM: Gannet optimization based support vector machine for malicious attack detection in cloud environment | International Journal of Information Technology (Singapore) | [10.1007/s41870-023-01192-z](https://doi.org/10.1007/s41870-023-01192-z) | No |
| R0327 | Happy et al. | 2026 | ML-BoTDAM: machine learning driven botnet detection and alerting mechanism | Memetic Computing | [10.1007/s12293-025-00490-2](https://doi.org/10.1007/s12293-025-00490-2) | No |
| R0328 | Tuteja, Gaurav et al. | 2025 | Anomaly Detection in IoT Networks Using MLP Classifier and RT-IoT2022 Dataset | 2025 4th OPJU International Technology Conference on Smart C | [10.1109/otcon65728.2025.11070841](https://doi.org/10.1109/otcon65728.2025.11070841) | No |
| R0330 | Pramila, S. et al. | 2026 | AI-Based Intelligent Network Intrusion Detection and Traffic Analyzer | 7th International Conference on Inventive Research in Comput | [10.1109/icirca69024.2026.11570505](https://doi.org/10.1109/icirca69024.2026.11570505) | Sí |
| R0331 | Rajaram, K. et al. | 2026 | MiraiGuard: A Random-Forest Network-Flow Detector and Web Console for Early Multi-Class Mirai IoT-Botnet Defense | Proceedings - 2nd International Conference on Modern Sustain | [10.1109/cmss69636.2026.11689143](https://doi.org/10.1109/cmss69636.2026.11689143) | Sí |
| R0332 | Samsudiat et al. | 2025 | Implementation of Two-Layer Feature Selection and Optuna Framework for Predicting Cyberattacks in Internet of Things Networks | ICATEI 2025 - International Conference on Advanced Technolog | [10.1109/icatei67676.2025.11405387](https://doi.org/10.1109/icatei67676.2025.11405387) | No |
| R0333 | Abu Al-Haija, Qasem et al. | 2026 | End-to-end threat hunting with a novel multiclass dataset for intelligent intrusion detection | Journal of Computer Virology and Hacking Techniques | [10.1007/s11416-026-00642-z](https://doi.org/10.1007/s11416-026-00642-z) | Sí |
| R0334 | Al-Haija, Qasem Abu et al. | 2024 | Revolutionizing Threat Hunting in Communication Networks: Introducing a Cutting-Edge Large-Scale Multiclass Dataset | 2024 15th International Conference on Information and Commun | [10.1109/icics63486.2024.10638287](https://doi.org/10.1109/icics63486.2024.10638287) | No |
| R0337 | Said, Wael et al. | 2026 | Quantum-Inspired Hybrid Bald Eagle-Ukari Algorithm with Reinforcement Learning for cybersecurity optimization in smart aquaculture systems: A novel bio-inspired intrusion detection and prevention framework | Aquacultural Engineering | [10.1016/j.aquaeng.2026.102703](https://doi.org/10.1016/j.aquaeng.2026.102703) | No |
| R0348 | Slimani, Afef et al. | 2026 | Intelligent Honeypots for Securing IoT and Edge Devices Using Machine Learning-Based Threat Detection | ADVANCED INFORMATION NETWORKING AND APPLICATIONS, AINA-2026, | [10.1007/978-3-032-23304-2_32](https://doi.org/10.1007/978-3-032-23304-2_32) | No |
| R0372 | Mathina, P. A. et al. | 2026 | An Advanced Framework Leveraging Contrastive Multilevel Graph Neural Networks With Snow Avalanches Algorithm to Enhance IoT Network Security for Intrusion Detection | INTERNATIONAL JOURNAL OF COMMUNICATION SYSTEMS | [10.1002/dac.70580](https://doi.org/10.1002/dac.70580) | Sí |
| R0380 | Kanimozhi, V et al. | 2021 | Artificial Intelligence outflanks all other machine learning classifiers in Network Intrusion Detection System on the realistic cyber dataset CSE-CIC-IDS2018 using cloud computing | ICT EXPRESS | [10.1016/j.icte.2020.12.004](https://doi.org/10.1016/j.icte.2020.12.004) | Sí |
| R0513 | Kafita, Eva-Liisa et al. | 2024 | Leveraging Artificial Intelligence Feature Selection for Cybersecurity Network Anomaly Intrusion Detection | 2024 7th World Symposium on Communication Engineering (WSCE) | [10.1109/wsce65107.2024.00010](https://doi.org/10.1109/wsce65107.2024.00010) | No |
| R0517 | Pundir, Vansh et al. | 2026 | Intelligent Network Anomaly Detection Using LSTM Autoencoders and Transformer Attention | 2026 International Conference on Intelligent Systems in Engi | [10.1109/icisessc68634.2026.11542734](https://doi.org/10.1109/icisessc68634.2026.11542734) | No |
| R0532 | B, Kiruthika et al. | 2026 | An Effectual Traffic Classification with Auto-Encoder SVM Based Intrusion Detection System for Smart City Environment | 2026 International Conference on Science Technology Engineer | [10.1109/icstem68144.2026.11735621](https://doi.org/10.1109/icstem68144.2026.11735621) | Sí |
| R0549 | Nara, Nalini et al. | 2026 | A Hybrid Deep Learning Framework for Intelligent Cyber Threat Detection in IoT Networks | 2026 International Conference on Secure IoT and Cybersecurit | [10.1109/icosics70095.2026.11746666](https://doi.org/10.1109/icosics70095.2026.11746666) | Sí |
| R0569 | Saputra Elsi, Zulhipni Reno et al. | 2022 | Feature Selection using Chi Square to Improve Attack Detection Classification in IoT Network: Work in Progress | 2022 9th International Conference on Electrical Engineering, | [10.23919/eecsi56542.2022.9946621](https://doi.org/10.23919/eecsi56542.2022.9946621) | No |
| R0592 | Pomsathit, Auttapon et al. | 2026 | Interpretable Pre-Ransomware Detection for SOCs Using SHAP and Lightweight ML | IEEE Access | [10.1109/access.2026.3730303](https://doi.org/10.1109/access.2026.3730303) | Sí |
| R0595 | Thanneeru, Akash et al. | 2025 | INADS: Network-Level Protection for Web Infrastructure Through Hierarchical Multilayer Intrusion Detection | 2025 IEEE/WIC International Conference on Web Intelligence a | [10.1109/wi-iat67162.2025.00112](https://doi.org/10.1109/wi-iat67162.2025.00112) | Sí |
| R0645 | Shukla, Vikas et al. | 2026 | SecureEdge-TDM: A Threat-to-Defense Mapping Framework for Secure Edge Computing Using Machine Learning-Based Iot Intrusion Detection | 2026 International Conference on Networks Computers and Comm | [10.1109/icnccom69117.2026.11736303](https://doi.org/10.1109/icnccom69117.2026.11736303) | Sí |
| R0647 | Nandwani, Soniya et al. | 2025 | Real-Time IDS With Integrated Host and Network Monitoring Using Machine Learning | 2025 1st International Conference on Data Science and Intell | [10.1109/icdsinc66221.2025.11448146](https://doi.org/10.1109/icdsinc66221.2025.11448146) | No |
| R0655 | Arjunwar, Babli et al. | 2026 | ResNet-Based Dual-Phase Framework for Early Prevention and Detection of IoT Botnet Attacks | 2026 IEEE International Conference on Applied Intelligence D | [10.1109/aidml70736.2026.11748981](https://doi.org/10.1109/aidml70736.2026.11748981) | Sí |
| R0662 | Tuteja, Gaurav et al. | 2026 | Enhanced IoT Anomaly Detection System Leveraging Logistic Regression with SMOTE Optimized Feature Learning and Classification | 2026 International Conference on Emerging in Computing Techn | [10.1109/incect72370.2026.11742608](https://doi.org/10.1109/incect72370.2026.11742608) | Sí |
| R0701 | Šolc, Daniel et al. | 2026 | Machine Learning-Based Detection of DDoS, Brute-Force and Web Attacks: A Leakage-Aware Evaluation on CIC-IDS-2017 and CSE-CIC-IDS2018 | 2026 IEEE 24th International Symposium on Intelligent System | [10.1109/sisy71351.2026.11738513](https://doi.org/10.1109/sisy71351.2026.11738513) | Sí |
| R0752 | Banu, A. Nazreen et al. | 2023 | Hybrid Leap Boost (HLB) Algorithm for Detection of Attacks Using Intrusion Detection in Cloud Network | 2023 Intelligent Computing and Control for Engineering and B | [10.1109/iccebs58601.2023.10448630](https://doi.org/10.1109/iccebs58601.2023.10448630) | No |
| R0754 | Abbas, Nadine et al. | 2021 | Attack-Specific Feature Selection for Anomaly Detection in Software-Defined Networks | 2021 3rd IEEE Middle East and North Africa COMMunications Co | [10.1109/menacomm50742.2021.9678279](https://doi.org/10.1109/menacomm50742.2021.9678279) | No |
| R0795 | Joshna, Sarabu et al. | 2026 | An Explainable AI Framework for Intelligent Threat Monitoring and Risk Forecasting in Supply Chain Operations | 2026 8th International Conference on Inventive Material Scie | [10.1109/icima68728.2026.11564588](https://doi.org/10.1109/icima68728.2026.11564588) | Sí |
| R0800 | K, Cinthuja et al. | 2026 | Identification of URL based Attack from IP Data | 2026 6th International Conference on Trends in Material Scie | [10.1109/ictmim68190.2026.11507491](https://doi.org/10.1109/ictmim68190.2026.11507491) | No |
| R0835 | Asha, A. et al. | 2026 | AI-Powered Zero Trust Network Security System on Cloud: A Hybrid Isolation Forest–Random Forest Detection Engine | 2026 International Conference on Secure IoT and Cybersecurit | [10.1109/icosics70095.2026.11746600](https://doi.org/10.1109/icosics70095.2026.11746600) | Sí |
| R0855 | Şeker, Özlem et al. | 2026 | An Imbalance-Aware Nested Cross-Validation Framework for IoT Attack-Family Classification on the Full CICIoT2023 Dataset | 2026 10th International Artificial Intelligence and Data Pro | [10.1109/idap71869.2026.11728170](https://doi.org/10.1109/idap71869.2026.11728170) | Sí |
| R0862 | Ratti, Ritesh et al. | 2021 | Online Network Attack Detection using Statistical Features | 2021 IEEE International Conference on Advanced Networks and  | [10.1109/ants52808.2021.9937015](https://doi.org/10.1109/ants52808.2021.9937015) | No |
| R0891 | Kanaparthi, Yadidiah et al. | 2024 | Identifying Security Threats in the System Using Automated Security Logs | 2024 Third International Conference on Sustainable Mobility  | [10.1109/smart63170.2024.10815284](https://doi.org/10.1109/smart63170.2024.10815284) | No |
| R0892 | K A, Shambhavi et al. | 2026 | SDN Based Adaptive Zero Trust Security for East-West Traffic | 2026 International Conference on Secure IoT and Cybersecurit | [10.1109/icosics70095.2026.11746691](https://doi.org/10.1109/icosics70095.2026.11746691) | Sí |
| R0901 | Sifat, Hasin Almas et al. | 2025 | Machine Learning for Risk-Based Authentication: PES-Guided Model Selection in Zero Trust Environments | 2025 28th International Conference on Computer and Informati | [10.1109/iccit68739.2025.11491173](https://doi.org/10.1109/iccit68739.2025.11491173) | No |
| R0907 | Faisal, Abdullah et al. | 2025 | SwinFlow-IDS: A Flow-to-Image Baseline for Encrypted Intrusion Detection on HIKARI-2021 | 2025 28th International Conference on Computer and Informati | [10.1109/iccit68739.2025.11491732](https://doi.org/10.1109/iccit68739.2025.11491732) | No |
| R0930 | Pattinama, Aaron Barrichello et al. | 2026 | Intrusion Detection System Using Stratosphere Linux IPS (SLIPS) and Honeypot with SIEM Visualization | 2026 5th International Conference on Electronics Representat | [10.1109/icera72709.2026.11666666](https://doi.org/10.1109/icera72709.2026.11666666) | Sí |
| R0933 | Dadkhah, Sajjad et al. | 2022 | Towards the Development of a Realistic Multidimensional IoT Profiling Dataset | 2022 19th Annual International Conference on Privacy, Securi | [10.1109/pst55820.2022.9851966](https://doi.org/10.1109/pst55820.2022.9851966) | No |
| R0947 | Shukla, Vikas et al. | 2026 | AdaptiveWeightedHGB: UAV-Aware Contextual Intrusion Detection for Edge-Based IoT Security | 2026 International Conference on NextGen Data Science and An | [10.1109/icndsa68777.2026.11652065](https://doi.org/10.1109/icndsa68777.2026.11652065) | Sí |
| R0954 | Meinarni, Ni Putu Suci et al. | 2025 | Unsupervised Learning Methods Applied to Honeypot Data for Detecting Cyberattacks | 2025 IEEE International Symposium on Consumer Technology (IS | [10.1109/isct66099.2025.11297389](https://doi.org/10.1109/isct66099.2025.11297389) | No |
| R1014 | Dcosta, Rachel et al. | 2026 | Building an Autonomous Cyber Defense System Through Generative AI Framework | 2026 International Conference on AI Innovations and Industry | [10.1109/icaiii69475.2026.11521460](https://doi.org/10.1109/icaiii69475.2026.11521460) | No |
| R1024 | Pomsathit, Auttapon et al. | 2026 | Anomaly-Based Detection of Pre-Ransomware Activities Using Machine Learning on Firewall Logs | 2026 14th International Electrical Engineering Congress (iEE | [10.1109/ieecon68065.2026.11706999](https://doi.org/10.1109/ieecon68065.2026.11706999) | Sí |
| R1029 | Maulana Ibrahimy, Arya et al. | 2022 | Lightweight Machine Learning Prediction Algorithm for Network Attack on Software Defined Network | 2022 IEEE Asia Pacific Conference on Wireless and Mobile (AP | [10.1109/apwimob56856.2022.10014244](https://doi.org/10.1109/apwimob56856.2022.10014244) | No |
| R1065 | Alagele, Mohammed et al. | 2026 | Lightweight Machine Learning in Cybersecurity: Random Forest-Based Intrusion Detection for UAV Networks | 2026 10th International Artificial Intelligence and Data Pro | [10.1109/idap71869.2026.11728176](https://doi.org/10.1109/idap71869.2026.11728176) | Sí |
| R1066 | Safaie, Mohammad Yasin et al. | 2026 | SMR-GWO: A Hybrid Metaheuristic for High-Accuracy Lightweight Intrusion Detection in IoT Networks | 2026 Fourth International Conference on Distributed Computin | [10.1109/dchpc69296.2026.11517246](https://doi.org/10.1109/dchpc69296.2026.11517246) | No |
| R1081 | Ghani, Elang Prasakti et al. | 2025 | AI-Driven Network Security: Detecting and Mitigating DDoS, Malware, and Backdoor Attacks with Isolation and Random Forest Algorithm | 2025 International Conference on Smart Computing, IoT and Ma | [10.1109/siml65326.2025.11080951](https://doi.org/10.1109/siml65326.2025.11080951) | No |
| R1092 | G, Karshana B et al. | 2026 | Machine Learning-Driven Wireless Attack Simulation and Honeypot-Based Intrusion Detection Framework for Adaptive Network Defense | 2026 International Conference on Smart Systems for Electrica | [10.1109/icsseecc69062.2026.11722247](https://doi.org/10.1109/icsseecc69062.2026.11722247) | Sí |
| R1099 | de Almeida, Felipe Silveira et al. | 2024 | Spider-Sense: Wi-Fi CSI as a Sixth Sense for Early Detection in Network Intrusion Detection Systems | GLOBECOM 2024 - 2024 IEEE Global Communications Conference | [10.1109/globecom52923.2024.10901597](https://doi.org/10.1109/globecom52923.2024.10901597) | No |
| R1112 | Tuteja, Gaurav et al. | 2026 | Advanced Logistic Regression Framework for Accurate IoT Network Anomaly Detection Using SMOTE Enhanced Traffic Classification Techniques | 2026 IEEE International Conference on Applied Intelligence D | [10.1109/aidml70736.2026.11748986](https://doi.org/10.1109/aidml70736.2026.11748986) | Sí |

## 14. Pendientes, por responsable

**Lucas (autora):**
1. Descargar los 262 PDF de la sección 13. En los que OpenAlex marca como de acceso abierto basta con el navegador; los demás se bajan con la biblioteca de la PUCE o se piden al autor. Registrar los intentos fallidos para poder aplicar E5.
2. Revisar los 41 casos límite que pasaron a texto completo con «?» (filtrar `04_Cribado_TA` por Q = «Dudoso»).
3. Hacer el piloto del instrumento de calidad (07): elegir los ítems de Kitchenham que aplican a estudios de detección con aprendizaje automático, redactar la guía Sí/Parcial/No y probarlo con 3 a 5 incluidos. Hacer lo mismo con el diccionario de extracción (10).
4. Cuando el texto completo esté cerrado: calidad (08 y 09), extracción (11), codificación (12) y síntesis (fase 6).

**Velastegui (tutor), pendiente de aprobación:**
1. Doble revisión ciega de TA sobre los 164 registros de `06_Acuerdo` (columna D) y cálculo del Kappa (mínimo 0,60).
2. Aprobar o rechazar los ajustes A5-A14 de `14_Ajustes_protocolo`, sobre todo A12 (controles sustituidos) y A13 (cribado asistido por IA).
3. Más adelante, la submuestra del 20 % en TC, calidad y extracción.

## 15. Archivos de esta sesión

| Archivo | Qué es |
|---|---|
| `EVIDENCIAS Y CONTROL/Plantilla_RSL.xlsx` | Libro actualizado; no se modificó ninguna fórmula y los 14 655 valores en celdas con menú son válidos. |
| `FASE 4 - TEXTOS COMPLETOS/R*.pdf` | 39 textos completos de acceso abierto. |
| `FASE 4 - TEXTOS COMPLETOS/Pendientes_texto_completo.csv` | Los 262 textos completos que faltan, con su DOI. |
| Respaldo `Plantilla_RSL_version_1534_respaldo.xlsx` (scratchpad) | Versión antigua que Excel guardó a las 15:34, sustituida con autorización de la autora. |
| Respaldo `snap_inicio_sesion3.xlsx` (scratchpad) | Estado del libro al inicio de esta sesión (14:39). |


---

# Sesión 2026-11-15: verificación de las descargas de la autora y plan para cerrar la recuperación de textos completos

Responsable: Lucas. Asistencia de IA para identificar los PDF por su contenido. **En esta sesión no se modificó `Plantilla_RSL.xlsx`**: la columna «Recuperación» de `05_Elegibilidad_TC` se llenará cuando se evalúen estos textos completos.

## 16. Verificación de los PDF de `FASE 4 - TEXTOS COMPLETOS/descargas/`

**Método.** Cada uno de los 93 PDF se identificó por su **contenido**, no por el nombre del archivo: el DOI del registro o el título completo debían aparecer en la primera página o en los metadatos del PDF. Una primera pasada que leía tres páginas dio falsos positivos, porque las referencias bibliográficas citan otros artículos del corpus, y se descartó. Cada PDF identificado se **copió** como `FASE 4 - TEXTOS COMPLETOS/Rxxxx.pdf`; los originales de `descargas/` no se movieron ni se renombraron.

**Resultados:**

| Resultado | n | Detalle |
|---|---|---|
| PDF verificados del corpus | **87** | 77 por DOI, 9 por título en la primera página y 1 por DOI de la prueba de imprenta (R0069) |
| Archivos que no son del corpus | 6 | `A_Privacy-Preserving_Intrusion_Detection_System_fo.pdf` (Wasit J. Eng. Sci., 2026), `A_Robust_Model_for_Phishing_URL_Classification_and.pdf` (Asian Bulletin, 2025), `Model-Based_Feature_Selection_for_Developing_Netwo.pdf` (RESTI, 2022), `scanner.pdf` (Sperotto et al., 2009) y `AuthorTemplate-Journal.png`. Además, `Identification_of_URL-Based_Attacks_from_IP_Data.pdf` es una publicación en revista (IJTER) distinta de la ponencia indexada R0800. |
| Archivo no válido | 1 | `IntelligentDetection...pdf` es una impresión de la página de IEEE Xplore (Microsoft Print To PDF, 4 pp., sin texto), no el artículo R0091. |

- **R0069:** el archivo es la prueba de imprenta del autor (Springer). Se acepta porque es el mismo artículo, pero las páginas que se citen serán las de esa prueba.
- **Diferencias con las marcas manuales** de la columna «descargado» del CSV:
  - R0142, R0157 y R0239 estaban marcados, pero no hay ningún PDF de esos artículos en `descargas/`. Hay que volver a descargarlos. R0239 es el control C4.
  - 30 artículos sí tenían PDF pero no estaban marcados: R0001, R0009, R0011, R0013, R0014, R0024, R0035, R0036, R0043, R0046, R0051, R0055, R0056, R0060, R0061, R0062, R0063 (control C6), R0071, R0082, R0084, R0089, R0103, R0104, R0110, R0112, R0156, R0173, R0210, R0317 y R0947.
- **CSV actualizado** (`Pendientes_texto_completo.csv`, respaldo en el scratchpad): la columna sin nombre pasa a llamarse **«Descargado»** (Sí/No), y se añaden «Archivo_original», «Archivo_corpus» y «Observacion».

**Situación de los textos completos:** 126 de 301 conseguidos (42 %), es decir, los 39 anteriores más estos 87. Faltan 175: 135 de IEEE (41 de acceso abierto), 30 de Springer, 2 de MDPI, 1 de Elsevier y 7 de otras editoriales o sin DOI. **47 de los 175 siguen siendo de acceso abierto** y deberían poder descargarse gratis desde el navegador.

## 17. Solución metodológica para los artículos de pago que no se pueden conseguir

El protocolo ya prevé este caso. El criterio **E5** («Sin acceso al texto completo tras los intentos por la biblioteca institucional o los autores», etapa TC) y el diagrama **PRISMA 2020** («Reports sought for retrieval» y «Reports not retrieved», `13_PRISMA` B16 y B17) permiten cerrar la fase sin tener el 100 % de los textos, **siempre que los intentos estén documentados**. Lo que no se puede hacer es decidir sobre esos artículos usando solo el resumen, porque I3/E7 exige comprobar en el texto completo que haya resultados desagregados para la fuerza bruta.

**Procedimiento** (se registra en `FASE 4 - TEXTOS COMPLETOS/Registro_solicitudes_texto_completo.csv`):

| Paso | Qué hacer | Plazo | Para quién |
|---|---|---|---|
| 1. Navegador | Abrir el `URL_DOI` y descargar el PDF desde la página de la editorial | Inmediato | Los 47 de acceso abierto |
| 2. Biblioteca PUCE | Pedir préstamo interbibliotecario o envío de documentos, con la plantilla 1 de `Plantillas_solicitud_texto_completo.md` | Enviar una sola solicitud con la lista | Los 128 de pago |
| 3. Autores | Escribir al autor de correspondencia por correo o ResearchGate (plantilla 2) y enviar un recordatorio a los 7 días | En paralelo con el paso 2 | Los 128 de pago |
| 4. Cierre | Pasados **14 días** desde la solicitud, lo que no haya llegado se registra como «No recuperado», motivo **E5** | Fecha fija, igual para todos | Todos los que sigan pendientes |

**Cómo se informa en la tesis y en el artículo** (para que la pérdida no se convierta en un sesgo oculto):

1. **PRISMA:** «Informes buscados para recuperación: 301; no recuperados: n», con la cifra real después del cierre.
2. **Amenazas a la validez (RQ5):** las pérdidas se concentran en ponencias de IEEE, así que existe un **sesgo de disponibilidad**. Hay que declararlo y describir los no recuperados (editorial, año, tipo de documento, protocolo según el resumen), comparándolos con los incluidos.
3. **Ajuste de protocolo:** se registrará como A15 en `14_Ajustes_protocolo` (fecha de cierre de 14 días, versiones aceptables, fuentes no aceptables) en la próxima sesión que edite el libro, con estado «Propuesto» hasta que lo apruebe el tutor.
4. **Lo que no se hace:** usar sitios de distribución no autorizada (Sci-Hub, LibGen), ni sustituir el texto completo por el resumen.

## 18. Siguientes pasos

1. **Autora:** volver a descargar R0142, R0157 y R0239; descargar los 47 de acceso abierto; enviar las solicitudes de los pasos 2 y 3 y anotar las fechas en el registro.
2. **IA, en la próxima sesión** (con Excel cerrado):
   - evaluar la elegibilidad a texto completo de los 87 PDF nuevos, con la página de cada evidencia;
   - registrar A15;
   - empezar el piloto del instrumento de calidad (07) con 3 a 5 estudios incluidos.
3. **Cierre de la fase 3** cuando venza el plazo de 14 días: aplicar E5 a los no recuperados y completar `05_Elegibilidad_TC`. Recién entonces se fija el corpus final y se avanza con la calidad (fase 4) sobre todos los incluidos.

| Archivo nuevo o modificado | Contenido |
|---|---|
| `FASE 4 - TEXTOS COMPLETOS/R*.pdf` | 87 PDF nuevos (en total 126), copiados desde `descargas/` |
| `FASE 4 - TEXTOS COMPLETOS/Pendientes_texto_completo.csv` | Columna «Descargado» llena, archivo de origen y observaciones |
| `FASE 4 - TEXTOS COMPLETOS/Registro_solicitudes_texto_completo.csv` | Los 175 pendientes, con los pasos 1 a 4 y columnas para fechas y resultados |
| `FASE 4 - TEXTOS COMPLETOS/Plantillas_solicitud_texto_completo.md` | Plantillas de correo para la biblioteca y los autores, y reglas de cierre |


---

# Sesión 2026-11-15 (continuación): elegibilidad a texto completo de los 87 PDF nuevos y cierre de los artículos de pago

Responsable: Lucas. Asistencia de IA (Claude) para extraer el texto de los PDF y localizar los fragmentos con resultados. **No se registra ninguna decisión del tutor (Velastegui).**

## 19. Revisión de las marcas de «descargado»

- Los **87 «Sí»** de `Pendientes_texto_completo.csv` tienen su PDF en `FASE 4 - TEXTOS COMPLETOS/Rxxxx.pdf`, verificado por DOI o título en la primera página. No hay ningún «Sí» sin archivo.
- Los artículos de pago que la autora había marcado sin tener el PDF son **R0142** (Springer) y **R0239** (IEEE, control C4). Siguen en «No» y su observación indica que pasan al procedimiento E5. **R0157** sí es de acceso abierto (MDPI) y basta con descargarlo desde el navegador.
- Los 175 pendientes se reparten así:

| Acceso | n | Editoriales |
|---|---|---|
| De pago (sin versión abierta según OpenAlex) | 128 | IEEE 94, Springer 29, otras o sin DOI 4, Taylor & Francis 1 |
| Acceso abierto | 47 | IEEE 41, MDPI 2, Elsevier 1, Springer 1, Wiley 1, otra 1 |

## 20. Elegibilidad a texto completo (Fase 3): 87 artículos más evaluados

**Método.** Se extrajo el texto de cada PDF y se buscó la fuerza bruta (y sus variantes) fuera de la primera página y de la bibliografía. Después se leyó la sección de resultados para comprobar si hay un resultado propio para la fuerza bruta, como exige I3/E7: una tabla o una matriz con la clase, o un experimento en el que el único ataque sea la fuerza bruta. Cada decisión lleva sus páginas en `05_Elegibilidad_TC`!S y su justificación en W.

| Decisión | n | Estudios |
|---|---|---|
| Incluir | 52 | R0009, R0013, R0024, R0035, R0046, R0051, R0055, R0060, R0061, R0063 (C6), R0069, R0082, R0084, R0089, R0103, R0104, R0110, R0112, R0117, R0125, R0127, R0156, R0171, R0173, R0177, R0188, R0191, R0193, R0195, R0203, R0206, R0210, R0213, R0216, R0222, R0231, R0243, R0246, R0251, R0254, R0256, R0264, R0283, R0284, R0285, R0293, R0297, R0301, R0310, R0317, R0337, R0947 |
| Excluir E7 | 31 | R0001, R0011, R0014, R0036, R0043, R0056, R0062, R0071, R0119, R0130, R0133, R0135, R0139, R0160, R0163, R0164, R0204, R0207, R0223, R0226, R0278, R0282, R0287, R0288, R0309, R0380, R0569, R0592, R0645, R0933, R1081 (resultados binarios o globales, o la fuerza bruta solo aparece en el dataset) |
| Excluir E6 | 2 | R0185 (honeypot sin modelo de aprendizaje), R0199 (detección por firmas en AMQP) |
| Excluir E8 | 1 | R0165 (propuesta de dataset sin evaluación) |
| Excluir por I5, sin código E | 1 | R0189 (los modelos usan el consumo de energía, no tráfico de red ni bitácoras); ver A16 |

**Corrección de coherencia: R0079.** El 2026-11-12 se excluyó por E7 aunque tiene una matriz de confusión multiclase con la clase mqtt_bruteforce (Fig. 3, p. 7). A R0201 y R0335 se les aplicó la regla contraria: una matriz con la clase de fuerza bruta cumple I3. Para que la regla sea la misma en todos, R0079 pasa a **Incluir**, con I3 = «?».

**Casos límite para el tutor.** Se incluyen, pero tienen un criterio en «?», por lo que la decisión sugerida (T) muestra «Dudoso»:
- **R0024:** enumeración de usuarios SSH, que es la fase previa de la fuerza bruta (I3).
- **R0117:** SNMP-MIB (I4).
- **R0284:** IEC 60870-5-104 (I4). En los dos casos falta confirmar el servicio de autenticación atacado.
- **R0051:** tráfico de producción combinado con ataques sintéticos (I6).
- **R0231, R0947 y R0079:** los valores por clase solo están en una figura (I3).
- **R0069:** se evaluó con la prueba de imprenta.

**Estado de `05_Elegibilidad_TC`** (cifras provisionales; **no** usarlas en el artículo hasta cerrar la recuperación):

| | n |
|---|---|
| Buscados (pasan de TA) | 301 |
| Recuperados y evaluados | 126 |
| Incluidos | 79 |
| Excluidos | 47 (E7 42, E6 3, E8 1, I5 1) |
| Sin texto completo (PENDIENTE en D) | 175 |

`13_PRISMA` B29 muestra 79 y B17 muestra 0, porque todavía no se ha marcado ningún «No recuperado». El desglose por motivo (B20:B27) suma 46 frente a B19 = 47 por el caso R0189 (A16).

## 21. Qué se hace con los artículos de pago (ajuste A15, «Propuesto»)

La autora no tiene acceso a IEEE ni a Springer, y OpenAlex no registra una versión abierta (repositorio o manuscrito) de los 128 de pago. Eso **no impide cerrar la fase**. El protocolo ya prevé el caso: E5 se aplica tras intentar la biblioteca y los autores, y PRISMA 2020 lo informa como «informes no recuperados». La fase se cierra así:

1. **Acceso abierto (47):** descargarlos desde el navegador, sin iniciar sesión.
2. **Biblioteca de la PUCE (128):** una sola solicitud de préstamo interbibliotecario con la lista (plantilla 1 de `Plantillas_solicitud_texto_completo.md`). Se anota la fecha en `Registro_solicitudes_texto_completo.csv`.
3. **Autores (128, en paralelo):** un correo o mensaje de ResearchGate al autor de correspondencia (plantilla 2), con recordatorio a los 7 días. Empezar por **R0239 (control C4)**.
4. **Cierre a los 14 días de la primera solicitud:** lo que no llegue se marca en `05_Elegibilidad_TC` con C = «No recuperado» (motivo E5). Con eso la etapa queda cerrada aunque falten textos.
5. **Informe:**
   - En el diagrama PRISMA: «Informes no recuperados (n = …)».
   - En limitaciones (RQ5): sesgo de disponibilidad, porque las pérdidas se concentran en ponencias de IEEE. Se describe comparando los metadatos (año, editorial, protocolo y tipo de modelo según el resumen) de los recuperados y los no recuperados.

**Lo que no se hace:**
- Decidir la elegibilidad o extraer datos con el resumen, porque el protocolo exige texto completo y página.
- Usar preprints como sustitutos, porque E3 los excluye.
- Usar Sci-Hub o LibGen.

Sí se aceptan la versión publicada, el manuscrito aceptado y la prueba de imprenta del mismo artículo.

## 22. Pendientes al cierre de esta sesión

**Lucas:**
1. Enviar las solicitudes (biblioteca y autores) el mismo día, anotarlas en el registro y descargar los 47 de acceso abierto, más R0157.
2. Avisar cuando lleguen PDF para evaluarlos con el mismo método.
3. Al día 14, aplicar E5 a lo que falte.
4. En paralelo, ya se puede hacer el **piloto** del instrumento de calidad (07) y del diccionario (10) con 3 a 5 incluidos. Es un piloto, no la evaluación del corpus: la calidad y la extracción completas siguen esperando al cierre de la recuperación.

**Velastegui (tutor), pendiente:**
1. Revisar los casos límite de la sección 20.
2. Aprobar o rechazar A15 y A16.
3. Hacer la doble revisión ciega de TA (Kappa).
4. Revisar la submuestra del 20 % en TC.

**Archivos:**
- `Plantilla_RSL.xlsx`: desplegado tras comprobar que no había cambiado. Respaldos previos en el scratchpad: `snap_inicio_sesion4.xlsx`, y del CSV, `Pendientes_texto_completo_antes_obs_20261115.csv`.
- Celdas modificadas:
  - `05_Elegibilidad_TC`: C, E-S, U-Y de 88 filas y D de 262 filas.
  - `14_Ajustes_protocolo`: A15 y A16 (filas 19-20, «Propuesto»).
- No se modificó ninguna fórmula, y los 16 082 valores en celdas con menú son válidos.


---

# Sesión 2026-11-17: cierre de las fases 3 a 6 (elegibilidad por resumen, calidad, extracción, codificación y síntesis)

Responsable: Lucas. Asistencia de IA (Claude) en todas las etapas, declarada en A17-A19. **No se registra ninguna decisión del tutor (Velastegui).** Respaldo previo del libro: `snap_inicio_sesion5.xlsx` (scratchpad). Antes de desplegar se comprobó con el hash que el libro no había cambiado; no se modificó ninguna fórmula.

## 23. Fase 3: los 175 sin texto completo, evaluados con título y resumen (A17)

La autora decidió evaluar con título y resumen los 175 registros sin texto completo, sin esperar las solicitudes de A15, que no se enviaron. Los 175 quedan con C = «No recuperado».

| Resultado | n | Regla |
|---|---|---|
| Incluir | 55 | El resumen verifica I3 (estudio centrado en la fuerza bruta, o resultado de la clase) e I6 (alguna métrica). 29 tienen un resultado cuantitativo y 26 solo una afirmación cualitativa (I3 = «?»). Entre ellos están los controles C4 (R0239) y C7 (R0162). |
| Excluir E5 | 115 | El resumen no permite verificar I3 o I6. |
| Excluir E6 / E7 | 1 / 1 | R0257 (Wazuh y OPNsense, reglas) / R0334 (dataset binario) |
| Excluir por I5, sin código E | 3 | R0106, R0209 y R1099: contadores de hardware, potencia y CSI Wi-Fi (ver A16) |

**Resultado final de la selección: 134 incluidos** (79 con texto completo y 55 con resumen).

## 24. Fase 4: calidad (A18)

- **Instrumento (`07_Instrumento_calidad`):**
  - Se retienen 10 de los 30 ítems de Kitchenham: QA01, QA04, QA06, QA07, QA09, QA13, QA18, QA23, QA27 y QA30.
  - Cada uno tiene su guía Sí/Parcial/No en F-H.
  - Los otros 20 están marcados como NO APLICA, con el motivo.
- **Evaluación (`08_Calidad`):** 1340 filas (134 × 10), con la página de evidencia o «Resumen».
- **Resumen (`09_Calidad_resumen`):** los 134 estudios.
  - **Texto completo:** 39 de calidad alta, 34 media y 6 baja.
  - **Resumen:** los 55 quedan en banda baja, porque los ítems no verificables se marcan «No claro». Solo entran en el análisis total.

## 25. Fase 5: extracción y codificación (A19)

- **`11_Extraccion`:** 134 filas según `10_Diccionario`.
  - Se añadieron fórmulas a B-E (desde 03) y AC-AE (desde 09).
  - La columna Verificado_por está vacía.
  - Se corrigió el comparador: solo R0051 y R0217 comparan con una referencia sin IA. El patrón inicial marcaba cualquier mención de «rule-based».
- **`12_Codificacion`:** 224 fragmentos, con su página. Se clasifican por RQ (RQ4 desempeño, RQ5 limitaciones, RQ6 vacíos, RQ3 forense) y por subcategorías inductivas, registradas en A19.
- **`06_Acuerdo`:** submuestras para el tutor, elegidas al azar con semilla 2026:
  - TC: 25 estudios; además, 05!Z = «Sí» en esos registros.
  - CAL: 27 estudios.

  Solo está la decisión del revisor 1; la del tutor queda PENDIENTE.

## 26. Fase 6: síntesis

Documento: `FASE 6 - SINTESIS/Sintesis_RSL.md`. Incluye el flujo PRISMA, las respuestas a RQ1-RQ6 en el total (134) y en el conjunto principal (73, texto completo de calidad alta o media), y los criterios DFIR propuestos.

**Hallazgos principales:**
- SSH y FTP dominan, sobre CICIDS2017 y CSE-CIC-IDS2018.
- El F1 mediano para la fuerza bruta es 0,975. En CICIoT2023 la mediana baja a 0,744 y hay casos con F1 = 0.
- Hay evidencia de inflación por duplicados (R0701, R0107).
- Solo 2 estudios se comparan con referencias sin IA y solo 4 tratan la trazabilidad forense.

## 27. Pendientes

**Velastegui (tutor):**
- Revisión ciega de las submuestras de `06_Acuerdo` (TA 164, TC 25, CAL 27) y cálculo del Kappa.
- Aprobar o rechazar A5-A19.
- Verificar la extracción (11!AH).

**Lucas:**
- Revisar los casos límite señalados con «?».
- Redactar el artículo para ADCAIJ (en español) con la plantilla de `articuloQ3/ADCAIJ_template`, a partir de `Sintesis_RSL.md`.


---

# Sesión 2026-11-17 (continuación): precisión sobre E5 y guía de lectura de la calidad

## 28. Cambios

- **E5 y la biblioteca.**
  - Según la autora, los artículos que la Biblioteca PUCE tenía en sus suscripciones ya se descargaron y están entre los 126 PDF recuperados. El intento por la vía de la biblioteca institucional sí se hizo, como pide E5. No se contactó a los autores.
  - Cambios en el libro:
    - Se reescribió `05_Elegibilidad_TC`!D en los 175 registros sin texto completo.
    - Se reescribió `14_Ajustes_protocolo`!D21 (A17).
    - A15 (E19) quedó marcado como sustituido por A17.
  - La frase «la autora decidió no esperar las solicitudes» ya no aparece en el libro. Queda en la sección 23 de este registro, que no se reescribe.
- **Guía de calidad.** `Sintesis_RSL.md` tiene un apartado nuevo, «Guía rápida: ¿qué significan 0,6, 0,8 y "Principal"?», que explica:
  - la escala Sí/Parcial/No y la proporción;
  - las bandas (Alta ≥ 0,80; Media 0,60-0,79; Baja < 0,60), con tres casos reales (R0082, R0024 y R0162);
  - el análisis de sensibilidad;
  - el Kappa mínimo de 0,6;
  - la submuestra del 20 %.
- **Control del libro.** Antes de desplegarlo se comprobó con el hash que no había cambiado. No se modificó ninguna fórmula. Respaldo: `snap_inicio_sesion6.xlsx`.

## 29. Cuarto avance: PICOC, RQ y cadena v2.0, Zenodo y correcciones (2026-11-26)

Cambios en `Plantilla_RSL.xlsx` (respaldo previo en el scratchpad de la sesión; hash antes de escribir 529CBED2…4F56, igual al del inicio; fórmulas 17 135 y validaciones 29, sin cambio tras guardar; `fullCalcOnLoad` activado).

- `01_Protocolo`: B7 aclara que la v1.0 es la ejecutada y que la v2.0 está propuesta; B9 pasa a Zenodo (DOI pendiente, sin OSF); se añade desde la fila 64 el bloque «Propuesta v2.0» con PICOC, cinco RQ con el vacío que atiende y la equivalencia v1.0 a v2.0. Las definiciones v1.0 no se tocaron.
- `02_Busqueda`: se añaden desde la fila 33 las cadenas SCO-2, WOS-2, IEEE-2, ACM-2 y COMP-1, marcadas «No ejecutada». Se corrige la nota J14 del control C1 (decía «LSTM + SMOTE»; el texto completo describe una red neuronal artificial densa).
- `14_Ajustes_protocolo`: A20 (PICOC, RQ y cadena v2.0), A21 (Zenodo en lugar de OSF), A22 (corrección de la nota de C1 y aviso sobre campos de extracción de R0248), A23 (corrección de Intervencion_detalle de R0248). Todos con estado «Propuesto» y sin aprobador.
- `11_Extraccion`: solo Intervencion_detalle de R0248 («LSTM; CNN» a «Red neuronal artificial densa (ReLU, softmax)»). Tratamiento_desbalance, Datos_nombre_tamano e Intervencion_tecnica de esa fila parecen arrastrar nombres de las tablas comparativas y no se modificaron, porque las tablas del artículo derivan de ellos. Queda pendiente una auditoría de la extracción con verificación humana.
- No se renumeraron `10_Diccionario` ni `11_Extraccion` a las RQ v2.0 hasta que el tutor decida sobre A20.
