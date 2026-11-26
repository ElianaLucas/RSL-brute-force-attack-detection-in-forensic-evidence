# Cambios aplicados tras el cuarto avance (Fase 3)

Documento de trazabilidad de la corrección de `Articulo_ADCAIJ.tex`. Actualizado el 2026-11-26 con la segunda ronda de cambios (secciones 13 a 18). El libro `Plantilla_RSL.xlsx` se actualizó en la segunda ronda (sección 15).

## 1. Observaciones identificadas en el PDF del tutor

Se leyeron las anotaciones de `Lucas_Eliana_cuarto_avance.pdf`. Las que llevan comentario son estas, y las demás (resaltados sin texto) se interpretaron de forma conservadora, como se indica en la sección 12.

| Página | Texto marcado | Comentario del tutor | Atención en el artículo |
|---|---|---|---|
| 1 | Resumen | «Se verificará al finalizar el artículo» | Pendiente a propósito: el resumen se verifica al final |
| 2 | Primera oración de la introducción | «Referencia» | Se respalda con Park et al. (2021) y Luxemburk et al. (2021) |
| 2 | «Los umbrales…, las listas negras y las firmas de sistemas como…» | Las defensas tradicionales como xxxx no detectan bien las variantes lentas, distribuidas o cifradas | Se citan Park (2021), Khedkar (2026, 2026b), Sharma (2024), Bucur (2026), Luxemburk (2021) |
| 2 | «prometen detectar con mayor precisión…» | «comparación» | Se añade la comparación con controles tradicionales con cifras |
| 2 | Estudios por protocolo («…FTP y SSH con LSTM…») | «Describir el estudio» / «¿Qué hicieron?» | Antecedentes desarrollados uno a uno |
| 2 | «Las revisiones previas cubren los IDS…» | «Referencia» | Cada revisión se describe con su fuente |
| 3 | Objetivo | «No se detecta la evidencia forense»; proponer «detección de ataques de fuerza bruta en evidencia forense» | Objetivo reformulado |
| 3 | Vacíos | «Vacíos adicionales»: evidencia digital de entrenamiento (estructura y tipos de logs) y tipos de modelos de IA | Vacíos V3 y V4 |
| 3 | RQ2 | «Lógica difusa. ¿Qué pasa con RL?» | Incluidos en PICOC, RQ2 y cadena |
| 3 | PICOC | «evidencia digital de los servicios de auth en red»; «que detectan ataques de fuerza bruta» | Población e intervención reescritas |
| 4 | Contexto del PICOC | «Evidencia digital forense» | Contexto reescrito |
| 4 | Tabla de ejecución de la búsqueda | «Esto es resultados» | Movida a Resultados (Tabla de ejecución) |

## 2. Cambios en el artículo

- Introducción reorganizada en tres apartados: Antecedentes, Justificación y vacíos, Objetivo y preguntas.
- Se eliminó el párrafo de «contribución triple», que el tutor tachó.
- Nueva tabla de vacíos (V1–V5) con su evidencia y la pregunta que atiende, y nueva tabla de antecedentes con aporte, resultado, limitación y nivel de lectura.
- Metodología: PICOC v2.0, cinco RQ, tabla de variantes terminológicas, tabla de bloques, tabla de integración progresiva, cadena final, adaptación por base y evaluación de la estrategia.
- Resultados: la tabla de ejecución de la búsqueda y los controles C1–C8 pasaron a Resultados, con una advertencia visible de que corresponden a la cadena v1.0.
- Criterio I5 ampliado a modelos de IA difusos y de refuerzo. Referencias RQ6 sustituidas por RQ1–RQ5. Tres referencias nuevas.
- Resumen, palabras clave, discusión y conclusiones no se reescribieron: el tutor pidió verificar el resumen al final.

## 3. Antecedentes ampliados y corregidos

Los datos salen de los textos completos leídos (Alotibi, Kummerow, Park, Engelen) o de los resúmenes (los demás, marcados «Resumen» en la tabla del artículo).

