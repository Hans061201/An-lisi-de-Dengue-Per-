# Metodología: Dengue y clima en el Perú (2017-2026)

Datos descargados entre el 23 y el 24 de diciembre de 2026. Las cifras de 2026 son provisionales, con corte en la semana epidemiológica (SE) 49.

## 1. Fuentes

| Fuente | Uso | Enlace |
|---|---|---|
| Vigilancia epidemiológica de dengue, CDC-MINSA (CSV 2000-2025, 1 065 274 registros) | Casos 2017-2025 | https://www.datosabiertos.gob.pe/dataset/vigilancia-epidemiol%C3%B3gica-de-dengue |
| Sala de situación SE19-2026 | Casos de las semanas 1-15 | https://www.dge.gob.pe/portal/docs/vigilancia/sala/2026/SE19/dengue.pdf |
| Sala de situación SE34-2026 | Casos de las semanas 16-34 | https://www.dge.gob.pe/portal/docs/vigilancia/sala/2026/SE34/dengue.pdf |
| Sala de situación SE49-2026 | Casos de las semanas 35-49, totales oficiales y defunciones | https://www.dge.gob.pe/portal/docs/vigilancia/sala/2026/SE49/dengue.pdf |
| ERA5, vía Open-Meteo | Clima diario 2017-2026 | https://archive-api.open-meteo.com/v1/archive |
| Geocodificador de Open-Meteo | Coordenadas de las ciudades | https://geocoding-api.open-meteo.com/v1/search |
| NASA POWER | Solo contraste del clima | https://power.larc.nasa.gov/ |
| D.S. N.° 021-2026-SA (El Peruano, 13/12/2026) | Contexto | https://busquedas.elperuano.pe/dispositivo/EX/2583230-2 |
| Alerta Epidemiológica AE-CDC-006-2024 | Procedimiento de clasificación de defunciones | https://cdn.www.gob.pe/uploads/document/file/6114556/4752905-ae-cdcn-006-2024-epidemia-de-dengue-en-el-peru.pdf |
| Boletín epidemiológico SE18-2026, DIRIS Lima Centro | Control de fechas de las semanas | https://cdn.www.gob.pe/uploads/document/file/9978635/7636617-boletin-epidemiologico-se-18-2026.pdf |
| Comunicado Oficial ENFEN N.° 22-2026 | Contexto | https://www.gob.pe/institucion/imarpe/noticias/1488068-comunicado-oficial-enfen-n-22-2026 |

## 2. Definiciones

- **Semana epidemiológica (SE):** semana de domingo a sábado. La SE 1 de 2026 empieza el 4 de enero y la SE 49 termina el 12 de diciembre (cálculo propio, ver controles).
- **Caso:** caso notificado, confirmado o probable. En 2026 las tablas no separan ambos tipos.
- **Defunción relacionada a dengue:** categoría del SE49 para las defunciones ya vinculadas al dengue (222).
- **Defunción en investigación:** categoría del SE49 para las defunciones aún sin clasificación final (49). Según la alerta AE-CDC-006-2024, toda defunción se notifica en 24 horas y su reclasificación final debe hacerse dentro de los 5 días.
- **Sustento de estas dos categorías:** el SE49 no las define y no se encontró una definición literal en los documentos consultados. No se pudo acceder a la NTS N.° 125-MINSA/2016, que contiene las definiciones de caso. La descripción es una interpretación.
- **Letalidad (%):** defunciones / casos x 100. El CDC publica 0,16 % para 2026 (SE49, página 19), que corresponde a 271 / 170 988 e incluye las defunciones en investigación. Solo con las relacionadas sería 0,13 % (cálculo propio).
- **Defunciones por departamento:** se asignan según el lugar probable de infección, no el de fallecimiento.

## 3. Procedimiento

