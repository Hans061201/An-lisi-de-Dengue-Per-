# Power BI: estado y guía

**Título:** Dengue y clima en el Perú (2017-2026). *Evolución de los casos y su relación con la temperatura y la lluvia en el contexto de El Niño.*
**Archivo sugerido:** `dengue-clima-peru.pbix`

**Estado al 26/12/2026:** CSV listos y auditados. El usuario aún no ha confirmado la importación ni los totales. Siguiente paso: secciones 1 a 4.

## 1. Importar
- `id_departamento` y `ubigeo` como Texto.
- Decimales de `clima_semana` y `dim_departamento`: Cambiar tipo > Usar configuración regional > Inglés (Estados Unidos).
- No usar "Quitar duplicados".

## 2. Relaciones (1 a varios, dirección única)
- `dim_departamento` -> `casos_semana`, `clima_semana`, `resumen_2026_departamento`, `dim_distrito` por `id_departamento`
- `dim_calendario[fecha]` -> `casos_semana`, `clima_semana`, `casos_detalle_2017_2025` por `fecha_inicio_semana`
- `dim_distrito` -> `casos_detalle_2017_2025` por `ubigeo`
- `defunciones_2026_edad` y `defunciones_2026_sexo`: sin relaciones.
- Marcar `dim_calendario` como tabla de fechas.

## 3. Medidas
```dax
Casos semanales = SUM(casos_semana[casos])

Casos oficiales =
VAR Historico =
    CALCULATE([Casos semanales], KEEPFILTERS(casos_semana[anio] < 2026))
VAR Oficial2026 =
    IF(2026 IN VALUES(dim_calendario[anio_epi]),
       SUM(resumen_2026_departamento[casos_oficial_SE49]))
RETURN Historico + Oficial2026

Defunciones 2026 =
SUM(resumen_2026_departamento[defunciones_relacionadas])
    + SUM(resumen_2026_departamento[defunciones_en_investigacion])

Letalidad 2026 =
DIVIDE([Defunciones 2026], SUM(resumen_2026_departamento[casos_oficial_SE49]))

Temperatura media = AVERAGE(clima_semana[temp_media_c])

Temperatura 8 sem antes =
CALCULATE([Temperatura media], DATEADD(dim_calendario[fecha], -56, DAY))
```
`Casos oficiales`: totales por año y departamento. `Casos semanales`: solo la curva por semana. Las medidas aún no se han probado en Power BI.

## 4. Comprobación (`anio_epi` con `Casos oficiales`)
2023: 256 641 | 2024: 271 531 | 2025: 35 853 | 2026: 170 988

## 5. Páginas
1. **Crisis 2026:** tarjetas (casos; 271 defunciones: 222 relacionadas y 49 en investigación; letalidad 0,16 %), líneas por `semana_epi` con 2023, 2024 y 2026, y barras por departamento.
2. **Clima:** casos frente a temperatura y lluvia con desfase, un departamento a la vez.
3. **Perfil:** edad, sexo, gravedad y distrito (2017-2025), y defunciones 2026 por edad y sexo.

Nota al pie: "Fuente: CDC-MINSA, SE 49-2026. Cifras provisionales; la última semana está incompleta".

Correlación exploratoria (Spearman, 2017-2025, temperatura con 8 semanas de desfase): La Libertad 0,66; Lambayeque 0,62; Piura 0,29. Puede reflejar estacionalidad y no prueba causa.
