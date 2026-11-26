# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this folder is

This is not a software project. It holds the evidence and working documents for an undergraduate thesis at PUCE Sede Esmeraldas (Ingeniería en Tecnologías de la Información). The thesis is a **Systematic Literature Review (RSL)**:

> *Aplicación de la Inteligencia Artificial en la detección forense de ataques de fuerza bruta en sistemas informáticos: Revisión Sistemática de Literatura* (period 2021–2026; protocols SSH, FTP, HTTP/HTTPS, MQTT).

All documents are in **Spanish**. Write in formal academic Spanish unless asked otherwise. Methodology: Kitchenham & Charters (2007), PRISMA 2020, PRISMA-S. Target journal: ADCAIJ (Advances in Distributed Computing and Artificial Intelligence Journal, Q3). The folder is on OneDrive and is not a git repo, so there is no version history. Don't overwrite or rename evidence files (exports, screenshots).

There is no build, lint or test. The work is reading and editing `.docx`, `.xlsx` and `.bib` files. There is no Python or Office tooling installed here by default. From PowerShell 5.1, `.docx` and `.xlsx` can be read as zip files with `System.IO.Compression.ZipFile` (`word/document.xml`; `xl/workbook.xml`, `xl/sharedStrings.xml`, `xl/worksheets/sheetN.xml`). Writing them safely needs a proper library or skill (docx/xlsx), not regex on the XML.

## Layout (by RSL phase)

- `FAS2 -PLAN Y PROTOCOLO/`: phase 2.
  - `Plan_investigacion_V3.docx`: the full research plan (problem, theoretical framework, Ecuadorian legal basis, PICOC, methodology, schedule, IEEE-style numbered references).
  - `Cadena búsqueda .docx`: the base search string and its per-database translation. String creation date for PRISMA: 5 Nov 2026.
- `FASE 3 - BUSQUEDA INFORMACIÓN EN BDD/`: phase 3, database searches. There is one folder per database with the raw BibTeX exports and screenshots. Note that the `SCORPUS` spelling means Scopus.
  - `SCORPUS/`: the Scopus export (339 entries) and `rayyan_referencias_scorpus.bib`, the same records prepared for the Rayyan screening tool (also 339 entries, but not byte-identical). The `C*.png` files are screenshots that show control studies were retrieved.
  - `IEEE EXPLORE/`: IEEE Xplore only exports in batches of 25, so there are about 25 `IEEE Xplore Citation BibTeX Download <timestamp>.bib` files (about 618 entries total). `txt/` is a near-duplicate copy: it lacks `...19.8.2.bib` and has `...19 (3).bib`, which is identical to `...19.36..bib`. Check this before counting records so nothing is counted twice.
  - `ACM DIGITAL/`: one `.bib` per record (4 records).
  - `WEB OF SCIENCE/savedrecs.bib`: 50 entries (keys like `WOS:...`).
  - `EVIDENCIAS Y CONTROL/Plantilla_RSL.xlsx`: **the central control workbook** (see below). `EVIDENCIAS Y CONTROL/Registro_cambios_Fase2.md` is the running change log: append a new dated section for every session that edits the workbook, and don't rewrite earlier sections. The only copy of `Plan_investigacion_V3.docx` is the one in `FAS2 -PLAN Y PROTOCOLO/`.
  - The workbook is often open in Excel, which locks it. Ask the user to close it before reading or writing. Back it up to the scratchpad first, and check it hasn't changed since the backup before overwriting it. Excel COM automation does not work from this environment, so after saving with openpyxl set `fullCalcOnLoad` and check formula results with your own calculation.

## Plantilla_RSL.xlsx: the RSL pipeline

Every sheet maps to a CSV with the same name in a planned Zenodo data package (see `00_Leeme`). Cell conventions: **yellow** cells are manual or dropdown input, and **green** cells are formulas that must not be overwritten. Dropdown values live in `15_Listas`.

