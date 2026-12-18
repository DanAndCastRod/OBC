# Diagnóstico Integral y Consolidación Pre-Cierre (2026-12-18)

**Proyecto:** Modelo de Optimización para la Planificación de Coproductos con Metaheurísticas en la Industria Avícola  
**Autor:** Daniel Andrés Castañeda Rodríguez  
**Directora:** Ing. Eliana Mirledy Ocampo Toro, PhD.

---

## 1. Estado Global por Fases

| Fase | Alcance | Estado | Evidencia verificada |
|------|---------|:------:|----------------------|
| **Fase 1** | Modelo MILP estocástico de 2 etapas (`src/model/`) | ✅ Completada | Óptimo certificado (`best_bound`) con CBC en las 39 instancias (v1 + v2); reducción formal NP-hard desde CLSP. |
| **Fase 2** | Metaheurísticas GA, SA, DE, GA-SA (`src/metaheuristics/`) | ✅ Completada | Decodificador FIFO con caducidad y tope *newsvendor* vectorizado (~12×), reparación garantizada y presupuesto igualado (`20,000` evals). |
| **Fase 3** | Instancias sintéticas calibradas (`src/instances/`, `data/`) | ✅ Completada | 39 instancias activas (9 en v1 + 30 en v2 con mezcla de perfiles de pollo) + módulo LP diario `src/planning/despiece.py`. |
| **Fase 4** | Campañas experimentales y estadística (`experiments/`) | ✅ Completada | 1,098 corridas diagnósticas (v1) + 780 confirmatorias (v2) + 675 de sensibilidad (450 v1 + 225 multi-instancia v2); protocolo estadístico v2.2. |
| **Fase 5** | Validación, Tesis, Presentación y Repositorio (`tesis/`, `docs/`) | 🟢 Lista para revisión final | `257/257` tests en verde, `reproduce.py` exacto (`diff = 0.0`), tesis PDF/DOCX recompilada sin errores, deck offline de 35 láminas + PDF de respaldo. |

---

## 2. Hallazgos de la Auditoría Profunda y Correcciones Aplicadas

### 2.1. Desfase de Ramas Git
- **Hallazgo:** `main` (`9dec8e7`, 2026-06-09) permanecía congelada en la campaña v1 (con errores superados en §5.5 y captions `@@SHORT@@`), mientras `feat/perfiles-pollo-y-correcciones-tesis` (`ab72fba`, 2026-07-22) acumulaba 19 commits con toda la campaña v2, re-calibración simétrica y rediseño de tesis/presentación. Además, `output/tesis_coproductos.pdf` seguía apuntando al PDF v1 (1.7 MB).
- **Acción:** Unificación local de las correcciones sobre `feat/perfiles-pollo-y-correcciones-tesis`, actualización de `output/tesis_coproductos.pdf` con el PDF v2 recompilado y fusión limpia (*fast-forward*) hacia `main`.

### 2.2. Dimensiones Reales del MILP vs. Tablas del Manuscrito y Presentación
- **Hallazgo:** Las Tablas 4 (§5.1) y 6 (§7.2) de `tesis/tesis_coproductos.md`, la discusión §7.12 y la lámina 9 de `sustentacion_coproductos.html` reportaban dimensiones preliminares del plan inicial (`Small`: $T=6, |\Omega|=10$, `912` vars; `Large`: $T=30$, `72,060` vars), discrepando de los archivos YAML reales (`data/instances/` y `data/instances_v2/`) y de §5.5 (`≈ 58,000` vars).
- **Acción:** Se auditaron programáticamente las instancias reales y el modelo PuLP (`src/model/solver.py`), actualizando Tabla 4, Tabla 6, §7.12 y Lámina 9 con los conteos exactos:
  - **Small (v1 / v2):** 6 formas (5 piezas), $T=12$, $|\Omega|=20$, `4,416` variables y `5,988` restricciones.
  - **Medium (v1 / v2):** 6 formas (5 piezas), $T=12 / 18$, $|\Omega|=50$, `10,896 / 16,344` variables y `14,628 / 21,942` restricciones.
  - **Large (v1 / v2):** 8 formas (6 piezas), $T=24$, $|\Omega|=100$, `57,840` variables y `77,376` restricciones.

### 2.3. Referencias Cruzadas, Cifras Post-Recalibración y Figuras
- **Referencias cruzadas reparadas en `tesis/tesis_coproductos.md`:**
  - `§5.4`: referencia al decodificador corregida de `§6.2` (vecindades) a `§6.6` (decodificador greedy).
  - `§6.3.2`: referencia a hiperparámetros corregida de `[@tbl:tabla_5d]` a `[@tbl:tabla_5e]`.
  - `§7.4`: referencia a hipótesis corregida de `§2.6` (inexistente en tesis, heredada del anteproyecto) a `§1.4`.
