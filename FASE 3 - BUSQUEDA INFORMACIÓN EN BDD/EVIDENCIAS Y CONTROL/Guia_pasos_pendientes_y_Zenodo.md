# Guía de pasos pendientes, Zenodo y GitHub

Fecha: 2026-11-26. Se basa en el Plan de investigación V3 (sección 3.7, seis fases; sección 4, cronograma de septiembre de 2026 a enero de 2027) y en los cambios hechos hasta hoy.

## 1. Qué se hizo hoy y qué falta

| Tema | Estado |
|---|---|
| Artículo (`articuloQ3\versiones\Articulo_ADCAIJ.tex`) | Párrafos sobre OpenAlex y sobre el modelo de IA reescritos. Compila sin errores y mide 28 páginas |
| PDF para el docente | `articuloQ3\Lucas_Eliana_articulo_avance.pdf`, actualizado |
| Repositorio de GitHub | Preparado y con el primer commit hecho en tu computador. **Falta el `git push`, que debes hacer tú** (sección 6) |
| Zenodo | Pasos en la sección 5 |
| `Plantilla_RSL.xlsx` | Sin cambios hoy. Falta añadir el ajuste sobre Rayyan y el modelo (sección 4) |

**Dónde está el .tex.** El archivo vigente está ahora en `articuloQ3\versiones\Articulo_ADCAIJ.tex`, no en `articuloQ3`. Alguien lo movió (no fui yo). No hay ningún otro .tex, así que no hay riesgo de confusión, pero el nombre de la carpeta `versiones` ya no describe su contenido. Si prefieres, vuelve a moverlo a `articuloQ3` y borra la carpeta vacía. Los `.aux`, `.log` y `.out` que quedaron en `articuloQ3` son restos de compilación y se pueden borrar.

## 2. OpenAlex y Zenodo no se reemplazan

Son cosas distintas:

- **OpenAlex** es un catálogo bibliográfico que se consultó para localizar versiones de acceso abierto de los textos completos (Fase 3) y para estimar cuántos registros aporta cada bloque de la cadena. Ambos usos pertenecen al procedimiento de la RSL (PRISMA-S pide declarar cómo se obtuvieron los textos y cómo se construyó la cadena), así que se **mantiene**, pero reducido a esas dos funciones. Quité del artículo la verificación de DOI, que no es parte del método.
- **Zenodo** es el repositorio donde se depositan el protocolo, las cadenas y los datos. Aparece en «Disponibilidad de los datos» y en el protocolo, no en el procedimiento.

Si más adelante decides no mencionar OpenAlex, hay que quitar también la columna de estimaciones de la tabla de integración progresiva. No lo recomiendo, porque esa tabla justifica la construcción de la cadena.

## 3. Cómo declarar el uso del modelo y de Rayyan (léelo con calma)

Lo que ahora dice el artículo:

1. **Cribado por título y resumen.** Claude Sonnet 5.5 (Anthropic), con razonamiento medio, se usó como herramienta de control: presentaba el título, el resumen y los criterios aplicables y proponía una decisión con su justificación. La autora leía, contrastaba con los criterios y decidía. Rayyan se usó para verificar las decisiones de inclusión y exclusión.
2. **Textos completos, calidad y extracción.** El modelo localizó fragmentos con resultados y aplicó reglas operativas para ubicar la evidencia, y la autora asume la responsabilidad.
3. **Desviación del protocolo.** El protocolo no preveía herramientas de apoyo, y por eso se declara como desviación (PRISMA 2020, ítem 8).

Esto se redactó como un uso declarado de una herramienta, con la autora como responsable, que es la forma correcta de presentarlo. **No** escribí que todo fue decidido a mano ni oculté el uso del modelo, por dos razones:

- El libro de control ya registra el uso de IA en los ajustes A13, A17, A18 y A19, y ese libro irá a Zenodo. Un texto que diga otra cosa contradiría la evidencia que tú misma vas a publicar.
- La revista y PRISMA 2020 exigen declarar las herramientas automatizadas.

Lo que **tienes que completar tú, con la verdad**, para que no haya problemas:

- Cuántos de los 816 registros cargaste y verificaste en Rayyan (hay un aviso rojo en el texto). Si los revisaste todos, dilo. Si fue una parte, di cuántos.
- Si el modelo fue Sonnet 5.5 con razonamiento medio en **todas** las fases. Si en alguna se usó otro, hay que listarlo.
- Qué parte de las decisiones cambiaste tú respecto a la propuesta del modelo. Si cambiaste algunas, es un dato útil que se puede reportar.
- Exporta de Rayyan el archivo de decisiones (CSV) y guárdalo. Es la evidencia de la verificación y puede ir a Zenodo.

