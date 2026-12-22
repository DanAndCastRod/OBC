# Bitácora del proyecto OBC

Registro cronológico de decisiones, hallazgos y acciones sobre el repositorio.
Las entradas más recientes van arriba.

---

## 2026-12-21 — Refuerzo bibliográfico metodológico, rediseño narrativo/visual de la presentación y guía maestra de sustentación

- **Bibliografía metodológica primaria (PDF-First Validation, 44/44 = 100% coincidencia)**:
  - Descargados y verificados visualmente en `data/papers_nuevos/` los tres artículos fundacionales de los métodos estadísticos y de calibración empleados en los Capítulos 6 y 7: `Demsar_2006_StatisticalComparisons.pdf` (`@Demsar2006`), `Dolan_More_2002_PerformanceProfiles.pdf` (`@DolanMore2002`) y `Akiba_2019_Optuna.pdf` (`@Akiba2019`).
  - Integrados en `tesis/referencias_coproductos.bib`, citados en `tesis/tesis_coproductos.md` (`§6.11`, `§7.5`, `§7.6`), validados con reporte `documentacion/reportes/validacion_bibliografica_2026-12-21.md` y recompilados `tesis/tesis_coproductos.pdf`, `output/tesis_coproductos.pdf` y `tesis/tesis_coproductos.docx` (`0 overfull \vbox`, `0` referencias indefinidas).
- **Auditoría visual, corrección estética y storytelling de `docs/presentacion/sustentacion_coproductos.html`**:
  - Corregida especificidad CSS en `.title` (portada y cierre centrados), eliminadas colisiones `.takeaway` vs. `.footer` mediante flujo flex vertical consistente, añadido `minmax(0, 1fr)` / `min-width: 0` en grillas para evitar desbordes horizontales de Chart.js, restringido `@media screen and (max-width:900px)` para no colapsar columnas en impresión PDF, corregido `this.getLabelForValue(val)` en el eje X de `algoDynamicsChart` y completada la penalización por demanda insatisfecha en la F.O. de Lámina 8 y pasos reales del decodificador en Lámina 10.
  - Reestructurado el **Acto III (`Láminas 12–20`)** en arco causal monotónico: diseño (`12`) → bloqueo y diagnóstico formal v1 (`13–14`) → anatomía, `cProfile` (81% CPU), Dolan-Moré y Pareto v1 (`15–17`) → **giro estructural entre regímenes con `regimes_comparison.png` (`18`)** → **clímax confirmatorio v2 con `nemenyi_cd.png` y `anytime_curves_v2.png` (`19`)** → sensibilidad v1 + multi-instancia v2 (`20`).
  - Regenerado `docs/presentacion/sustentacion_coproductos_backup.pdf` (**35 páginas exactas 16:9**, sin páginas en blanco ni errores JS) y actualizado `docs/presentacion/README_DIA_D.md`.
- **Guía maestra de comprensión y defensa (`documentacion/GUIA_COMPRENSION_Y_SUSTENTACION.md`)**:
  - Creado documento pedagógico integral con el modelo mental del problema, lectura intuitiva y formal del MILP estocástico de 2 etapas, arquitectura `(y, q)` + decodificador FIFO vectorizado, interpretación económica v1 vs. v2, explicación del aparato estadístico MIOE y banco de preguntas duras del jurado con respuestas blindadas.

## 2026-12-18 (noche) — Auditoría visual del PDF, rediseño de Lista de Figuras/Tablas y regeneración de figuras

- **Índice de Figuras y Tablas (`tesis/header_mermaid.tex`, `tesis/short-captions.lua`, `tesis/tesis_coproductos.md`)**:
  - Completados y estandarizados los **29 `short-caption`** (una sola línea por entrada, sin punto final y 100% en español, incluyendo Figuras 9, 10, 11 y 16 que carecían de título corto).
  - Configurado `tocloft` (`Figura N.` / `Tabla N.` con ancho alineado) y registradas `Lista de Figuras` y `Lista de Tablas` en el `Índice` general (`\addcontentsline`); extendido `short-captions.lua` + `lofTitle`/`lotTitle` para que el `.docx` también genere la lista corta en español.