The sheets are filled in this order: `01_Protocolo` → `02_Busqueda` → `03_Registros` → `04_Cribado_TA` (+`06_Acuerdo` on a subsample) → `05_Elegibilidad_TC` (+06) → `07_Instrumento_calidad` pilot → `08_Calidad` (+06) → `09_Calidad_resumen` → `10_Diccionario` pilot → `11_Extraccion` → `12_Codificacion` → `13_PRISMA`. Any change made after the protocol is fixed gets logged in `14_Ajustes_protocolo` with its date, stage and approval.

**Golden rule (from `00_Leeme`):** no data point without a page number, no decision without a reviewer and a date, and no extraction field without an RQ.

Key definitions in `01_Protocolo`:
- **RQ1–RQ6**: protocols/attacks/environments; AI techniques; evidence sources and datasets plus forensic traceability; performance vs. non-AI baselines; limitations and threats to validity; gaps and DFIR selection criteria.
- **Inclusion I1–I6 / exclusion E1–E8**: these codes are what screening, eligibility and PRISMA refer to. Two points matter most:
  - Studies of general IDS qualify only if brute force is its **own class with disaggregated results** (I3/E7).
  - Rule, threshold, signature or blacklist methods with no ML model are excluded (E6).
- Reviewers: Lucas and Velastegui. Quality bands: High ≥ 0.8, Medium ≥ 0.6. Double-review subsample: 20% (minimum 10 studies). Minimum Cohen's Kappa: 0.6.
- `03_Registros`: `Article_ID` values (R0001…) are unique and never renumbered. A duplicate is marked by writing the kept ID in `Duplicado_de`.
- `02_Busqueda`: one row per executed query (SCO-1, WOS-1, IEEE-1, ACM-1), with the exact string, filters, date, counts, export file and screenshot. It also lists **control studies C1–C8**, known papers the strings must retrieve. C8 (Park et al. 2021) must be retrieved **and** then excluded under E6. Formula cells check that the controls cover SSH, FTP, HTTP/HTTPS and MQTT.

## Current status (2026-11-17)

- **Phase 2 (search) is closed:** 1121 records were loaded in `03_Registros` (R0001–R1121), 305 duplicates were verified by the reviewer, and 816 unique records remain.
- **Controls:** C6 and C7 were replaced on 2026-11-12, because the originals are not indexed in the four databases. The new C6 is Kummerow 2024 (R0063) and the new C7 is Leevy 2021 (R0162). C7 was chosen after the search, which is declared as deviation A12.
- **Phase 3, title/abstract screening, is done by Lucas (AI-assisted, declared in A13):**
  - 301 records go to full text and 515 are excluded.
  - In `06_Acuerdo`, column C (reviewer 1) is filled for the 164-record subsample. Column D (tutor) is PENDING, so Kappa is not computed yet.
- **Phase 3, full-text eligibility, is closed (2026-11-17), with 134 included:**
  - As of 2026-11-15, all 126 PDFs on disk (`FASE 4 - TEXTOS COMPLETOS/Rxxxx.pdf`) are evaluated: 79 included and 47 excluded (E7 42, E6 3, E8 1, and R0189 excluded for failing I5 with no E code, proposal A16).
  - R0079 was corrected from E7 to Incluir: the rule is that a results matrix or table containing the brute-force class satisfies I3, even when the values appear only in a figure.
  - Borderline cases for the tutor have a "?" criterion (T shows Dudoso): R0024, R0117, R0284, R0051, R0231, R0947, R0079 and R0075.
  - 175 records have no full text: 128 paywalled (IEEE 94, Springer 29) and 47 OA. They are tracked in `Pendientes_texto_completo.csv` and `Registro_solicitudes_texto_completo.csv`.
  - On 2026-11-17 the author decided (A17, superseding the request procedure in A15) to evaluate the 175 from title and abstract.
    - All 175 have C = "No recuperado".
    - Included only when the abstract verifies I3 and I6: 55 (29 quantitative, 26 qualitative with I3 "?"; includes controls C4 R0239 and C7 R0162).
    - Excluded: E5 115, E6 1 (R0257), E7 1 (R0334), and I5 3 (R0106, R0209, R1099).
    - The decision rules for the abstracts are in `scratchpad/tc_resumen.txt` and the change log §23.
  - IEEE and MDPI block scripted downloads. Never use preprints (E3) or Sci-Hub.