| Estudio | Qué se añadió | Fuente |
|---|---|---|
| Park et al. (2021) | Bitácoras de un enrutador durante un año; más del 90 % accesos no autorizados; 419 IP; pesos 0,01 por ataque, 0,1 por día, origen 1 o 1,1; 10 147 IP bloqueadas en 46 días; 96 % de las IP sin clasificar; sin respuesta en tiempo real; no usa ML | Texto completo, p. 10-14 |
| Alotibi y Alshammari (2023) | Red neuronal densa (ReLU, softmax de 3 salidas), CSE-CIC-IDS2018, partición 60/20/20, exactitud 99,9 %, F1 98,3 %, precisión 100 %, recall 98 %; la comparación usa trabajos de otras tareas; sin línea base clásica | Texto completo, p. 3-5 |
| Kummerow et al. (2024) | Autoencoder con transformers entrenado con 750 000 paquetes benignos; prueba 752 600 normales y 97 400 de ataque; F1 95,36 %; FPR 4,53 %; explicación con Fβ ≈ 70 % frente a ≈ 20 % | Texto completo, p. 10-11 |
| Engelen et al. (2021) | Más del 20 % de las trazas corregidas; Web Brute Force F1 0,77 a 0,95; FTP-Patator y SSH-Patator estables (0,99 o más); exactitud global sin cambio; errores de flujos en CSE-CIC-IDS2018 | Texto completo, p. 5-6 |
| Hynek (2020), Luxemburk (2021), Hancock (2021), Hajjouz (2024), Alolaqi (2025), Otoom (2023) | Método, datos y métricas del resumen | Resumen |
| Khedkar (2026, 2026b), Sharma (2024), Bucur (2026) | Defensas tradicionales: 30,27 % y 30,28 % de detección con reglas por defecto, fallo en FTP-Patator y SSH-Patator, comparación con Fail2Ban | Resumen |

## 4. Verificación de citas e inconsistencias halladas

| Cita | Hallazgo | Corrección |
|---|---|---|
| Alotibi y Alshammari (2023) | La versión revisada por el tutor lo describía con LSTM. El modelo es una red neuronal artificial densa | Corregido |
| Shwaysh et al. (2025) | El recall del 28 % corresponde a CSE-CIC-IDS2018, no a IoT | Corregido antes de este avance |
| Şeker et al. (2026) | No informan un 99 % de exactitud, advierten que la exactitud global oculta clases raras | Corregido antes de este avance |
| Villegas-Ch et al. (2025) | Las precisiones del 92 % y 88 % son de imágenes y de extracción de texto, no de fuerza bruta | Se presenta como evidencia forense general |
| Park et al. (2021) | Es un control sin IA, no un estudio de ML | Se mantiene como control C8 y como antecedente tradicional |
| Hamza y Al-Janabi (2024) | El resumen está mal redactado y repite casi literalmente una frase de Hancock (2021) sobre árboles con dos variables | Se cita solo lo que el resumen dice con claridad. Revisar el texto completo, que no se consiguió |
| Hynek (2020) | Publicado en 2020, antes del periodo de la RSL | Se usa solo como antecedente |
| Abdulganiyu (2023) | Solo se dispuso del resumen breve | Descrito con prudencia |

Verificación mecánica: 52 citas, 52 referencias, sin citas huérfanas ni duplicados, orden alfabético correcto.

## 5. Cambios en la justificación

Antes se justificaba con la importancia general de la ciberseguridad y de la IA. Ahora parte de que quien debe elegir un modelo para investigar un incidente no puede hacerlo con la literatura actual: las métricas más altas proceden de datasets con defectos documentados, las revisiones de IDS no aíslan la clase de fuerza bruta, los controles tradicionales se cuantifican aparte de la IA y la evidencia que consumen los modelos no está caracterizada.

## 6. Vacíos reorganizados y vacío añadido

| Vacío | Descripción | RQ |
|---|---|---|
| V1 | Sin síntesis del desempeño sobre la clase de fuerza bruta; depende de la calidad del dataset | RQ1, RQ4, RQ5 |
| V2 | Sin comparación con controles tradicionales | RQ4 |
| V3 (nuevo) | Evidencia digital de entrenamiento: tipos y estructura de logs y datasets | RQ3 |
| V4 (nuevo) | Tipos de modelos de IA, con lógica difusa y refuerzo | RQ2 |
| V5 | Valor forense de los resultados | RQ5 |

El tutor habló de «un vacío adicional», pero sus comentarios señalan dos (evidencia digital y tipos de IA). Se implementaron los dos.

## 7. Preguntas de investigación

Se pasó de seis a cinco, cada una ligada a un vacío. La RQ3 de la v1.0 se separó: el tratamiento forense pasó a la RQ5 y los criterios DFIR (RQ6) dejaron de ser pregunta para ser producto de la síntesis. Resultados: el apartado de fuentes de evidencia se rotuló «RQ3 y RQ5».