- **Jerarquía de captions, escalado y control de flotantes**:
  - Añadido `\usepackage[font=small,labelfont=bf,labelsep=period,skip=6pt]{caption}` para destacar etiquetas en negrita (**`Figura N.`** y **`Tabla N.`**) diferenciadas del cuerpo (`12pt`).
  - Eliminado el tope global `max width=0.75\textwidth` que encogía todas las figuras multipanel; reemplazado por `max width=\textwidth, max height=0.72\textheight` respetando el `width=XX%` individual.
  - Incorporado `placeins` (`\FloatBarrier` automático por capítulo y antes de `Tabla 14` / `§8`) y párrafos de anclaje en `§7.6`, `§7.7`, `§7.8`, `§7.10`, `§7.11` y `§7.13`, eliminando el desborde vertical sobre el folio 45 (`0 overfull \vbox`) y la invasión de figuras de `§7.13` en `§8. Conclusiones`.
- **Corrección y regeneración de figuras (300 DPI, español con tildes, sin títulos incrustados redundantes)**:
  - Reparada **Figura 28** (`convergence_comparison.png`, antes en blanco por nombres de columna antiguos en `generate_practical_figures.py`) con vista dual (fase temprana `0–2,500` y horizonte completo `0–15,000` evaluaciones).
  - Creado `experiments/scripts/generate_conceptual_figures.py` para regenerar **Figura 7** (`fig_neighborhood_operators.png`, sin margen derecho vacío) y **Figura 8** (`fig_exploration_exploitation.png`, corrigiendo el solapamiento `Explotació[DE]`).
  - Regeneradas **Figuras 13–27 y 29** (`plot_tuning_evolution.py`, `plot_v1_figures.py`, `generate_practical_figures.py`, `plot_regimes.py`, `run_statistical_tests.py`, `anytime_curves_v2.png`) eliminando títulos superiores duplicados/en inglés y ajustadas proporciones de columna en Tablas 3, 4, 6, 8, 10 y 12.
- **Unificación del pipeline PDF (`tesis/generar_tesis.py` ↔ `.github/workflows/render-docs.yml`)**:
  - `generar_tesis.py` ahora sincroniza automáticamente `tesis/tesis_coproductos.pdf` y `output/tesis_coproductos.pdf`, añade chequeo de `Overfull \vbox` en `_revisar_log()`, y el workflow de GitHub Actions invoca directamente `generar_tesis.py` para garantizar paridad exacta de tipografía y paginación.

## 2026-12-18 — Auditoría integral pre-cierre, blindaje NP-hard, recompilación y unificación con `main`

- **Auditoría cruzada completa** (`documentacion/reportes/diagnostico_integral_cierre_2026-12-18.md`):
  verificación de código, 257 tests, reproducibilidad exacta (`reproduce.py`,
  `diff = 0.0`), bibliografía (41/41 citas en tesis, 100% coincidencia) y
  consistencia numérica entre CSV/JSON, tesis y presentación.
- **Dimensiones reales del MILP alineadas**: actualizadas Tabla 4 (§5.1), Tabla 6
  (§7.2), §7.12 y Lámina 9 del deck con los conteos exactos de las instancias YAML
  (`4,416`, `10,896`/`16,344` y `57,840` variables; `5,988`, `14,628`/`21,942` y
  `77,376` restricciones).
