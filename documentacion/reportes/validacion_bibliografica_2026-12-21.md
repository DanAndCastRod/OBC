# Reporte de Validación Bibliográfica
**Fecha:** 2026-12-21

## Métricas
- **Archivo maestro evaluado:** `tesis/tesis_coproductos.md` ↔ `tesis/referencias_coproductos.bib`
- **Citas en MD:** 44
- **Entradas en BIB:** 44
- **Coincidencia:** 100.0% (44/44)

## Nuevas referencias metodológicas primarias incorporadas (PDF-First Validation)
1. **`@Demsar2006`** — Demšar, J. (2006). *Statistical Comparisons of Classifiers over Multiple Data Sets*. Journal of Machine Learning Research, 7, 1–30.
   - **PDF verificado visualmente:** `data/papers_nuevos/Demsar_2006_StatisticalComparisons.pdf`
   - **Citado en:** `§7.5` (inferencia no paramétrica bloqueada por instancia: Friedman, Wilcoxon-Holm y diagrama CD de Nemenyi).
2. **`@DolanMore2002`** — Dolan, E. D., & Moré, J. J. (2002). *Benchmarking Optimization Software with Performance Profiles*. Mathematical Programming, 91(2), 201–213.
   - **PDF verificado visualmente:** `data/papers_nuevos/Dolan_More_2002_PerformanceProfiles.pdf`
   - **Citado en:** `§7.6` (perfiles de desempeño temporal $\rho(\tau)$).
3. **`@Akiba2019`** — Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). *Optuna: A Next-generation Hyperparameter Optimization Framework*. KDD '19, 2623–2631.
   - **PDF verificado visualmente:** `data/papers_nuevos/Akiba_2019_Optuna.pdf`
   - **Citado en:** `§6.11` (calibración bayesiana de hiperparámetros con muestreador TPE).

## Referencias no usadas
- Ninguna (`[]`).

## Referencias faltantes
- Ninguna (`[]`).

## Acciones recomendadas
- Mantener la sincronización 1:1 (`44/44`) y recompilar siempre mediante `.venv/bin/python tesis/generar_tesis.py --docx`.