## 8. Cambios en el PICOC

Población: evidencia digital de servicios de autenticación (tráfico, flujos, paquetes, bitácoras). Intervención: se añaden lógica difusa, refuerzo, no supervisado y transformers, con detección de fuerza bruta. Comparación: controles sin IA, con Fail2Ban. Resultado: desempeño sobre la clase de fuerza bruta y trazabilidad. Contexto: evidencia digital forense. Correspondencia con la cadena: P → bloques A y B, I → bloque I, O → bloque O, C → cadena complementaria.

## 9. Construcción y optimización de la cadena

Se midió cada decisión: recuperación local sobre el corpus de la v1.0 (recall frente a los incluidos, precisión), utilidad de cada término, conteos por bloque y por término en OpenAlex (como proxy) y lectura de muestras de registros nuevos. Se descartó el bloque forense como AND (de 271 a 42) y la comparación como AND (168 de 344), y se descartó «recogni*».

## 10. Términos y variantes

Véase la tabla de variantes del artículo. Se añadieron `login attack*`, `failed login*`, `guessing attack*`, `password attack*`, Telnet, RDP, `Internet of Things`, IIoT, `honeypot*`, `pcap`, términos de evidencia, algoritmos adicionales, lógica difusa y refuerzo, y `identif*`. Se retiraron `authentication attack*` (perdía 1 de los 301 del cribado, R0295, excluido después por E7) y `web login` (su efecto no se midió por separado, a revisar).

## 11. Por qué esta cadena

Mantiene la lógica P-I-O, cubre las variantes del ataque, las dos familias que el tutor pidió y la evidencia forense, no impone restricciones innecesarias y recupera 344 registros estimados frente a 271 de la v1.0 (+27 %). Conteos de OpenAlex: 6364 → 1180 → 471 → 344, y 168 con control sin IA. De los registros nuevos que se revisaron, unos 9 son claramente pertinentes y unos 18 plausibles por título.

### Cadenas por base de datos (NO ejecutadas)

Ninguna cadena v2.0 se ha ejecutado en las cuatro bases. Las cadenas siguientes son solo la traducción de sintaxis.

**Scopus (TITLE-ABS-KEY)**

```
TITLE-ABS-KEY(("brute forc*" OR bruteforc* OR "dictionary attack*" OR "password spray*" OR "credential stuffing" OR "password guess*" OR "guessing attack*" OR "password attack*" OR "login attack*" OR "login attempt*" OR "failed login*" OR Patator) AND (SSH OR "secure shell" OR FTP OR "file transfer protocol" OR HTTP* OR "web application*" OR MQTT OR Telnet OR RDP OR IoT OR "Internet of Things" OR IIoT OR "network traffic" OR "network flow*" OR pcap OR honeypot* OR "log analysis" OR "authentication log*" OR "access log*" OR "audit log*" OR "event log*" OR forensic* OR "digital evidence" OR "incident response") AND ("artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network*" OR "supervised learning" OR "unsupervised learning" OR "ensemble learning" OR "random forest" OR "support vector machine*" OR SVM OR XGBoost OR "gradient boosting" OR "decision tree*" OR "logistic regression" OR "naive bayes" OR "k-nearest neighbo*" OR KNN OR "isolation forest" OR LSTM OR GRU OR CNN OR MLP OR "multilayer perceptron" OR autoencoder* OR "graph neural network*" OR transformer* OR "large language model*" OR "reinforcement learning" OR "Q-learning" OR "fuzzy logic" OR "fuzzy inference" OR "neuro-fuzzy" OR ANFIS) AND (detect* OR classif* OR identif*))
```

**Web of Science (TS)**