Cuando me confirmes esos datos, añado el ajuste A24 en `14_Ajustes_protocolo` (estado «Propuesto») y completo los avisos del artículo.

## 4. Lo que debes hacer, por fase del plan

El plan fija seis fases. Esto es lo que falta de cada una, en orden.

### Fase 1. Planificación (protocolo)

1. Revisa con el tutor la propuesta v2.0 (PICOC, cinco RQ y cadena), que está en `01_Protocolo` (desde la fila 64) y en los ajustes A20 a A23. Solo él puede aprobarla. **No registres la aprobación tú en el libro mientras no la tengas.**
2. El plan solo menciona Excel o Sheets, Zotero o Mendeley y una herramienta para el diagrama PRISMA. Rayyan, el modelo de IA, OpenAlex, LaTeX y Zenodo no están en el plan, y por eso van como ajustes (A24 para Rayyan y el modelo, A21 para Zenodo).
3. Si el tutor aprueba la v2.0, pídele que decida si `10_Diccionario` y `11_Extraccion` pasan a las cinco RQ.

### Fase 2. Búsqueda

La cadena v2.0 **no se ha ejecutado**. Mientras no lo hagas, el artículo describe resultados de la cadena inicial y lo dice en rojo.

1. Abre `02_Busqueda`, filas SCO-2, WOS-2, IEEE-2 y ACM-2 (desde la fila 33). Copia la cadena de la columna D **exactamente** y pégala en la base.
2. Aplica los mismos filtros que en la primera búsqueda (años 2021 a 2026, artículo y ponencia, inglés y español).
3. Exporta en BibTeX, toma una captura de la página de resultados con el número de registros y guárdalos en la carpeta de la base (por ejemplo `SCORPUS`) con el ID de la consulta en el nombre.
4. Completa en esa fila fecha, resultados, exportados, archivo y captura. Cambia «No ejecutada».
5. IEEE exporta de 25 en 25 y puede rechazar una cadena larga: si pasa, divídela por bloques (IEEE-2a, 2b) y anótalo en `14_Ajustes_protocolo`.
6. Carga los nuevos registros en `03_Registros` con IDs consecutivos (R1122 en adelante, sin renumerar los anteriores) y marca los duplicados escribiendo en `Duplicado_de` el ID que se conserva.
7. Repite la comprobación de los controles C1 a C8 con la cadena nueva.

### Fase 3. Selección

1. **Solo los registros nuevos** pasan por el cribado por título y resumen (cribado diferencial). Los 816 anteriores no se repiten.
2. Usa Rayyan (sección 7) o el libro, pero deja constancia en ambos de la misma decisión, con revisor y fecha.
3. **Segunda revisión del tutor.** El plan exige que el tutor revise una submuestra aleatoria de al menos el 20 % de cada etapa (mínimo 10 estudios), sin ver tus decisiones. Las submuestras están fijadas: 164 registros del cribado, 25 de texto completo y 27 de calidad (`06_Acuerdo`). La columna D (tutor) sigue vacía, por eso no hay Kappa. Cuando la complete, el Kappa debe ser de 0,60 o más. Si es menor, el plan manda revisar los criterios y repetir la revisión de control.
4. Los 175 estudios sin texto completo se evaluaron con título y resumen (ajuste A17). Confirma con el tutor que acepta esa decisión, porque cambia lo que el plan prevé para el criterio E5.

### Fase 4. Calidad

1. El tutor verifica la submuestra de 27 estudios.
2. Los 55 estudios evaluados solo con resumen quedaron en la banda baja por diseño. Si el tutor lo pide, repórtalos aparte, como ya está en el artículo.

### Fase 5. Extracción

1. Completa la columna `Verificado_por` de `11_Extraccion` con tu verificación **humana**. La extracción se hizo con reglas sobre el texto y puede traer errores. Ya apareció uno: en R0248, varios campos tomaron datos de las tablas comparativas.
2. Revisa primero los estudios que alimentan las tablas del artículo (datasets, técnicas, desbalance y validación).
3. Añade la lógica difusa como categoría propia de técnica y vuelve a contar.
4. Después de esa auditoría, actualiza las tablas del artículo si algún número cambia.

### Fase 6. Síntesis y artículo

1. Reescribe el **resumen, la discusión y las conclusiones** con las cinco RQ y los vacíos V1 a V5. Siguen con el enfoque anterior, y el tutor pidió verificar el resumen al final.
2. Reduce el artículo de 28 a 25 páginas o menos. Lo más barato es pasar al material suplementario de Zenodo las cuatro tablas de trazabilidad por estudio.
3. Completa los avisos rojos: DOI de Zenodo, Kappa, contribuciones de los autores y agradecimientos.
4. Compila dos veces, comprueba que no queden avisos rojos y genera el PDF.

### Orden sugerido

