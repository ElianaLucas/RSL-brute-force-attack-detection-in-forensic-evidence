---
name: redaccion-articulo-cientifico
description: Genera y redacta los apartados del artículo científico (título, introducción, materiales y métodos, referencias) de modo que cumplan todos los criterios de la rúbrica (100 %). Use when the user asks to write, draft, or develop scientific research paper sections based on a selected journal template.
---

# Redacción de un artículo científico con aseguramiento de calidad al 100 %

Esta habilidad guía la redacción de los apartados clave de un artículo científico (título, introducción, materiales y métodos y referencias). Se ajusta estrictamente a la plantilla oficial de la revista elegida y a todos los requisitos de la rúbrica de evaluación. La entrega final es un archivo `.md` que la autora convertirá a PDF.

## Reglas de integridad (no negociables)

Sin ellas ningún apartado puede tener la calificación máxima:

- **Datos reales.** Toda cifra, conteo o resultado del estudio sale de las fuentes del proyecto (ver «Fuentes del proyecto»). No se inventan ni se redondean a conveniencia datos, porcentajes o estudios. Si falta un dato, se marca `[PENDIENTE: …]` y se avisa.
- **Referencias reales y verificadas.** Solo se citan trabajos que existen y cuyo DOI o enlace se comprobó. Si una referencia no puede verificarse, se marca `[VERIFICAR]`; nunca se completa de memoria.
- **Método fiel a lo ejecutado.** Materiales y Métodos describe lo que realmente se hizo, incluidas las desviaciones del protocolo y las herramientas que se usaron (también las de apoyo automatizado o de IA), como exigen PRISMA 2020 (ítem 8) y las normas éticas de la revista.
- **Paráfrasis propia.** No se copian frases de las fuentes. Cuando se necesita un texto literal, va entre comillas, con la cita y la página.

## Flujo de trabajo

### Paso 1. Analizar la plantilla y la revista

Antes de redactar nada, se lee la plantilla y las normas para autores. Para ADCAIJ están en `FASE 3 - BUSQUEDA INFORMACIÓN EN BDD/EVIDENCIAS Y CONTROL/articuloQ3/ADCAIJ_template/` (`ADCAIJ_Template_2026_V6.pdf` y `.dotx`). El PDF se puede leer con `pypdf`. Se anota:

- **Idioma exigido.** La plantilla de ADCAIJ dice «Please write your text in good English». Hay que confirmar con la autora si el manuscrito va en inglés o en español. Si va en inglés, también se entrega la versión en español del título y del resumen.
- **Estilo bibliográfico.** ADCAIJ cita autor y año: (Corchado and Lees, 2001), y (Corchado et al., 2003) con tres autores o más. Las referencias van al final, en orden alfabético por el primer autor y con DOI.
- **Extensión.** ADCAIJ recomienda entre 14 y 25 páginas, con un máximo de 10 palabras clave.
- **Estructura.** Las secciones van numeradas (1, 1.1, 1.1.1); el resumen no se numera.
- **Otros requisitos:** página de título, contribución de cada autor, declaraciones, tablas y figuras.

Si la autora pide otra revista, se repite este análisis con su plantilla. Nunca se asumen sus normas.

### Paso 2. Reunir la evidencia

Para la RSL de esta tesis las fuentes son:

| Necesidad | Fuente |
|---|---|
| Resultados, RQ1-RQ6, cifras PRISMA, sensibilidad | `FASE 6 - SINTESIS/Sintesis_RSL.md` |
| Protocolo: PICOC, RQ, criterios I/E, umbrales | `Plantilla_RSL.xlsx`, hoja `01_Protocolo` |
| Cadenas ejecutadas, fechas, filtros y conteos por base | `02_Busqueda` (no `Cadena búsqueda .docx`, que es una versión anterior) |
| Desviaciones del protocolo | `14_Ajustes_protocolo` y `Registro_cambios_Fase2.md` |
| Datos de los estudios incluidos | `11_Extraccion` y `05_Elegibilidad_TC` |
| Marco teórico y antecedentes | `FAS2 -PLAN Y PROTOCOLO/Plan_investigacion_V3.docx` (referencias numeradas) |
| Metadatos de las referencias | Exportaciones BibTeX de `FASE 3 - BUSQUEDA…` y `03_Registros` |