```
TS=(("brute forc*" OR bruteforc* OR "dictionary attack*" OR "password spray*" OR "credential stuffing" OR "password guess*" OR "guessing attack*" OR "password attack*" OR "login attack*" OR "login attempt*" OR "failed login*" OR Patator) AND (SSH OR "secure shell" OR FTP OR "file transfer protocol" OR HTTP* OR "web application*" OR MQTT OR Telnet OR RDP OR IoT OR "Internet of Things" OR IIoT OR "network traffic" OR "network flow*" OR pcap OR honeypot* OR "log analysis" OR "authentication log*" OR "access log*" OR "audit log*" OR "event log*" OR forensic* OR "digital evidence" OR "incident response") AND ("artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network*" OR "supervised learning" OR "unsupervised learning" OR "ensemble learning" OR "random forest" OR "support vector machine*" OR SVM OR XGBoost OR "gradient boosting" OR "decision tree*" OR "logistic regression" OR "naive bayes" OR "k-nearest neighbo*" OR KNN OR "isolation forest" OR LSTM OR GRU OR CNN OR MLP OR "multilayer perceptron" OR autoencoder* OR "graph neural network*" OR transformer* OR "large language model*" OR "reinforcement learning" OR "Q-learning" OR "fuzzy logic" OR "fuzzy inference" OR "neuro-fuzzy" OR ANFIS) AND (detect* OR classif* OR identif*))
```

**IEEE Xplore (Command Search, singular y plural explícitos)**

```
("All Metadata":"brute force" OR "All Metadata":"brute forcing" OR "All Metadata":bruteforce OR "All Metadata":bruteforcing OR "All Metadata":"dictionary attack" OR "All Metadata":"dictionary attacks" OR "All Metadata":"password spray" OR "All Metadata":"password spraying" OR "All Metadata":"credential stuffing" OR "All Metadata":"password guess" OR "All Metadata":"password guessing" OR "All Metadata":"guessing attack" OR "All Metadata":"guessing attacks" OR "All Metadata":"password attack" OR "All Metadata":"password attacks" OR "All Metadata":"login attack" OR "All Metadata":"login attacks" OR "All Metadata":"login attempt" OR "All Metadata":"login attempts" OR "All Metadata":"failed login" OR "All Metadata":"failed logins" OR "All Metadata":Patator) AND ("All Metadata":SSH OR "All Metadata":"secure shell" OR "All Metadata":FTP OR "All Metadata":"file transfer protocol" OR "All Metadata":HTTP OR "All Metadata":HTTPS OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":MQTT OR "All Metadata":Telnet OR "All Metadata":RDP OR "All Metadata":IoT OR "All Metadata":"Internet of Things" OR "All Metadata":IIoT OR "All Metadata":"network traffic" OR "All Metadata":"network flow" OR "All Metadata":"network flows" OR "All Metadata":pcap OR "All Metadata":honeypot OR "All Metadata":honeypots OR "All Metadata":"log analysis" OR "All Metadata":"authentication log" OR "All Metadata":"authentication logs" OR "All Metadata":"access log" OR "All Metadata":"access logs" OR "All Metadata":"audit log" OR "All Metadata":"audit logs" OR "All Metadata":"event log" OR "All Metadata":"event logs" OR "All Metadata":forensic OR "All Metadata":forensics OR "All Metadata":"digital evidence" OR "All Metadata":"incident response") AND ("All Metadata":"artificial intelligence" OR "All Metadata":"machine learning" OR "All Metadata":"deep learning" OR "All Metadata":"neural network" OR "All Metadata":"neural networks" OR "All Metadata":"supervised learning" OR "All Metadata":"unsupervised learning" OR "All Metadata":"ensemble learning" OR "All Metadata":"random forest" OR "All Metadata":"support vector machine" OR "All Metadata":"support vector machines" OR "All Metadata":SVM OR "All Metadata":XGBoost OR "All Metadata":"gradient boosting" OR "All Metadata":"decision tree" OR "All Metadata":"decision trees" OR "All Metadata":"logistic regression" OR "All Metadata":"naive bayes" OR "All Metadata":"k-nearest neighbor" OR "All Metadata":"k-nearest neighbors" OR "All Metadata":"k-nearest neighbour" OR "All Metadata":"k-nearest neighbours" OR "All Metadata":KNN OR "All Metadata":"isolation forest" OR "All Metadata":LSTM OR "All Metadata":GRU OR "All Metadata":CNN OR "All Metadata":MLP OR "All Metadata":"multilayer perceptron" OR "All Metadata":autoencoder OR "All Metadata":autoencoders OR "All Metadata":"graph neural network" OR "All Metadata":"graph neural networks" OR "All Metadata":transformer OR "All Metadata":transformers OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":"reinforcement learning" OR "All Metadata":"Q-learning" OR "All Metadata":"fuzzy logic" OR "All Metadata":"fuzzy inference" OR "All Metadata":"neuro-fuzzy" OR "All Metadata":ANFIS) AND ("All Metadata":detect OR "All Metadata":detection OR "All Metadata":detecting OR "All Metadata":detected OR "All Metadata":detector OR "All Metadata":classify OR "All Metadata":classification OR "All Metadata":classifier OR "All Metadata":classifying OR "All Metadata":classified OR "All Metadata":identify OR "All Metadata":identification OR "All Metadata":identifying OR "All Metadata":identified)
```

