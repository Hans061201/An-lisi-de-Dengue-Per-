# Dengue Perú: casos y clima (Power BI)

## Regla principal: todo dato se corrobora
Pedido expreso del usuario: lo que se extrae debe corresponder con lo que se sustenta.

- Auditar cada dato antes de entregarlo o citarlo: contrastarlo con su fuente original y, si existe, con una segunda fuente.
- Toda cifra lleva fuente, fecha de corte y si es oficial, provisional o cálculo propio.
- Tablas transcritas de PDF: comprobar que las filas y columnas sumen los totales publicados.
- Si dos fuentes no coinciden, mostrar la diferencia. No ajustar ni rellenar valores en silencio.
- Lo que no se pudo verificar se dice como "no verificado". Nunca estimar un valor y presentarlo como dato.
- Correlación no es causa: no atribuir muertes a mala atención ni casos al clima sin evidencia.
- Wikipedia no es fuente válida (indicación del usuario): sirve solo como pista para llegar al documento original. Citar siempre la fuente oficial.

## Fuentes
- Casos 2000-2025: CSV "vigilancia epidemiológica de dengue", datosabiertos.gob.pe.
- Casos y defunciones 2026: salas de situación del CDC-MINSA, `dge.gob.pe/portal/docs/vigilancia/sala/2026/SE<semana>/dengue.pdf`. Cifras provisionales.
- Clima: ERA5 (Open-Meteo) es la principal; NASA POWER queda como contraste.

## Hallazgos de auditoría (2026-12-24)
- El CSV coincide con el informe SE49 por año y departamento (2020-2025), salvo Cajamarca 2025: 6305 en el CSV y 6304 en el PDF.
- No quitar filas repetidas del CSV: no hay ID de paciente y los totales oficiales las incluyen.
- La "Ñ" viene dañada en origen en algunas provincias y distritos. Cruzar siempre por `ubigeo` (texto de 6 dígitos), no por nombre.
- NASA POWER se desvía mucho en selva y valles (La Merced: unos 11,5 °C por debajo de ERA5).
- La última semana de cada informe suele estar incompleta por retraso de notificación.
- 2025 tiene 53 semanas epidemiológicas (domingo a sábado). La semana 1 de 2026 empieza el 2026-01-04.
- 2026 semanal une tres informes: SE19 (semanas 1-15), SE34 (16-34) y SE49 (35-49). El CDC corrige cifras entre informes, por eso la suma semanal da 177 055 y el total oficial es 170 988. Para totales de 2026 usar SIEMPRE `resumen_2026_departamento.csv`; `casos_semana.csv` solo para la tendencia.
- Defunciones: la serie nacional es 2020-2026; por departamento solo hay 2026.
- 14 registros del CSV 2017-2025 tienen edad mayor de 110 años (probable error de origen). Se conservan.
- Verificado en El Peruano (13/12/2026, `informes/DS_021-2026-SA.pdf`): el DS 021-2026-SA declara emergencia sanitaria nacional por 90 días por enfermedades transmisibles (no solo dengue) "en el contexto del Fenómeno El Niño 2026-2027". Cita al CDC: daños "sensibles a las anomalías climáticas y a las altas temperaturas asociadas" a El Niño, con 125 811 casos de dengue (+250,9 % frente a 2025).
- Ese decreto sustenta una asociación y un riesgo, no una medición de cuántos casos causó El Niño, ni atribuye muertes a mala atención.

## Regenerar los datos
`python -I -X utf8 scripts/construir.py` lee `fuentes/`, escribe `datos/` y se detiene si un control no cuadra.

## Para continuar
Leer `POWERBI.md` (estado, relaciones, medidas DAX y siguiente paso) y `METODOLOGIA.md` (procedimiento y límites).