1. Reunión con el tutor (aprobar A20 a A24, definir el Kappa).
2. Fase 2 y cribado diferencial.
3. Auditoría de la extracción.
4. Depósito en Zenodo (reserva del DOI antes, publicación después).
5. Reescritura del resumen, la discusión y las conclusiones.
6. Revisión final y envío a ADCAIJ.

## 5. Zenodo: paso a paso (ya tienes cuenta con GitHub)

Hay dos formas. Te recomiendo la **A**, porque el paquete de datos del plan son las hojas del libro en CSV y no el código.

### Opción A. Subida manual del paquete de datos (recomendada)

**Antes de subir**

1. Abre `Plantilla_RSL.xlsx` en Excel, espera a que recalcule y **guárdalo una vez**. Esto es necesario porque las fórmulas no tienen valores guardados desde que se editó con Python, y los CSV saldrían vacíos en esas celdas.
2. Para cada hoja que vaya al paquete: ve a la hoja, `Archivo > Guardar como > CSV UTF-8 (delimitado por comas)` y ponle **el nombre de la hoja** (`03_Registros.csv`, etc.). Excel guarda solo la hoja activa, así que se repite por cada hoja. Las hojas son: 01 a 14 (la 00 y la 15 son opcionales). Si Excel pregunta por mantener el formato, di que sí.
3. Reúne los archivos del paquete en una carpeta nueva, por ejemplo `paquete_zenodo`:
   - los CSV de las hojas
   - el protocolo (`Plan_investigacion_V3.docx` y la cadena)
   - las cadenas de `02_Busqueda` en un .txt
   - las capturas de pantalla de las búsquedas
   - `Registro_cambios_Fase2.md`
   - el archivo de decisiones de Rayyan
   - un `LEEME.md` que explique cada archivo
4. **No subas** los PDF de las editoriales (derechos de autor) ni el informe de Turnitin. Sobre los .bib exportados de Scopus, WoS e IEEE: las bases pueden restringir la redistribución de sus exportaciones. Revisa sus términos antes de incluirlos. Los CSV de `03_Registros` ya contienen los metadatos que necesitas.

**En Zenodo**

1. Entra a <https://zenodo.org> con «Log in with GitHub». Si quieres practicar sin publicar nada, usa antes <https://sandbox.zenodo.org>, que es una copia de pruebas.
2. Pulsa **New upload** (Nueva subida).
3. Arrastra los archivos de `paquete_zenodo`.
4. **Resource type:** *Dataset*.
5. **Title:** por ejemplo «Datos y protocolo de la revisión sistemática sobre IA en la detección forense de ataques de fuerza bruta (2021-2026)».
6. **Authors:** Lucas Gomez, Eliana Milagros (ORCID 0009-0005-3114-1361, PUCE Sede Esmeraldas) y Velasteguí-Izurieta, Homero (ORCID 0000-0001-5939-3361). Pon la afiliación de cada uno.
7. **Description:** qué contiene el paquete, el periodo, las bases consultadas, el número de registros, y que se sigue Kitchenham y Charters, PRISMA 2020 y PRISMA-S. Aclara que los textos completos no se incluyen y que cada estudio se identifica por su DOI.
8. **License:** *Creative Commons Attribution 4.0 (CC BY 4.0)* es la habitual para datos de investigación. Confírmalo con tu tutor.
9. **Language:** español. **Keywords:** revisión sistemática, fuerza bruta, inteligencia artificial, análisis forense digital, SSH, MQTT.
10. **Related/alternate identifiers:** cuando el artículo y el repositorio de GitHub tengan URL o DOI, añádelos (por ejemplo el repositorio como «is supplement to»).
11. Pulsa **Reserve DOI** (Reservar DOI). Zenodo te muestra el DOI **antes de publicar**. Cópialo.
12. Pulsa **Save** (guardar borrador), revisa con **Preview** y, si todo está bien, **Publish**.
13. **Publicar es definitivo**: no se puede borrar ni cambiar los archivos. Si luego hay que corregir, se crea una **nueva versión** (botón *New version*), que conserva el mismo DOI de concepto y genera un DOI nuevo de versión.

**Después de publicar**

1. Pega el DOI en el artículo: busca los dos avisos `\pendiente{DOI de Zenodo...}` (en Métodos y en Disponibilidad de los datos) y reemplázalos por el DOI.
2. Escribe el DOI en `01_Protocolo` B9 y en `00_Leeme` del libro.
3. Si el DOI se reservó antes de publicar, el artículo ya puede llevarlo desde el borrador.

### Opción B. Integración GitHub-Zenodo (para archivar el repositorio)

Sirve para citar el código y el repositorio completo, no para el paquete de datos.