### Paso 3. Redactar por secciones

Se redacta un apartado cada vez. Se le muestra a la autora y se itera antes de pasar al siguiente.

### Paso 4. Validar la rúbrica

Se aplica la lista de comprobación del final. Lo que no llegue al puntaje máximo se corrige o se informa como pendiente.

### Paso 5. Consolidar el `.md`

Se genera un único archivo `Articulo_<revista>_<fecha>.md` en `EVIDENCIAS Y CONTROL/articuloQ3/`, en Markdown limpio y apto para un convertidor de Markdown a PDF:
- encabezados `#` y `##` numerados como pide la revista;
- tablas en Markdown;
- figuras como `![Figura N. Título](ruta)`, con su fuente debajo;
- referencias al final, en el estilo de la revista.

## Directrices por apartado

### 1. Título (2/2 puntos)

- **Claro y específico:** refleja fielmente lo investigado: tema central, objeto de estudio, tecnología o enfoque y, en una RSL, el tipo de estudio.
- **Formal:** cumple la extensión y el idioma de la revista. Si hace falta, incluye la traducción.
- **Recomendaciones:**
  - unas 12 a 20 palabras;
  - sin siglas no definidas;
  - sin signos de interrogación;
  - sin palabras de relleno («estudio sobre…», «análisis de…»).
- **Entrega:** se proponen tres alternativas, se justifica la recomendada y se verifica que coincida con el objetivo y los resultados.

### 2. Introducción (8/8 puntos)

Es un texto cohesionado, de unos 5 a 7 párrafos, con una idea principal por párrafo y cada afirmación respaldada por una cita. Debe integrar, en este orden lógico:

1. **Contexto e importancia del problema**, con cifras de fuentes verificables.
2. **Antecedentes científicos relevantes:** trabajos y revisiones previas, y en qué se quedaron.
3. **Vacío de conocimiento** que motivó el estudio, explícito y no genérico.
4. **Pregunta de investigación y objetivo** orientador. En una RSL se enumeran las RQ.
5. **Contribución real**, sustentada en los resultados obtenidos y sin prometer más de lo que muestran.
6. Opcionalmente, un párrafo que adelanta la organización del artículo.

**Tiempos verbales:** presente para el conocimiento vigente («los IDS basados en ML detectan…»); pasado para lo que hizo este estudio.

### 3. Materiales y Métodos (8/8 puntos)

Es una descripción rigurosa y reproducible, **siempre en tiempo pasado** («se seleccionaron», «se aplicó», «se analizaron»). Se organiza en subsecciones numeradas:

1. **Enfoque, diseño, contexto y periodo.** En una RSL: Kitchenham y Charters (2007), PRISMA 2020 y PRISMA-S, con el periodo de publicación y las fechas de ejecución.
2. **Población, muestra y unidades de análisis; criterios de selección.** Bases de datos, cadenas exactas por base (de `02_Busqueda`), filtros, fechas de búsqueda, criterios I/E con sus códigos y estudios de control.
3. **Variables, indicadores y su medición.** Campos de extracción ligados a las RQ e instrumento de calidad (ítems, escala, umbrales de las bandas).
4. **Recursos tecnológicos, con versiones y configuración.** Por ejemplo: gestor bibliográfico (Zotero o Mendeley, versión), hoja de cálculo, Python 3.12 con openpyxl o pypdf, la API de OpenAlex y cualquier herramienta automatizada o de IA usada.
5. **Procedimiento paso a paso, por etapas.** Búsqueda, deduplicación, cribado por título y resumen, recuperación y elegibilidad a texto completo, calidad, extracción, codificación y síntesis, con los conteos del diagrama PRISMA.
6. **Análisis de datos, control de calidad y reducción de sesgos.** Doble revisión de una submuestra y Kappa (o su estado, si está pendiente), análisis de sensibilidad, tratamiento de los no recuperados y desviaciones del protocolo.
7. **Consideraciones éticas.** Datos secundarios publicados, sin participantes humanos; disponibilidad de los datos (por ejemplo, un paquete en Zenodo) y declaración de herramientas automatizadas.