**ACM Digital Library (campo Abstract, formas explícitas)**

```
(Abstract:"brute force" OR Abstract:"brute forcing" OR Abstract:bruteforce OR Abstract:bruteforcing OR Abstract:"dictionary attack" OR Abstract:"dictionary attacks" OR Abstract:"password spray" OR Abstract:"password spraying" OR Abstract:"credential stuffing" OR Abstract:"password guess" OR Abstract:"password guessing" OR Abstract:"guessing attack" OR Abstract:"guessing attacks" OR Abstract:"password attack" OR Abstract:"password attacks" OR Abstract:"login attack" OR Abstract:"login attacks" OR Abstract:"login attempt" OR Abstract:"login attempts" OR Abstract:"failed login" OR Abstract:"failed logins" OR Abstract:Patator) AND (Abstract:SSH OR Abstract:"secure shell" OR Abstract:FTP OR Abstract:"file transfer protocol" OR Abstract:HTTP OR Abstract:HTTPS OR Abstract:"web application" OR Abstract:"web applications" OR Abstract:MQTT OR Abstract:Telnet OR Abstract:RDP OR Abstract:IoT OR Abstract:"Internet of Things" OR Abstract:IIoT OR Abstract:"network traffic" OR Abstract:"network flow" OR Abstract:"network flows" OR Abstract:pcap OR Abstract:honeypot OR Abstract:honeypots OR Abstract:"log analysis" OR Abstract:"authentication log" OR Abstract:"authentication logs" OR Abstract:"access log" OR Abstract:"access logs" OR Abstract:"audit log" OR Abstract:"audit logs" OR Abstract:"event log" OR Abstract:"event logs" OR Abstract:forensic OR Abstract:forensics OR Abstract:"digital evidence" OR Abstract:"incident response") AND (Abstract:"artificial intelligence" OR Abstract:"machine learning" OR Abstract:"deep learning" OR Abstract:"neural network" OR Abstract:"neural networks" OR Abstract:"supervised learning" OR Abstract:"unsupervised learning" OR Abstract:"ensemble learning" OR Abstract:"random forest" OR Abstract:"support vector machine" OR Abstract:"support vector machines" OR Abstract:SVM OR Abstract:XGBoost OR Abstract:"gradient boosting" OR Abstract:"decision tree" OR Abstract:"decision trees" OR Abstract:"logistic regression" OR Abstract:"naive bayes" OR Abstract:"k-nearest neighbor" OR Abstract:"k-nearest neighbors" OR Abstract:"k-nearest neighbour" OR Abstract:"k-nearest neighbours" OR Abstract:KNN OR Abstract:"isolation forest" OR Abstract:LSTM OR Abstract:GRU OR Abstract:CNN OR Abstract:MLP OR Abstract:"multilayer perceptron" OR Abstract:autoencoder OR Abstract:autoencoders OR Abstract:"graph neural network" OR Abstract:"graph neural networks" OR Abstract:transformer OR Abstract:transformers OR Abstract:"large language model" OR Abstract:"large language models" OR Abstract:"reinforcement learning" OR Abstract:"Q-learning" OR Abstract:"fuzzy logic" OR Abstract:"fuzzy inference" OR Abstract:"neuro-fuzzy" OR Abstract:ANFIS) AND (Abstract:detect OR Abstract:detection OR Abstract:detecting OR Abstract:detected OR Abstract:detector OR Abstract:classify OR Abstract:classification OR Abstract:classifier OR Abstract:classifying OR Abstract:classified OR Abstract:identify OR Abstract:identification OR Abstract:identifying OR Abstract:identified)
```

**Complementaria con control sin IA (Scopus)**