### Casos 2017-2025
1. Cada fila del CSV oficial se cuenta como un caso notificado (confirmado o probable).
2. Se agrupan por semana y departamento (`casos_semana.csv`) y por semana, distrito, sexo, grupo de edad, gravedad y tipo de diagnóstico (`casos_detalle_2017_2025.csv`).
3. Año y semana se convierten en la fecha de inicio de la semana (domingo a sábado).
4. Se repara la "Ñ" dañada en origen.
5. No se eliminan filas repetidas (no hay ID de paciente) ni 14 edades mayores de 110 años.

En 2017-2025, una semana sin fila para un departamento significa que el CSV no registra casos.

### Casos y defunciones 2026
1. Las tablas se transcribieron leyendo las páginas de los PDF como imagen.
2. Las tablas semanales transcritas están en `fuentes/`. Las defunciones y los totales nacionales están escritos en `scripts/construir.py`.
3. Cada fila de `casos_semana.csv` indica su informe de origen y su estado.
4. Defunciones por edad y sexo (agregado el 26/12/2026): se transcribieron de la página 20 del SE49 a `defunciones_2026_edad.csv` y `defunciones_2026_sexo.csv`. Son dos archivos porque el informe publica edad y sexo por separado, sin cruzarlos. Los grupos usan las mismas etiquetas que `casos_detalle_2017_2025.csv`.

### Clima
1. Se eligió una ciudad en 17 departamentos, en general la del distrito con más casos en 2017-2025. En La Libertad se usó Trujillo, aunque La Esperanza tiene más.
2. Los datos diarios pasan a semanales: promedio de temperatura y humedad, suma de lluvia. Solo se incluyen semanas completas.
3. No tienen clima: Apurímac, Arequipa, Ayacucho, Huancavelica, Moquegua, Pasco, Puno y Tacna.

## 4. Controles

| Control | Resultado |
|---|---|
| CSV frente a informe SE49, por año y departamento (2020-2025) | Coinciden, salvo Cajamarca 2025 (6305 y 6304) |
| Total nacional 2017-2019, CSV frente a SE49 (página 19) | Coincide: 68 290, 4698 y 15 287 |
| Fechas de las semanas frente al boletín SE18-2026 | Coincide: del 3 al 9 de mayo de 2026 |
| Filas y columnas de las tablas semanales de SE19, SE34 y SE49 | Todas suman el total publicado |
| Defunciones 2026 por departamento y por mes | Ambas suman 222 relacionadas y 49 en investigación |
| Defunciones 2026 por edad y por sexo | Ambas suman 222 y 49; los porcentajes recalculados coinciden con los publicados (páginas 20 y 21) |
| NASA POWER frente a ERA5 (2022-2026) | Difieren mucho en selva y valles; en La Merced, NASA marca unos 11,5 °C menos |

## 5. Limitaciones
- **Totales de 2026:** el oficial es 170 988. La suma semanal da 177 055 porque el CDC corrigió cifras entre informes. Para totales usar `resumen_2026_departamento.csv`.
- La semana 49 está incompleta por retraso de notificación.
- Los casos de 2017-2019 se contrastaron solo a nivel nacional, no por departamento. El informe y el CSV provienen del mismo sistema del CDC, así que no son fuentes independientes.
- Las defunciones por departamento, edad y sexo solo están disponibles para 2026.
- No se puede saber cuántas defunciones hay por edad y sexo a la vez (por ejemplo, mujeres de 60 años o más).
- No se calcula letalidad por edad o sexo: los casos detallados llegan a 2025 y las defunciones son de 2026.
- Una ciudad no representa el clima de todo su departamento. ERA5 es un reanálisis, no una medición de estación.
- Correlación no es causa. El decreto respalda una asociación con El Niño, no mide cuántos casos se deben a él.

## 6. Reproducir
`python -I -X utf8 scripts/construir.py` rehace `datos/` desde `fuentes/` y se detiene si un control falla. Las descargas y el contraste con NASA no están automatizados en el proyecto.