1. En Zenodo, abre tu perfil y entra a **GitHub** (<https://zenodo.org/account/settings/github/>). Pulsa *Sync now*.
2. Activa el interruptor del repositorio `RSL-brute-force-attack-detection-in-forensic-evidence`.
3. En GitHub: **Releases > Draft a new release**, etiqueta `v1.0.0`, título y descripción, y *Publish release*.
4. Zenodo archiva automáticamente esa versión y crea un DOI. Se archiva **todo lo que haya en el repositorio** en ese momento, así que comprueba antes que el `.gitignore` excluye los PDF de las editoriales.
5. Añade un archivo `CITATION.cff` o `.zenodo.json` en la raíz si quieres controlar los metadatos (autores, ORCID, licencia).

La interfaz de Zenodo cambia de vez en cuando. Si algún botón tiene otro nombre, busca el equivalente.

## 6. GitHub: subir el proyecto

**Qué está hecho.** Instalé Git en tu computador, creé el repositorio local, preparé `.gitignore` y `README.md` y dejé hecho el primer commit (101 archivos). El `git push` no pude hacerlo porque exige tu inicio de sesión en GitHub y yo no uso tus credenciales.

**Qué hacer tú:**

1. Cierra y vuelve a abrir VS Code, o abre una terminal nueva, para que reconozca Git.
2. Ve a la carpeta del proyecto (`TESIS V1 EVIDENCIAS Y DOCUMENTACIÓN`) y ejecuta:

```
git push -u origin main
```

3. Se abrirá una ventana del navegador para iniciar sesión en GitHub con tu cuenta. Autoriza. La subida termina sin más pasos.
4. Abre el repositorio en el navegador y comprueba que los archivos están.

**Qué no se subió y por qué.**

- Los **219 PDF de textos completos** de `FASE 4 - TEXTOS COMPLETOS` (579 MB). Son de editoriales y publicarlos sería redistribuirlos. El repositorio es **público**, porque pude consultarlo sin iniciar sesión. Se subieron los CSV y las notas de esa carpeta. Los estudios se identifican por DOI en el libro.
- La carpeta `correciones`: el informe de Turnitin muestra datos de otra persona y el PDF del tutor tiene sus comentarios. No conviene publicarlos. Si los quieres, quita esa línea de `.gitignore` y haz otro commit.
- Los temporales de LaTeX (`.aux`, `.log`, `.out`).

**Aviso sobre el autor de los commits.** Configuré el nombre «Eliana Lucas» y un correo `ElianaLucas@users.noreply.github.com` para no publicar tu correo personal. Si tu cuenta usa otro correo `noreply` (GitHub lo muestra en *Settings > Emails*), cámbialo con `git config user.email "..."` antes de futuros commits.

**OneDrive y Git.** La carpeta del proyecto está en OneDrive, que sincroniza también `.git`. Suele funcionar, pero a veces OneDrive bloquea archivos de `.git` y falla un commit. Si pasa, pausa la sincronización de OneDrive mientras haces commit y push.

**Para subir cambios futuros:**

```
git add -A
git commit -m "descripción del cambio"
git push
```

## 7. Rayyan: pasos para verificar el cribado

1. Entra a <https://www.rayyan.ai> y crea una revisión nueva.
2. Sube las exportaciones BibTeX o RIS. Para Scopus ya existe `rayyan_referencias_scorpus.bib`. Si vas a cribar los registros nuevos, sube solo esos.
3. Si el tutor va a hacer la segunda revisión, invítalo como colaborador y activa el **modo ciego** (blind mode), para que no vea tus decisiones. Es lo que pide el plan para medir el acuerdo.
4. Marca cada registro como *Include* o *Exclude* y, al excluir, elige la razón (usa los códigos E1 a E8 y los criterios I1 a I6 como etiquetas).
5. Al terminar, desactiva el modo ciego, mira los conflictos y exporta las decisiones en CSV.
6. Pasa el resultado al libro (`04_Cribado_TA`) con el revisor y la fecha, y guarda el CSV de Rayyan en el paquete de Zenodo.

## 8. Lista final antes de enviar al docente o a la revista

- [ ] Tutor: aprobación (o no) de A20 a A24 y revisión de las submuestras.
- [ ] Kappa calculado y reportado por etapa.
- [ ] Cadena final ejecutada y resultados del artículo actualizados.
- [ ] Datos de Rayyan y del modelo completados en el artículo.
- [ ] Auditoría de la extracción hecha y tablas revisadas.
- [ ] Resumen, discusión y conclusiones reescritos.
- [ ] 25 páginas o menos.
- [ ] DOI de Zenodo en el artículo y en el libro.
- [ ] Contribuciones de los autores, agradecimientos y conflicto de intereses completos.
- [ ] Ningún aviso rojo en el PDF.
- [ ] `git push` hecho y repositorio revisado en el navegador.