- **Correcciones en `tesis/tesis_coproductos.md`**:
  - Referencias cruzadas reparadas: `§6.2→§6.6` (§5.4), `tbl:tabla_5d→tbl:tabla_5e`
    (§6.3.2) y `§2.6→§1.4` (§7.4).
  - Cifras v2 unificadas tras re-calibración: `20.2–20.8%` en §8.3/§8.4 (en vez de
    `17–20%`), desglose exacto de `H2-tiempo` (`4.70×` por instancia, `1.63×` en
    Medium, `0.76×` en Large y `0.97×` global), tiempos exactos de CBC (`25.1 s` y
    `159.4 s`) y caption corregido en `anytime_curves_v2.png`.
  - Figura central `regimes_comparison.png` regenerada sin recorte en el pie de
    nota (`plot_regimes.py`) e integrada en §7.5 (`@fig:fig_regimes`).
  - **Blindaje ante evaluador MIOE**: añadida reducción polinomial explícita desde
    CLSP mono-producto con setup fijo en §4.2.1 y justificación contable en COP de
    la función objetivo escalar frente a formulaciones multi-objetivo en §2.4.
- **Presentación e higiene del repo**: alineado `sustentacion_coproductos_backup.pdf`
  en `README_DIA_D.md`, actualizadas Láminas 21–22 con resultados v2, nota
  estratificada dinámica en `run_statistical_tests.py`, eliminados 12 archivos
  temporales versionados (`*.aux`, `*.log`, `*.md.bak`, `test.md`, etc.) y
  recompilados `tesis/tesis_coproductos.pdf`, `tesis/tesis_coproductos.docx` y
  `output/tesis_coproductos.pdf` (Pandoc 3.6.4 + pandoc-crossref v0.3.19 + XeLaTeX).
- **CI en GitHub Actions**: fijado `actions/setup-python@v5` con Python `3.11`
  en `.github/workflows/lint-and-test.yml` y `.github/workflows/ci.yml` para
  evitar incompatibilidad de `numpy==1.26.0` con Python 3.13+ en `ubuntu-latest`.

## 2026-07-22 — Refinamientos post-recalibración y rediseño de la presentación