### 4. Citas, referencias y gestor bibliográfico (8/8 puntos)

- **Correspondencia 1:1.** Toda cita del texto está en la lista de referencias, y toda referencia de la lista se cita en el texto. Al final se comprueba de forma automática (extraer las citas del texto y cruzarlas con la lista).
- **Datos completos según el estilo de la revista:** autores, año, título, revista o congreso, volumen, número, páginas y DOI en formato `https://doi.org/...`.
- **Gestor bibliográfico.** Se entrega también un archivo `.bib` con exactamente las referencias citadas, para importarlo en Zotero o Mendeley. Se generan a partir de los BibTeX descargados o de los DOI verificados.
- **Verificación.** Cada DOI se comprueba (por ejemplo, con la API de OpenAlex o Crossref). Lo que no se pueda verificar queda marcado `[VERIFICAR]`.

### 5. Redacción, ortografía y estilo (8/8 puntos)

- Claridad, coherencia y precisión académica; registro formal e impersonal.
- Tiempos verbales: pasado para los procedimientos y resultados propios; presente para el conocimiento vigente y para lo que muestran las tablas («la Tabla 2 muestra…»).
- Cada sigla se define la primera vez que aparece, con la forma completa seguida de la sigla entre paréntesis. Después solo se usa la sigla.
- Ortografía y puntuación impecables: tildes, mayúsculas y comas decimales o puntos según el idioma de la revista.
- Párrafos de una idea principal, de 4 a 8 líneas, con conectores lógicos.
- Control de plagio: paráfrasis propia de las fuentes y ninguna frase copiada sin comillas y cita.

### 6. Adaptación a la plantilla y extensión (8/8 puntos)

- Se respeta la estructura, el orden de las secciones, la numeración y los límites de extensión de la revista. Se estima la extensión: unas 500 palabras por página en una columna.
- Se indica a la autora lo que el Markdown no puede reproducir, como la tipografía, las columnas o la cabecera de la plantilla. Debe ajustarlo al pasar el texto a la plantilla `.dotx` o al convertidor.

### 7. Organización y recursos visuales (8/8 puntos)

- **Formato:** cada tabla y figura va numerada (Tabla 1, Figura 1), con un título descriptivo y la fuente («Fuente: elaboración propia a partir de…»).
- **Mención en el texto:** toda tabla o figura se menciona e interpreta en el texto antes de aparecer.
- **Elementos mínimos en una RSL:**
  - diagrama de flujo PRISMA 2020;
  - tabla de cadenas de búsqueda por base;
  - tabla de criterios I/E;
  - tabla de características de los estudios incluidos;
  - tablas o figuras de síntesis por RQ.
- **Legibilidad:** las tablas no pasan de unas 7 columnas; las figuras se generan con datos reales del proyecto.

## Lista de comprobación de la rúbrica (al final de cada entrega)

Se incluye esta tabla al final de la respuesta (no en el artículo), con el estado real de cada criterio:

| Criterio | Máx. | Comprobación | Estado |
|---|---|---|---|
| Título | 2 | Específico, fiel a la investigación, extensión e idioma de la revista | ✅ / ⚠️ |
| Introducción | 8 | Contexto, antecedentes, vacío, pregunta y objetivo, contribución; todo citado | |
| Materiales y Métodos | 8 | Diseño, periodo, población y criterios, variables, herramientas con versión, etapas, sesgos, ética; en pasado | |
| Citas y referencias | 8 | Correspondencia 1:1 comprobada, DOI verificados, estilo de la revista, `.bib` entregado | |
| Redacción y ortografía | 8 | Tiempos verbales, siglas definidas, paráfrasis propia, ortografía | |
| Plantilla y extensión | 8 | Estructura, numeración y límites de la revista | |
| Recursos visuales | 8 | Numeración, título, fuente, mención e interpretación en el texto | |

Si un criterio queda en ⚠️, se explica qué falta y qué debe aportar la autora. Nunca se da por cumplido un criterio que no se ha comprobado.