```
TITLE-ABS-KEY(("brute forc*" OR bruteforc* OR "dictionary attack*" OR "password spray*" OR "credential stuffing" OR "password guess*" OR "guessing attack*" OR "password attack*" OR "login attack*" OR "login attempt*" OR "failed login*" OR Patator) AND (SSH OR "secure shell" OR FTP OR "file transfer protocol" OR HTTP* OR "web application*" OR MQTT OR Telnet OR RDP OR IoT OR "Internet of Things" OR IIoT OR "network traffic" OR "network flow*" OR pcap OR honeypot* OR "log analysis" OR "authentication log*" OR "access log*" OR "audit log*" OR "event log*" OR forensic* OR "digital evidence" OR "incident response") AND ("artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network*" OR "supervised learning" OR "unsupervised learning" OR "ensemble learning" OR "random forest" OR "support vector machine*" OR SVM OR XGBoost OR "gradient boosting" OR "decision tree*" OR "logistic regression" OR "naive bayes" OR "k-nearest neighbo*" OR KNN OR "isolation forest" OR LSTM OR GRU OR CNN OR MLP OR "multilayer perceptron" OR autoencoder* OR "graph neural network*" OR transformer* OR "large language model*" OR "reinforcement learning" OR "Q-learning" OR "fuzzy logic" OR "fuzzy inference" OR "neuro-fuzzy" OR ANFIS) AND (detect* OR classif* OR identif*) AND ("rule-based" OR "signature-based" OR "threshold-based" OR Snort OR Suricata OR Fail2Ban OR traditional OR conventional OR baseline*))
```

### Tabla de registro para completar al ejecutarlas

| Base | Fecha | Campo | Filtros | Registros | Nuevos frente a v1.0 | Archivo exportado |
|---|---|---|---|---|---|---|
| Scopus | | | | | | |
| Web of Science | | | | | | |
| IEEE Xplore | | | | | | |
| ACM Digital Library | | | | | | |

## 12. Mejoras y pendientes

**Inconsistencia principal.** Los resultados del artículo (1121 registros, 134 estudios) provienen de la cadena v1.0. La v2.0 no se ejecutó, y el artículo lo dice con un aviso visible. Propuesta: ejecutarla, exportar, deduplicar frente a los 1121 y cribar solo los nuevos.

**Limitaciones de la evaluación.** Los conteos de OpenAlex no equivalen a los de las bases, con un 40 % de solapamiento con tu corpus. La reproducción local alcanzó el 95,5 % de los incluidos y no pudo reproducir 439 registros de IEEE.

**Supuestos sobre resaltados sin comentario.** Se interpretó que el tutor pedía mejorar las secciones marcadas (ubicación de la tabla de ejecución, criterios I3 a I6, los apartados de recursos tecnológicos y de calidad). Hay que confirmarlo con él.

**Longitud.** El artículo mide 28 páginas, por encima de las 25 recomendadas. Opciones: pasar a material suplementario las tablas de trazabilidad (cuatro) o condensar el análisis de sensibilidad.

**Ajuste propuesto al protocolo (A20, estado «Propuesto», sin aprobación del tutor).** Reformulación del PICOC, de las RQ y de la cadena (v2.0), tras el cuarto avance. Ya está anotado en `14_Ajustes_protocolo` (sección 15).

**Otros pendientes.** DOI de Zenodo, Kappa del segundo revisor, versión del modelo de IA usado, agradecimientos y contribuciones. El teléfono (+593 99 358 3468) y el volumen (Vol. 1 N. 1) ya están en el artículo. Extraer la lógica difusa como categoría propia. Revisar el texto completo de Hamza y Al-Janabi (2024). La portada del informe de Turnitin muestra el nombre de otra persona, y no se reprodujo.


## 13. Segunda ronda: lo que se pidió y lo que se hizo

| Petición | Qué se hizo |
|---|---|
| Seguir la estructura RSL con las normas de la revista | Se mantiene la estructura RSL del tutor con el formato ADCAIJ (A4, márgenes, Times, secciones numeradas, citas APA 7, referencias alfabéticas en página aparte). La plantilla pide evitar líneas verticales en las tablas, y las tablas del artículo no las llevan. También pide ser parco con las tablas y no duplicar resultados descritos en el texto, y por eso hay 23 tablas que conviene reducir (sección 17) |
| Usar Zenodo y no OSF | El artículo dice que el protocolo, las cadenas y los datos se depositarán en Zenodo, con aviso rojo para el DOI. El libro de control lo registra en `01_Protocolo` B9 y en el ajuste A21 |
| Justificación para investigadores, desarrolladores e informáticos | La justificación se reescribió para esos tres lectores sin perder la idea central: la literatura actual no permite decidir con fundamento (datasets defectuosos, sin separar la clase de fuerza bruta, sin comparación con controles, evidencia no caracterizada) |
| Quitar del .tex lo que no es de una RSL | Se eliminó el lenguaje de historial («versión 1.0», «versión 2.0», «tras la revisión del cuarto avance», «la sexta pregunta pasó a ser…»). El artículo habla de la «cadena inicial del protocolo» y de la «cadena final» |
| Quitar «Elaboración propia» de las tablas | Quitado de las 20 tablas. Se conserva en las 5 figuras, porque la petición se refirió a las tablas |
| Explicar la tabla 4 (Concepto: P, I, O, C) | Sección 14 |
| Explicar OpenAlex | Sección 16, con una frase en el artículo |
| Actualizar `Plantilla_RSL.xlsx` | Sección 15 |
| Actualizar este .md | Hecho |
| PDF para el docente | `Lucas_Eliana_articulo_avance.pdf` (copia compilada del artículo actual) |
| Limpiar los .tex sobrantes | Sección 17 |
| Teléfono y volumen | Teléfono +593 99 358 3468 en el autor de correspondencia. Pie de la primera página: Regular Issue, Vol. 1 N. 1 (2026) |