- **Phases 4–6 are done (AI-assisted, declared in A18–A19), with tutor verification pending:**
  - **07:** 10 Kitchenham items retained, with guides.
  - **08/09:** 134 × 10 scores with pages. Full text: Alta 39, Media 34, Baja 6. Abstract-only: all 55 Baja.
  - **Sensitivity sets:** "Principal" = 73 full-text Alta/Media studies; "Total" = 134.
  - **11:** 134 rows, extracted by regex rules on the PDF text. Formulas were added to B–E and AC–AE. AH (Verificado_por) is empty. Known errors: it may list datasets cited only in comparison tables, and it leaves the protocol NR when the text doesn't name it.
  - **12:** 224 coded fragments.
  - **06:** subsamples for the tutor (TC 25, CAL 27; seed 2026).
  - **Synthesis (RQ1–RQ6, PRISMA numbers, DFIR criteria):** `FASE 6 - SINTESIS/Sintesis_RSL.md`. The scripts, the decision files and `fases.json` are copied to `FASE 6 - SINTESIS/scripts_y_datos/`. The scripts expect the extracted PDF text (`txt/`) and `corpus816.json` from the original scratchpad, so they cannot be rerun as-is.
- **Next:** write the ADCAIJ article (Spanish), using the template in `EVIDENCIAS Y CONTROL/articuloQ3/ADCAIJ_template/`, from `Sintesis_RSL.md`.
- **Never record decisions for the tutor (Velastegui).** All approvals in `14_Ajustes_protocolo` stay "Propuesto".
- **Excel overwrite risk:** on 2026-11-12, Excel saved a stale copy over the workbook. Always compare the file hash before deploying.
- **Dropdown menus** exist in 30 ranges. `04!S` uses `P_Criterios` (I1–E8) and `05!V` uses `P_Exclusiones` (E1–E8).

## Known inconsistency to keep in mind

The search strings in `Cadena búsqueda .docx` are the earlier version (no wildcards). The strings in `02_Busqueda` and in the `01_Protocolo` PICOC blocks are a reformulated v1.0 with wildcards and extra terms (e.g. `"login attempt*"`, `IoT`, `detect*`). When quoting "the" search string, use the one that was actually executed for that database, as recorded in `02_Busqueda`. Point out any mismatch rather than silently harmonizing it.

## Actualización 2026-11-26 (repositorio y artículo)

- El artículo vigente es `articuloQ3/versiones/Articulo_ADCAIJ.tex` (único .tex del proyecto). El PDF para el docente es `articuloQ3/Lucas_Eliana_articulo_avance.pdf`.
- Repositorio Git local con remoto `origin` (GitHub, público). El `git push` lo hace la autora (requiere su inicio de sesión). `.gitignore` excluye los PDF de `FASE 4 - TEXTOS COMPLETOS`, la carpeta `correciones` y los temporales de LaTeX.
- Datos y protocolo irán a Zenodo (no OSF). OpenAlex se conserva solo para localizar textos de acceso abierto y estimar la cadena. Declaración de IA: Claude Sonnet 5.5 (razonamiento medio) y Rayyan, con datos por confirmar por la autora.
- Guía de pasos pendientes: `FASE 3 - BUSQUEDA INFORMACIÓN EN BDD/EVIDENCIAS Y CONTROL/Guia_pasos_pendientes_y_Zenodo.md`. Cambios del cuarto avance: `articuloQ3/Cambios_cuarto_avance.md`.
