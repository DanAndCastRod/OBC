# README — Día D (sustentación)

Guía de arranque y operación para defender **`sustentacion_coproductos.html`**
(Reveal.js 4.5.0, 35 láminas, tema "tinta institucional"). Todo el material es
**100% offline** (~10 MB): fuentes, Chart.js, Reveal y el plugin de notas están en
`libs/`. No requiere internet.

---

## 1. Checklist de arranque (5 min antes)

- [ ] Copiar la carpeta `docs/presentacion/` completa al equipo de sustentación
      (o a una USB de respaldo). Debe incluir `libs/`, `figuras/`,
      `presentation_data.js` y `sustentacion_coproductos.html`.
- [ ] Abrir **`sustentacion_coproductos.html`** en **Google Chrome** (recomendado)
      con doble clic. Esperar a que carguen las gráficas (1–2 s).
- [ ] Verificar que el logo UTP y las 4 animaciones (GA/SA/DE/GA-SA) se ven.
- [ ] Pulsar **F** para pantalla completa.
- [ ] Pulsar **S** para abrir la **vista de orador** (speaker view) en una segunda
      ventana: allí verás las notas, el cronómetro y la lámina siguiente.
      Colócala en la pantalla del portátil y proyecta solo la ventana principal.
- [ ] Tener listo el **PDF de respaldo** (ver §4) por si falla el navegador.
- [ ] **NO abrir** `sustentacion_dlbp_LEGACY.html` — es una versión antigua obsoleta.
      Tampoco tocar `presentation_data.js` ni las figuras.

---

## 2. Atajos de teclado de Reveal

| Tecla | Acción |
|-------|--------|
| **→ / Espacio** | Avanzar (revela fragmentos uno a uno y luego pasa de lámina) |
| **←** | Retroceder |
| **S** | Abrir **vista de orador** (notas + cronómetro + próxima lámina) |
| **F** | Pantalla completa |
| **B** o **.** | **Pantalla negra** (para hacer una pausa y captar la atención) |
| **O** o **ESC** | Vista general (**overview**) de todas las láminas — útil para saltar |
| **Alt + clic** | Zoom sobre un punto (detalle de una gráfica) |
| **Inicio / Fin** | Ir a la primera / última lámina |

> Las láminas con contenido dosificado por **fragmentos** (`4` Hipótesis,
> `19` Campaña confirmatoria v2, `22` Conclusiones) requieren pulsar **→** varias
> veces antes de pasar a la siguiente. No te adelantes con clic.

---

## 3. Contador de láminas

El contador muestra **solo el número actual** (`slideNumber:'c'`), no `30/35`.
Es deliberado: **5 de las 35 láminas conforman el bloque de respaldo** (después de
"¿Preguntas?") y no forman parte de la exposición principal. Así el jurado no
percibe que "faltan" láminas al llegar al cierre.

Estructura exacta (35 láminas = 35 páginas en el PDF):
- **Exposición principal (30 láminas):** Portada (1) + Agenda (1) + 4 divisorias de acto (4) + 23 láminas numeradas `1..23` (23) + `¿Preguntas?` (1).
- **Respaldo para preguntas (5 láminas):** Divisoria "Material de respaldo" (1) + 4 láminas interactivas de respaldo (`Optuna`, `Heatmap`, `Inventario de baja rotación`, `Verificación de arquitectura`).

---

## 4. PDF de respaldo (plan B ya incluido)

El repositorio ya incluye **`sustentacion_coproductos_backup.pdf`** (**35 páginas exactas 16:9**, sin páginas en blanco, fragmentos colapsados con `pdfSeparateFragments: false`) listo para abrir si falla el navegador. Si necesitas regenerarlo manualmente tras algún ajuste:

1. En Chrome, abrir el archivo con el parámetro de impresión:
   **`sustentacion_coproductos.html?print-pdf`**
   (arrastra el archivo y añade `?print-pdf` al final de la URL).
2. **Ctrl + P** (Imprimir).
3. Destino: **Guardar como PDF**.
4. Diseño: **Horizontal**.
5. Márgenes: **Ninguno**.
6. Activar **"Gráficos de fondo"** (Background graphics) — imprescindible para
   que se vean los fondos azules de las divisorias y los callouts.
7. Guardar como `sustentacion_coproductos_backup.pdf` junto al HTML.

> El PDF congela las gráficas y los fragmentos en su estado final; es solo un
> plan B. La versión viva es el HTML.

---

## 5. Presupuesto de tiempo (exposición ≈ 38–40 min + preguntas)

Ajustado al arco narrativo causal en cuatro actos. Cada acto abre con su divisoria azul.

| Bloque | Láminas | Tiempo |
|--------|---------|--------|
| **Apertura** | Portada + Agenda | **2.0 min** |
| **Acto I — El problema** | Divisoria I + láminas `1–7` (contexto FENAVI, desbalance anatómico, justificación/ODS, hipótesis H1–H3, objetivos, marco teórico, brecha Scopus) | **10.5 min** |
| **Acto II — Modelo y algoritmos** | Divisoria II + láminas `8–11` (MILP 2 etapas, 4 estrategias, cromosoma `2T` + decodificador FIFO, vecindades mixtas) | **7.0 min** |
| **Acto III — La evidencia** | Divisoria III + láminas `12–20` (diseño experimental → bloqueo y diagnóstico v1 `13–14` → anatomía, Dolan-Moré y Pareto v1 `15–17` → **giro de regímenes `18` y clímax confirmatorio v2 `19`** → sensibilidad v1+v2 `20`) | **12.5 min** |
| **Acto IV — Qué significa** | Divisoria IV + láminas `21–23` (limitaciones, conclusiones, contribuciones y trabajo futuro) + `¿Preguntas?` | **7.0 min** |
| **Preguntas del jurado** | Material de respaldo (`Respaldo 1` a `Respaldo 4`) | *sin límite* |

**Tres momentos dramáticos donde bajar el ritmo y mirar al jurado:**
1. **Lámina `14` (Diagnóstico v1):** el empate con el baseline trivial *no es un fracaso*, sino el diagnóstico físico del régimen saturado (cuando demanda > capacidad y el setup cuesta 0.5M, producir a $Q^{\max}$ ya es casi óptimo).
2. **Lámina `18` (El giro v1 → v2):** mostrar con `regimes_comparison.png` cómo cambia el problema cuando abrir la línea cuesta 50M COP/día y existe holgura operativa.
3. **Lámina `19` (Clímax confirmatorio v2):** `+20.2%–20.8%` de beneficio y `−28.3%–31.0%` de inventario con **potencia 1.000**, paridad bajo calibración simétrica (`DE 1.77` en Nemenyi) y respuesta *anytime* al 99% en `17.4 s` frente a `159.4 s` de CBC en *Large*.

---

## 6. Qué NO hacer

- **No** abrir `sustentacion_dlbp_LEGACY.html` (versión vieja).
- **No** editar manualmente `presentation_data.js` el día de la defensa.
- **No** depender de internet: todo es local (`libs/`, fuentes, MathJax y figuras). Si una gráfica no carga, recarga con **Ctrl + Shift + R**.
- **No** proyectar la vista de orador (`S`): esa ventana (con las notas y el reloj) va únicamente en la pantalla de tu portátil.