## 14. Qué significan «P: ataque», «P: servicio»… en la tabla de variantes terminológicas

La tabla de variantes (Tabla 4 en el PDF) tenía una columna «Concepto» con rótulos como «P: ataque». La letra es el componente del marco PICOC al que pertenece el concepto y la palabra es la parte de ese componente que se traduce en términos de búsqueda:

| Letra | Componente PICOC | Qué se busca con él |
|---|---|---|
| P | Población: lo que se estudia, es decir, la evidencia de los servicios atacados | «ataque» (los sinónimos de fuerza bruta), «servicio» (SSH, FTP, HTTP, MQTT), «entorno» (IoT) y «evidencia digital» (tráfico, bitácoras, términos forenses) |
| I | Intervención: lo que se aplica | «IA general» (machine learning, deep learning), «algoritmos» (random forest, LSTM…) y «difusa y refuerzo» (fuzzy logic, reinforcement learning) |
| O | Resultado: lo que se mide | «tarea» (detect, classif, identif). Las métricas no van en la cadena, se extraen del texto |
| C | Comparación: el control sin IA | «control sin IA» (Snort, Suricata, Fail2Ban…). No entra en la cadena principal, solo en la complementaria |

El artículo ahora escribe el rótulo completo («Población: ataque», «Intervención: algoritmos», «Resultado: tarea»…) y la primera columna se llama «Componente PICOC», con una frase en el texto que lo explica. En la tabla del PICOC, los componentes también se escriben completos («Población (P)», «Intervención (I)»…).

## 15. Actualización de `Plantilla_RSL.xlsx`

Antes de escribir se hizo un respaldo en el scratchpad de la sesión y se comprobó que el archivo no había cambiado desde el inicio (hash 529CBED2…). Fórmulas (17 135) y validaciones (29) iguales tras guardar. Detalle completo en la sección 29 de `Registro_cambios_Fase2.md`.

| Hoja | Cambio |
|---|---|
| `01_Protocolo` | B7 (v1.0 ejecutada y v2.0 propuesta), B9 (Zenodo, sin OSF) y un bloque nuevo desde la fila 64 con PICOC v2.0, cinco RQ con su vacío y la equivalencia v1.0 a v2.0. Las definiciones v1.0 de arriba no se tocaron |
| `02_Busqueda` | Desde la fila 33, las cadenas SCO-2, WOS-2, IEEE-2, ACM-2 y COMP-1 marcadas «No ejecutada». Corrección de la nota J14 del control C1 |
| `14_Ajustes_protocolo` | A20 (PICOC, RQ y cadena), A21 (Zenodo), A22 (nota de C1 y aviso de extracción de R0248), A23 (detalle de modelo de R0248). Todos «Propuesto», sin aprobador |
| `11_Extraccion` | Solo el campo Intervencion_detalle de R0248 |

No se cambió: la aprobación del tutor (nunca se registra), `10_Diccionario` ni la numeración de RQ en `11_Extraccion` (siguen en la v1.0 hasta que el tutor decida sobre A20), ni los resultados.