- **Unificación de métricas v2 post-recalibración:**
  - Actualización de `17–20%` residuales en §8.3 (#5) y §8.4 (#2) al rango post-recalibración verificado **`20.2–20.8%`** (beneficio) y **`28.3–31.0%`** (inventario).
  - Unificación de `H2-tiempo` entre `statistical_tests.json`, §7.5, Tabla 10 (§8.2) y la presentación: razón media por instancia **`4.70×`** (inflada por Small con `11.7×`), **`1.63×`** en Medium (`39.9 s` vs. `25.1 s`), **`0.76×`** en Large (donde GA-SA es más rápido que CBC: `119.3 s` vs. `159.4 s`) y **`0.97×`** en tiempo medio global (`60.0 s` vs. `62.1 s`).
  - Corrección del pie de figura de `anytime_curves_v2.png` (reflejando que DE lidera en convergencia inicial y calidad media en Medium/Large tras la re-calibración simétrica) y actualización de §7.12 y §8.1 (OE1 validado con CBC en las 39 instancias).
- **Figura central `regimes_comparison.png`:**
  - Se corrigió el recorte del pie de nota en `experiments/scripts/plot_regimes.py`, se regeneró `tesis/figuras/regimes_comparison.png` a 300 dpi y se integró formalmente en §7.5 (`[@fig:fig_regimes]`).
- **Scripts auxiliares y guía de defensa:**
  - `experiments/scripts/run_statistical_tests.py`: nota estratificada dinámica con `n_instances` real (`10` en v2 en vez de `3` fijo) y parámetro `--cd-figure` para evitar sobrescribir `nemenyi_cd.png` de v2 al correr v1.
  - `experiments/scripts/analyze_traces.py`: corrección de colisión en etiquetas finales cuando las 4 curvas convergen al mismo extremo.
  - `docs/presentacion/README_DIA_D.md` y `sustentacion_coproductos.html`: alineación del nombre `sustentacion_coproductos_backup.pdf` y sincronización de Láminas 9, 21 y 22 con la campaña v2.

### 2.4. Blindaje ante Observaciones del Evaluador MIOE
- **Reducción formal NP-hard (§4.2.1):** Se incorporó la reducción polinomial explícita en $O(n_t)$ desde el CLSP mono-producto capacitado con setup fijo (Florian et al., 1980; Bitran & Yanasse, 1982) hacia las Ecuaciones (1)–(8) del modelo propuesto, junto con la caracterización combinatoria multi-producto ($2^{n_t}$ patrones de setup acoplados por $\alpha_p$ sobre $n_p$ coproductos perecederos).
- **Objetivo escalar monetario vs. multi-objetivo (§2.4):** Se fundamentó por qué el beneficio neto esperado en COP agrega de manera contable y sin pesos subjetivos los ingresos, costos de proceso/setup, refrigeración y penalizaciones contractuales, manteniendo NSGA-II/MOEA-D como extensión para criterios inconmensurables (§8.5).

### 2.5. Higiene del Repositorio
- Eliminados del índice Git 12 archivos temporales/respaldo (`*.aux`, `*.lof`, `*.log`, `*.lot`, `*.toc`, `*.txt`, `*.md.bak`, `tesis/test.md`, `mermaid-filter.err`, `_mermaid_wrapper.bat`) y blindados en `.gitignore`.

---

## 3. Verificación Técnica Ejecutada

1. **Suite de pruebas (`pytest -q`):** `257 passed` (0 fallos, 13 módulos de test incluyendo modelo, restricciones, solver CBC, codificación, GA, SA, DE, GA-SA, generador, calibración, baseline y decisión de despiece).
2. **Reproducibilidad (`experiments/scripts/reproduce.py`):** Verificada extremo a extremo con diferencia flotante `0.0000000000` (`Z = 552,277,686.783734` COP).
3. **Compilación documental (`tesis/generar_tesis.py --docx`):** Compilación limpia con Pandoc `3.6.4` + `pandoc-crossref v0.3.19` + `short-captions.lua` + `XeLaTeX` (3 pasadas), sincronizando `tesis/tesis_coproductos.pdf`, `tesis/tesis_coproductos.docx` y `output/tesis_coproductos.pdf`.

---

# Reporte de Validación Bibliográfica
**Fecha:** 2026-12-18

## Métricas
- **Documento principal (`tesis/tesis_coproductos.md` ↔ `tesis/referencias_coproductos.bib`):**
  - Citas en MD: 41
  - Entradas en BIB: 41
  - Coincidencia: 100%
- **Documento histórico de formulación (`anteproyecto/anteproyecto_coproductos.md` ↔ `anteproyecto/referencias_coproductos.bib`):**
  - Citas en MD: 49
  - Entradas en BIB: 51
  - Coincidencia de citas activas: 100% (0 faltantes; 2 entradas históricas no citadas conservadas para no alterar el documento radicado)

## Referencias no usadas
- En `tesis/referencias_coproductos.bib`: Ninguna (0).
- En `anteproyecto/referencias_coproductos.bib`: `Li_2021`, `Suwannarongsri2007` (documento histórico congelado).

## Referencias faltantes
- Ninguna (0 en tesis y 0 en anteproyecto).

## Acciones recomendadas
1. Empujar (`git push origin main` y `git push origin feat/perfiles-pollo-y-correcciones-tesis`) tras revisión final del autor.
2. Confirmar con la directora el cierre administrativo del formato MIOE y la duración objetivo de la defensa (la guía `README_DIA_D.md` presupuesta ~35–40 min para las 26 láminas principales; si el comité asigna 20–25 min, compactar láminas descriptivas de v1: 13–15 y 17–20).
3. Tras visto bueno final del jurado/directora, crear el tag `v1.0.0-thesis` y publicar el GitHub Release con `tesis_coproductos.pdf` y `sustentacion_coproductos_backup.pdf`.