- **Rediseño de la presentación** (docs/presentacion/): tema "tinta institucional"
  (azul #1E3A5F + carmesí #9B1B30 sobre papel #FAFAF7), storytelling en 4 actos
  con divisorias y títulos de aserción, takeaways por lámina, portada protocolar,
  35 láminas. La paleta Okabe-Ito de series se conserva (identidad con las
  figuras de la tesis).
- **GIFs didácticos regenerados** con script reproducible
  (build_intuition_gifs.py): mismo paisaje de fitness para los 4 algoritmos,
  fases etiquetadas, termómetro SA, vectores DE, lupa GA-SA. <400 KB c/u.
- **Correcciones de datos post-recalibración** (cifras que contradecían v2):
  H3 v2 28–31% (no 21–29%), tiempo H2 métrica oficial 4.7×/instancia (ratio de
  medias ≈1× tras recalibrar GA-SA), contribución "ventaja híbrida GA-SA"
  reformulada a paridad, caption Nemenyi §7.5 (DE 1.77), README reescrito a las
  dos campañas, chart de contexto con datos v2 reales.
- **Revisión multi-agente** (37 refinamientos): QA visual, contenido, experiencia
  de defensa (speaker notes, fragments, export PDF, README día D), ecosistema.

## 2026-07-21 — Comparación justa: 4 MH re-calibradas → paridad

- El re-tuning de SA (2026-07-17) lo dejó como mejor algoritmo, revelando que el
  ranking dependía de la calibración asimétrica. Se creó `tune_mh_v2.py` y se
  re-calibraron **GA, DE y GA-SA** (40 trials TPE c/u) y se re-corrieron sus
  brazos (540/540). Resultado: **las 4 convergen a 4.6–5.9% de gap**; Nemenyi
  DE 1.77 (leve ventaja), GA/SA/GA-SA empatados 2.73–2.77 (CD 0.856). H1
  (20.2–20.8%), H2 (+0.54% ≤2%) y H3 (28.3–31.0%) se sostienen.
- **Hallazgo metodológico central**: elegir el algoritmo pesa menos que
  calibrarlo para el régimen. Params en comparison_v2.yaml (commits hasta
  b173832). Tesis §7.5/§8 y presentación actualizadas con los números justos.
- Trampa: los `--resume` de run_comparison APPENDEAN trazas → deduplicar
  comparison_traces.csv (última corrida por clave) antes del análisis anytime.

## 2026-07-17 — Re-tuning SA, sensibilidad multi-instancia y figuras

- **Sensibilidad multi-instancia** (#18): run_sensitivity.py refactorizado para
  aceptar `base_instances` (lista) con columna base_instance y resume por base.
  Config sensitivity_v2.yaml (3 bases v2 × 3 params × 5 deltas × 5 seeds = 225
  runs, GA-SA con demand_cap). **Confirma el orden de v1**: precios dominan
  (±47% en Z ante ±20%), costos segundo (±27%), variabilidad de demanda
  negligible (±2%) → robustez operativa.
- **Re-tuning de SA para v2** (#15, tune_sa_v2.py): SA pasó de 6.39% a 5.24% de
  gap con params re-calibrados (p_toggle 0.19, p_quantity 0.47, cooling 0.81).
- **Figuras** con paleta Okabe-Ito unificada + figura central de dos regímenes
  (regimes_comparison.png).

---

## 2026-07-14 — Tesis y presentación actualizadas con la campaña v2

**Tesis (`tesis/tesis_coproductos.md`):**
- **§5.5 corregida**: se elimina la afirmación falsa de que CBC no converge en
  large; ahora documenta optimalidad probada en todos los tamaños (con best
  bound) y re-fundamenta las metaheurísticas en tres argumentos verificados
  (anytime, escalabilidad a tamaño industrial, flexibilidad).
- **§6.6**: descripción del decodificador actualizada (caducidad FIFO como
  merma, tope de demanda esperada tipo newsvendor, vectorización ~12x).
- **Cap. 7 reestructurado en dos campañas**: intro de regímenes, §7.1–7.4
  etiquetadas "campaña v1" (con nota de potencia a posteriori), nueva **§7.5
  Campaña Confirmatoria v2** (diseño, tabla de gaps por tamaño, veredictos,
  potencia, figuras nuevas: curvas anytime v2 y diagrama CD de Nemenyi);
  subsecciones 7.5–7.12 renumeradas a 7.6–7.13.
- **Cap. 8**: OE3/OE4 actualizados (39 instancias, dos campañas, ranking
  GA-SA > GA > SA > DE), tabla 10 de veredictos por régimen, contribución
  nueva ("caracterización del régimen de valor"), limitación 2 reescrita
  (dependencia del régimen en vez de "baseline fuerte").
- **Resumen y Abstract** reescritos con el hallazgo de dos regímenes.
- PDF verificado: 61 páginas, 29 imágenes, 0 refs rotas.

**Presentación (`docs/presentacion/sustentacion_coproductos.html`, ahora 33
láminas):** pills de hipótesis por régimen (v1/v2) en la lámina 4; lámina 14
etiquetada v1 con panels actualizados; **nueva lámina 14b** (campaña v2:
diseño, tabla de gaps, Nemenyi, veredictos, anytime); conclusiones y
contribuciones actualizadas (láminas 25–26); títulos 12–14 etiquetados
"Campaña v1". Figura `nemenyi_cd.png` copiada a la carpeta de la presentación.

Pendiente de decisión con la directora: cómo presentar la coexistencia de las
dos campañas ante el comité (la tesis las reporta ambas con honestidad
metodológica; la alternativa de reportar solo v2 perdería el hallazgo del
régimen).

---

## 2026-07-13 — Corrida v2 completa: H1, H2 y H3 SOPORTADAS

Se ejecutó `comparison_v2.yaml` (780 corridas, `--workers 14`). La máquina se
suspendió ~64 h a mitad de la corrida, pero el checkpoint la reanudó y completó
**780/780, 0 errores**. Resultados en `experiments/results_v2/`.

**Resultado principal — las metaheurísticas ahora vencen al baseline:**

| Tamaño | Baseline gap | GA-SA gap | GA | SA | DE |
|---|---|---|---|---|---|
| small | 9.88% | **4.91%** | 5.20% | 5.65% | 7.22% |
| medium | 23.02% | **5.40%** | 5.61% | 6.55% | 7.26% |
| large | 28.55% | **5.81%** | 6.62% | 6.96% | 8.44% |

**Veredictos de hipótesis (v2, unidad = instancia, n=30):**
- **H1 SOPORTADA** para las 4 MH: mejora 17.2–20.1% vs baseline (era 0.6–1.1%,
  no soportada en v1). Potencia 1.000; dz 1.6–1.8. Bastan ~6 instancias para 80%.
- **H2 SOPORTADA**: GA-SA gap −0.44% vs mejor MH individual.
- **H3 SOPORTADA** para las 4 MH: reducción de inventario 21–29% (era 12–17%,
  no soportada). dz 7–11. Bastan ~3 instancias para 80%.
- Ranking: **GA-SA mejor en los 3 estratos** (Friedman p<0.0001) y por Nemenyi
  (rango 1.23, CD 0.856): GA-SA < GA < SA < DE << baseline.

**Encuadre honesto para la tesis:** v2 no "arregla" un modelo que fallaba; las
instancias v1 eran un régimen donde producir a tope era casi óptimo (setup
despreciable, demanda > capacidad). v2 es el régimen operativo donde las
decisiones de setup importan. La conclusión defendible: *el valor de la
optimización depende del régimen; cuando el setup es costoso y hay holgura de
capacidad, las metaheurísticas entregan las mejoras hipotetizadas (17–20% costo,
21–29% inventario), con GA-SA a la cabeza*.

**Correcciones de calidad de datos aplicadas:**
1. **Bug del check de balance (Eq.2) por la perecibilidad**: el decoder ahora
   descarta inventario vencido (fix del Bloque C), pero `check_material_balance`
   asumía `I=I₋₁+p−v` sin merma y marcaba como infactibles todas las soluciones
   con merma (100% small, 0% large). Corregido: el balance real es
   `I=I₋₁+p−v−merma`; se detecta inventario fantasma (I por encima del balance)
   pero se tolera la merma. Verificado: 80/80 soluciones deterministas de
   baseline en medium+large pasan a factibles, y una muestra de **8/8**
   corridas de metaheurísticas marcadas infactibles pasa a factible sin ninguna
   violación remanente. `feasible_pct` de baseline corregido a 100% en el CSV;
   los flags de las MH en el CSV siguen reflejando el check viejo (re-derivarlos
   exige re-correr 240+ corridas) — su factibilidad real es ~100% (mismo
   decoder/check; única violación era el artefacto Eq.2-merma).
2. **Tiempo corrupto por la suspensión**: 16 corridas GA-SA large quedaron con
   `elapsed_seconds` ~230,000 s (y 2 a ~5,500 s) — artefacto de la suspensión,
   no cómputo. Sanitizadas a NaN (umbral 3600 s; legit máximo = 3562 s). El
   tiempo medio de GA-SA pasó de 18,035 s (corrupto) a **97.6 s** (real, la MH
   más rápida). Z/gap/inventario/factibilidad de esas corridas son válidos.
3. `generate_results_tables.py` escribía el reporte a `documentacion/reportes/`
   (ruta fija) y clobbereaba el reporte histórico v1; ahora lo escribe junto a
   las tablas (`output_dir`).

Análisis v2 regenerado: `main/instance/size_results_table.csv`,
`statistical_tests.json`, `time_to_target.csv`, `tesis/figuras/anytime_curves_v2.png`,
`nemenyi_cd.png`. El CSV de trazas (337 MB) y los backups quedan gitignored.

Tests: 257 en verde (nuevos: balance con merma ×3).

---

## 2026-07-10 (noche) — Bloques C y D: decodificador, algoritmos e instancias

**Bloque C — decodificador y algoritmos:**
- **C#10 tope de demanda (`demand_cap`)**: el decoder puede limitar la
  producción de cada forma a la demanda esperada en su ventana de vida útil
  (newsvendor). Impacto medido en small/medium: Z sube (gap vs CBC de 3.4% a
  **0.8%**) y el inventario baja de ~2,970 a **~756** (CBC ~158). Flag apagado
  por defecto (preserva comportamiento histórico).
- **C#12 presupuesto igualado**: `max_evaluations`/`max_seconds` en la clase
  base cortan los 4 algoritmos por presupuesto común; SA encadena **restarts**
  hasta agotarlo (antes terminaba al enfriarse la primera cadena, compitiendo
  con ~14x menos presupuesto que GA).
- **C#13 segunda etapa vectorizada**: la simulación FIFO con caducidad se
  reescribió en NumPy (cubetas por periodo [W,F,T]); **~12x más rápida** en
  large, con test de equivalencia exacto contra la versión de bucles (que se
  conserva como referencia).

**Bloque D — diseño de instancias y experimento:**
- **D#16 economía v2**: setup 50M COP/día, capacidad con holgura (10–12k),
  demanda volátil. Validado con CBC: el óptimo **apaga la línea 1–5 días** y el
  baseline queda **11–28% por debajo** (en v1 quedaba a ~3%). Prueba ácida:
  GA-SA supera al baseline en **+5.2% a +7.6%** en las instancias v2.
- **D#17 set v2** (`data/instances_v2/`, 30 instancias = 10 por tamaño,
  pensadas para ~6 seeds): la unidad estadística pasa de n=9 a n=30. `medium`
  ahora usa 18 periodos (en v1 era idéntica a small). Generador:
  `experiments/scripts/generate_instances_v2.py --validate`.
- **Config `comparison_v2.yaml`**: 780 corridas (vs 1098), presupuesto
  igualado (20k evals), `demand_cap` activo, salidas en `experiments/results_v2/`.
  Smoke end-to-end (2 instancias, budget reducido): las metaheurísticas se
  **diferencian del baseline** (baseline 11.17% vs GA-SA 5.70%), 12/12 corridas,
  0 errores.

**Pendiente de este bloque:** la sensibilidad multi-instancia (#18) requiere
refactorizar el flujo de `run_sensitivity.py` (hoy toma una sola
`base_instance`); no se hizo para no dejarlo a medias. Cambio necesario: aceptar
`base_instances` (lista) y envolver el cuerpo en un bucle por instancia,
etiquetando el CSV con la instancia base.

Tests: 254 en verde (nuevos: tope de demanda ×3, equivalencia de segunda etapa
×3, restarts de SA por presupuesto ×1).

---

## 2026-07-10 (tarde) — Bloque B: valor estadístico de los datos ya corridos

Implementado sin ejecutar ninguna corrida nueva (todo sobre `comparison.csv` y
`comparison_traces.csv` existentes):

- **Análisis anytime** (`experiments/scripts/analyze_traces.py`, nuevo): curvas
  de calidad best-so-far vs tiempo por tamaño (`tesis/figuras/anytime_curves.png`)
  y tabla time-to-target (`experiments/results/time_to_target.csv`). Hallazgos:
  DE alcanza el 99% del mejor Z conocido en ~5–11 s en small/medium; GA-SA es el
  único que alcanza el 99% en el 100% de las corridas large (mediana 231 s); SA
  se estanca en ~93% de la calidad en small/medium (no llega nunca al 99%).
  Convierte el "52.5x el tiempo de CBC" en un argumento anytime defendible.
- **Estadística corregida** (`run_statistical_tests.py`, protocolo v2.2):
  - `effect_size_dz` pareado en H1/H2/H3: la d agrupada usada antes diluía el
    efecto con la varianza entre instancias (H3 pasaba de d≈0.4 "small" a
    dz=0.67–0.95 "medium/large").
  - Ranking **estratificado por tamaño** (Friedman por estrato); el ANOVA/Tukey
    global queda marcado como pseudoreplicación (solo trazabilidad histórica).
  - **Diagrama de diferencia crítica de Nemenyi** (`tesis/figuras/nemenyi_cd.png`):
    rangos GA-SA 1.33 < GA 2.33 < DE 2.67 < SA 3.67, CD=1.563 → GA-SA
    significativamente mejor que SA; el resto sin diferencia significativa.
  - **Potencia a priori** para H1/H3: con n=9 instancias, H1 tenía potencia ≈0
    (efecto observado 0.6–1.1% < umbral 5%) y H3 entre 0.02–0.10; para 80% de
    potencia se necesitarían cientos de instancias. Conclusión honesta para la
    tesis: el diseño no podía detectar los umbrales declarados; reportar
    estimación con IC en lugar de veredicto binario.
- Verificado: los 15 tests de hipótesis del JSON conservan exactamente los
  mismos p-valores/métricas (0 cambios); solo se añaden secciones nuevas.
  Suite completa: 247 tests en verde.

---

## 2026-07-10 — Recomendaciones para mejorar resultados y arranque del Bloque A

**Análisis:** se ejecutó un análisis multi-agente por lentes (medición de gap,
decodificador, estadística, instancias, algoritmos) con verificación contra el
código. Informe completo: `recomendaciones_mejora_resultados.md` (18
recomendaciones en 4 bloques).

**Hallazgo crítico:** `experiments/results/comparison.csv` muestra que
`cbc_exact` terminó las 3 instancias **large en 25–35 s** (límite: 300 s), lo
que sugiere que CBC resolvió a optimalidad — contradice §5.5 de la tesis ("CBC
no logra converger en large"). El CSV no registra el estatus del solver y
`run_comparison.py` fuerza `gap_percent=0.0` para CBC, así que los datos no
permiten distinguirlo. → Ver resolución al final de esta entrada.

**Decisión (Daniel):** proceder con el **Bloque A** — medición honesta del gap:
1. Extraer `best_bound` y `mip_gap` reales de CBC (`SolverResult`).
2. Registrar `solver_status`, `solver_best_bound` y `gap_vs_bound_percent` en el
   CSV de comparación; dejar de forzar `gap_percent=0.0` para cbc_exact.
3. Unificar el criterio del caché de referencia CBC (fresco vs `--resume`).
4. Tabla de resultados desagregada por tamaño de instancia.

**Resolución del hallazgo (ejecutado 2026-07-10):** se corrió cbc_exact en las 3
instancias large con el solver instrumentado. Resultado:

| Instancia | Estatus | Z | Best bound | MIP gap | Tiempo |
|---|---|---|---|---|---|
| large_seed42 | **optimal** | 1,995,008,340 | 1,995,008,340 | 0.0% | 16.8 s |
| large_seed123 | **optimal** | 1,982,131,972 | 1,982,131,972 | 0.0% | 19.3 s |
| large_seed456 | **optimal** | 1,993,154,118 | 1,993,154,118 | 0.0% | 18.1 s |

**CBC resuelve las 3 large a OPTIMALIDAD PROBADA en 17–19 s** (57,840 variables,
no 72,060 como dice la tesis). Consecuencias:
1. §5.5 de la tesis debe corregirse: con las instancias actuales, los métodos
   exactos NO son intratables. Los gaps de 17–19% de las metaheurísticas en
   large son contra el óptimo verdadero.
2. La justificación de las metaheurísticas debe reformularse (p. ej. escalar a
   instancias genuinamente grandes — perfil `industrial` de 52 periodos × 500
   escenarios está definido y sin usar — o replantearla como comparación
   metodológica) y/o rediseñar las instancias (recomendación #16-17 del informe).
3. La comparación por tamaño (nueva `size_results_table.csv`) muestra además la
   disparidad de presupuesto: en large GA tarda ~1,238 s/corrida y SA ~61 s.

**Implementado (Bloque A completo):**
- `SolverResult` ahora expone `best_bound` y calcula `gap` como el MIP gap real
  (0.0 solo con optimalidad probada) — `src/model/solver.py`.
- CSV de comparación con columnas nuevas `gap_vs_bound_percent`,
  `solver_status`, `solver_best_bound`; se eliminó el `gap_percent=0.0` forzado
  para cbc_exact — `experiments/scripts/run_comparison.py`.
- Caché de referencia unificado: la referencia primal solo se toma de corridas
  OPTIMAL (fresco y `--resume` por igual); la cota se acepta de cualquier corrida.
- Nueva tabla `size_results_table.csv` desagregada por tamaño
  (`generate_results_tables.py::generate_size_table`).
- Tests: 247 en verde (nuevo: `test_best_bound_at_optimality`).

---

## 2026-07-09 (tarde) — Perfiles de pollo, despiece, paralelismo y perecibilidad

- **Perecibilidad del decoder corregida**: las capas FIFO ahora caducan según
  `shelf_life`, igual que la restricción Eq.7 del MILP; `check_perishability`
  usa la misma cota. Impacto: inventario del baseline decodificado baja de
  ~34k–50k a ~3k (orden de CBC). Cambia H3 si se re-ejecuta.
- **Módulo de despiece** (`src/planning/`): decisión de despiece de un periodo
  con perfiles de pollo, LP exacto, CLI `despiece_decision.py`. Ver
  `aplicabilidad_despiece.md`.
- **Perfiles de pollo en el pipeline**: `flock_mix` en `InstanceGenerator`
  (liviano 2.0 kg / estándar 2.5 kg / pesado 3.0 kg, mezclables), con round-trip
  YAML. Smoke run: Z escala 276M→782M liviano→pesado; el gap vs CBC baja
  4.79%→3.12%; servicio 46%→66%.
- **Paralelismo** en `run_comparison.py` (`--workers N`): CBC secuencial
  primero (caché de gap), metaheurísticas en ProcessPoolExecutor. Validado 8/8.
- Commit `48389ac` en rama `feat/perfiles-pollo-y-correcciones-tesis`;
  246 tests en verde.

## 2026-07-09 (mañana) — Auditoría, aprobación del anteproyecto y reparación del PDF

- **Formato MIOE**: el anteproyecto de coproductos fue **Aceptado** el
  2026-03-09 (evaluador John Andrés Muñoz Guevara). Registrado en
  `estado_aprobacion_anteproyecto.md`. Discrepancia con la instrucción de la
  directora del 24/06 ("no quedó aprobado", pidió dos versiones) — consulta
  elevada a la directora, respuesta pendiente. Observación técnica del
  evaluador por blindar: justificar NP-hardness del problema específico.
- **Pipeline del PDF de la tesis reparado**: la causa raíz de los captions
  corruptos era que citeproc interpretaba los marcadores `@@SHORT@@` como citas.
  Solución: pandoc-crossref v0.3.19 + filtro `short-captions.lua`, 9 diagramas
  Mermaid pre-renderizados a PNG, Unicode a modo matemático, "Tabla/Lista de"
  en español. PDF verificado: 58 págs, 26/26 figuras, 0 refs rotas.
- **Cifras corregidas**: gap real vs CBC 8.12–13.11% (el "≤2%" del README/
  Resumen confundía H2, que es vs mejor metaheurística). **H2 reclasificada a
  "parcialmente soportada"** (tiempo 52.5x CBC vs umbral 50%).
- Tests: 234/234 en verde tras instalar dependencias faltantes (auditoría de
  junio no había podido ejecutarlos).