**Hallazgo sobre R0248 (Alotibi y Alshammari).** El error de «LSTM» que el artículo corregía venía del libro: la nota de C1 decía «LSTM + SMOTE» y la fila de extracción decía «LSTM; CNN», tomados de las tablas comparativas del estudio. En la fila de R0248 también parecen arrastrados Tratamiento_desbalance (SMOTE), Datos_nombre_tamano (NSL-KDD y KDD99) e Intervencion_tecnica (Supervisado clásico). No se cambiaron porque las tablas del artículo derivan de esos campos. Como la extracción se hizo con reglas sobre el texto, puede haber casos parecidos en otros estudios, y conviene una auditoría con verificación humana de al menos los estudios que alimentan las tablas principales.

## 16. Qué es OpenAlex y por qué aparece en el trabajo

OpenAlex es un catálogo bibliográfico abierto y gratuito que indexa artículos, autores, revistas y DOI y se consulta por una API. En esta tesis se usó para tres cosas:

1. Localizar versiones de acceso abierto de los textos completos (Fase 3).
2. Verificar DOI.
3. Estimar el efecto de cada bloque de la cadena nueva (tabla de integración progresiva): 6364, 1180, 471 y 344 registros.

No es una de las cuatro bases de la revisión (Scopus, Web of Science, IEEE Xplore y ACM) y no aportó ningún estudio incluido. Por eso los conteos de OpenAlex son una **estimación** y no pueden presentarse como resultados de la búsqueda; el artículo lo dice en el pie de la tabla. Su solapamiento con tu corpus es de alrededor del 40 %, y la cadena sigue sin ejecutarse en las cuatro bases.

Sobre Zenodo: es el repositorio donde se depositarán el protocolo, las cadenas y las hojas del libro exportadas a CSV, tal como anuncia `00_Leeme`. Al depositar, Zenodo asigna el DOI que hoy aparece como pendiente en el artículo. OpenAlex no sustituye ese depósito.

## 17. Archivos .tex: cuáles había, qué hacían y qué se eliminó

Había tres archivos .tex en el proyecto:

| Archivo | Qué era | Decisión |
|---|---|---|
| `articuloQ3\Articulo_ADCAIJ.tex` | El artículo vigente. Es el único que se edita y el que compila a PDF | Se conserva |
| `articuloQ3\versiones\v1_IMRyD.tex` | Copia de la versión anterior (estructura IMRyD) que revisó el tutor y analizó Turnitin. Solo servía de referencia de lo que el tutor comentó | Eliminado. Las observaciones están en `correciones\Lucas_Eliana_cuarto_avance.pdf` y en la sección 1 |
| `articuloQ3\versiones\v2_pre4avance.tex` | Copia de seguridad que hice antes de aplicar el cuarto avance | Eliminado, porque sustituía a un control de versiones que no hay |

Ningún archivo ni configuración hacía referencia a esos dos, así que el artículo compila igual. La carpeta `versiones` quedó vacía pero el sistema no me dejó borrarla: puedes eliminarla tú. Como la carpeta está en OneDrive, el historial de versiones de OneDrive permite recuperar una copia anterior de `Articulo_ADCAIJ.tex` si hiciera falta.

Los demás archivos de `articuloQ3`: `.vscode` (configuración de compilación en VS Code), `ADCAIJ_template` (plantilla y estructura RSL de la revista, no se toca), `correciones` (PDF del tutor y reporte Turnitin), `figuras` (cuatro .svg de la época del .md, que el artículo ya no usa porque sus figuras están hechas en el propio .tex; se pueden borrar si quieres), `Referencias_Articulo_ADCAIJ.bib` (el artículo usa su propia lista de referencias en el .tex y no este .bib, aunque sirve de respaldo para un gestor bibliográfico) y los archivos `.aux`, `.log` y `.out`, que son temporales de la compilación.

**Longitud y tablas.** El artículo tiene 28 páginas y 23 tablas. La plantilla pide ser parco con las tablas, y ADCAIJ recomienda hasta 25 páginas. Las candidatas a pasar al material suplementario de Zenodo son las cuatro tablas de trazabilidad por estudio.

## 18. Pendientes al cierre de esta ronda

- Ejecutar la cadena final en las cuatro bases y completar la tabla de registro de la sección 11.
- DOI de Zenodo del protocolo y de los datos.
- Auditoría de la extracción de `11_Extraccion` con verificación humana (sección 15).
- Kappa de los segundos revisores, nombre y versión del modelo de IA, agradecimientos y contribuciones.
- Reescribir resumen, discusión y conclusiones con las preguntas y vacíos nuevos, y verificar el resumen al final, como pidió el tutor.
- Decidir con el tutor la aprobación de A20 a A23. Nada de eso se registra como aprobado.
