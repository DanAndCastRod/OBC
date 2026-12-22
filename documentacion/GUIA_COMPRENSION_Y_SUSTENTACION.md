# Guía Maestra de Comprensión y Sustentación (MIOE — UTP)

**Proyecto:** Modelo de Optimización para la Planificación de Coproductos con Metaheurísticas en la Industria Avícola  
**Autor:** Daniel Andrés Castañeda Rodríguez  
**Directora:** PhD. Eliana Mirledy Ocampo Toro  
**Programa:** Maestría en Investigación de Operaciones y Estadística — Universidad Tecnológica de Pereira (2026)

---

## 1. El Trabajo en 60 Segundos (Tu Modelo Mental Central)

Si alguien te pregunta en el pasillo **«¿de qué trata tu tesis y qué descubriste?»**, esta es la síntesis exacta:

> *«Cuando una planta avícola procesa un pollo, la anatomía del ave produce un mix fijo de cortes (~30% pechuga, más muslo, ala, menudencias, etc.), pero el mercado compra esos cortes en proporciones distintas, con demanda incierta y fechas de vencimiento cortas (3 a 7 días). Formulé ese problema como un modelo estocástico entero mixto (MILP) de dos etapas y comparé cuatro metaheurísticas calibradas con Optuna frente a una regla operativa simple y frente al solver exacto CBC en 1,878 corridas comparativas (+675 de sensibilidad).*  
> *Descubrimos dos cosas fundamentales: primero, **el valor de optimizar depende del régimen económico** —si la planta vive saturada y encender la línea es barato (campaña v1), producir a tope todos los días ya es casi óptimo; pero cuando encender la línea cuesta (50M COP/día), hay holgura de capacidad y demanda volátil (campaña v2), optimizar aumenta el beneficio entre **+20.2% y +20.8%** y reduce el inventario entre **−28.3% y −31.0%** con potencia estadística **1.000**—. Segundo, cuando las cuatro metaheurísticas se calibran en igualdad de condiciones, **convergen prácticamente al mismo nivel de calidad (~4.6–5.9% del óptimo exacto, con ligera ventaja de Evolución Diferencial)**: en la práctica, entender el régimen de la planta y calibrar para él importa mucho más que elegir qué metaheurística está de moda.»*

Si dominas ese párrafo, ya tienes el hilo conductor de los 8 capítulos y de las 35 láminas.

---

## 2. El Problema Físico: De la Planta Avícola a la Investigación de Operaciones

### 2.1. La asimetría fundamental (*Push* anatómico vs. *Pull* comercial)
En una fábrica tradicional de manufactura (por ejemplo, tornillos y tuercas), si sube la demanda de tornillos, fabricas más tornillos y cero tuercas. En la industria avícola (**1.7 millones de toneladas/año en Colombia**, FENAVI 2024) ocurre lo inverso —un sistema de **desensamble o producción conjunta (*co-production*)**:

1. **Oferta acoplada (*Push*):** Cada lote $q_t$ de carcasas que entra a la línea de despiece el día $t$ genera obligatoriamente $P$ formas de corte en proporciones anatómicas $\alpha_p$ ($\sum_{p=1}^P \alpha_p \le 1$). En la campaña confirmatoria (`v2`), además, la materia prima proviene de una **parvada mixta** (30% pollo liviano, 50% estándar, 20% pesado), lo que pondera los rendimientos $\alpha_p$.
2. **Demanda desacoplada e incierta (*Pull*):** El mercado pide pechuga a ritmo alto, pero las alas, espaldillas o menudencias rotan más lento y sufren oscilaciones estacionales y aleatorias ($\omega \in \Omega$).
3. **Fricción operativa (Setup + Lote mínimo + Perecibilidad FIFO):**
   - **Costo de setup ($c^{\text{setup}}$):** Abrir y sanitizar una línea industrial de despiece, activar cuadrillas y cadena de frío tiene un costo fijo diario independiente de si procesas 3,000 o 12,000 aves.
   - **Lote mínimo técnico ($Q^{\min}$):** Si decides encender la línea ($y_t = 1$), no puedes procesar 10 pollos; debes operar al menos en $Q^{\min}$ y como máximo en $Q^{\max}$.
   - **Perecibilidad ($L_p$):** Los cortes frescos vencen entre $L_p = 3$ y $7$ periodos bajo despacho **FIFO** (*First-In, First-Out*). Si produces a ciegas para capturar ventas de pechuga, saturas la cámara fría de cortes secundarios que terminan venciendo.

### 2.2. ¿Por qué es formalmente NP-hard? (Cómo explicarlo en 20 segundos)
En la sección `§4.2.1` de la tesis incluimos la reducción formal para cualquier jurado teórico:
- Si tomas nuestro modelo y fijas **un solo producto** ($P=1, \alpha_1=1$), **un solo escenario determinista** ($|\Omega|=1$), **sin lote mínimo** ($Q^{\min}=0$) y **sin caducidad activa** ($L_1 > T$), nuestro modelo se reduce exactamente al **Capacitated Lot-Sizing Problem (CLSP) con costos fijos de setup**, demostrado **NP-hard** por Florian et al. (1980) y Bitran & Yanasse (1982).
- Añadir múltiples coproductos acoplados, lote mínimo positivo ($Q^{\min} > 0$, Mahdieh et al., 2018), cohortes de perecibilidad FIFO y múltiples escenarios estocásticos ($\Omega$) generaliza un problema ya NP-hard.

---

## 3. Cómo Leer el Modelo Matemático MILP sin Perderse (Capítulo 5)

El modelo es un **MILP Estocástico de Dos Etapas** (Birge & Louveaux, 2011) formulado mediante su **equivalente determinista** sobre un conjunto finito de escenarios equiprobables $\omega \in \Omega$ ($p_\omega = 1/|\Omega|$).

### 3.1. La separación en Dos Etapas (La clave conceptual)
Imagina la línea de tiempo del jefe de planta:

| Etapa | Cuándo se decide | Variables | Significado físico | Cantidad de variables |
|-------|------------------|-----------|--------------------|-----------------------|
| **1ª Etapa (*Here-and-Now*)** | **Antes** de conocer la demanda real de la semana/mes | $y_t \in \{0,1\}$<br>$q_t \ge 0$ | ¿Enciendo la línea el día $t$?<br>¿Cuántos kg/aves proceso el día $t$? | Solo **$2T$** (`24` en *Small*, `36` en *Medium* v2, `48` en *Large*) |
| **2ª Etapa (*Wait-and-See*)** | **Después**, adaptándose a cada escenario de demanda $D_{pt\omega}$ | $v_{pt\omega} \ge 0$<br>$I_{pt\omega} \ge 0$<br>$u_{pt\omega} \ge 0$<br>$d^{\text{exp}}_{pt\omega} \ge 0$ | Cuánto vendo del corte $p$<br>Cuánto guardo en cava fría<br>Cuánta demanda quedó sin cubrir<br>Cuánto producto caducó tras $L_p$ días | Crece con $P \times T \times |\Omega|$ (**4,416** en *Small* hasta **57,840** variables en *Large*) |

> **Observación vital para tu defensa:** El plan que se entrega a la planta es **único** ($y_t, q_t$ no tienen subíndice $\omega$): la planta no es adivina, debe comprometer un cronograma de apertura y lotes hoy, pero elige aquel cronograma cuyo desempeño promedio a través de los $|\Omega|$ futuros posibles sea máximo.

### 3.2. La Función Objetivo en lenguaje llano
$$\max Z = \frac{1}{|\Omega|}\sum_{\omega \in \Omega}\left[\underbrace{\sum_{p,t} r_p \, v_{pt\omega}}_{\text{1. Ingresos por ventas}} - \underbrace{\sum_t \left(c^{\text{prod}} q_t + c^{\text{setup}} y_t\right)}_{\text{2. Costo de procesar y abrir línea}} - \underbrace{\sum_{p,t} c^{\text{inv}}_p \, I_{pt\omega}}_{\text{3. Costo de cámara fría}} - \underbrace{\sum_{p,t} c^{\text{pen}}_p \, u_{pt\omega}}_{\text{4. Multa por faltantes}}\right]$$

- **¿Por qué es un solo objetivo en pesos (COP) y no multi-objetivo?** (Sección `§2.4`): Porque en planificación táctica agroindustrial los cuatro componentes tienen valoración monetaria directa y auditable en el estado de resultados (precio de venta por kg, costo operativo y de arranque en COP, tarifa diaria de refrigeración por kg y margen/penalización por pedido incumplido). Sumarlos en COP evita pesos arbitrarios subjetivos y entrega una cifra directamente interpretable por gerencia (por ejemplo, **+219 millones de COP** de ganancia adicional por horizonte en instancias *Large* de v2).

---

## 4. Cómo Funcionan las Metaheurísticas y el Decodificador (Capítulo 6)

### 4.1. La arquitectura Maestro–Esclavo: Genotipo `(y, q)` + Decodificador Común
En vez de pedirle a una metaheurística que busque a ciegas en un espacio de 57,840 variables con miles de restricciones lineales (donde casi cualquier mutación rompería los balances de masa), aplicamos una descomposición limpia:

1. **La metaheurística solo mueve las $2T$ variables de 1ª etapa:** propone un cromosoma $s = (y_1,\dots,y_T, q_1,\dots,q_T)$.
2. **Reparación exacta (`repair_lot_sizing` en `src/metaheuristics/encoding.py`):**
   - Si $y_t = 0 \implies q_t = 0$ (línea apagada = producción cero).
   - Si $y_t = 1 \implies q_t = \min(\max(q_t, Q^{\min}), Q^{\max})$ (línea encendida = lote dentro de capacidad técnica).
   - Esto garantiza **100% de factibilidad** en todas las corridas (`2,553/2,553` corridas factibles).
3. **El Decodificador Greedy Vectorizado (`src/model/decoder.py`) simula la 2ª etapa:**
   - Calcula cuánto sale de cada corte: $x_{pt} = \alpha_p q_t$.
   - Si está activo `demand_cap` (campaña v2), aplica un **tope tipo *newsvendor*** sobre la ventana de vida útil para no sobreproducir cortes secundarios que costarían más en frío/merma que lo que aportan.
   - Despacha inventario de los $|\Omega|$ escenarios en paralelo usando **cohortes FIFO vectorizadas en NumPy** (cubetas de edad `[escenario, corte, periodo]`, **~12× más rápido** que bucles Python), descartando automáticamente cualquier unidad cuya edad supere $L_p$.
   - Devuelve el beneficio esperado $\mathbb{E}_\omega[Z]$.

### 4.2. Diferencia intuitiva entre los 4 motores de búsqueda
- **GA (Algoritmo Genético):** Mantiene una población de planes; cruza bloques de días entre padres buenos (cruce uniforme en $y_t$ y mezcla continua en $q_t$) y muta bits/cantidades. Fuerte explorando combinaciones de días abiertos/cerrados.
- **SA (Recocido Simulado):** Un solo plan que camina aplicando vecindad mixta ($\mathcal{N}_{\text{toggle}}$ apaga/enciende un día; $\mathcal{N}_{\text{qty}}$ ajusta toneladas). Al inicio acepta empeoramientos temporales con probabilidad de Metropolis $P = \exp(\Delta / T)$ para escapar de óptimos locales, y se enfría gradualmente. **Clave en v2:** como una sola cadena de enfriamiento gasta pocas evaluaciones, en v2 encadena **reinicios (*restarts*)** desde la mejor solución perturbada hasta completar las mismas `20,000` evaluaciones que los demás.
- **DE (Evolución Diferencial):** Toma tres planes de la población y crea un vector mutante sumando la diferencia escalada: $\mathbf{v} = \mathbf{x}_{r1} + F(\mathbf{x}_{r2} - \mathbf{x}_{r3})$. **¿Por qué brilló DE en v2 (rango 1.77)?** Porque cuando los días de apertura $y_t$ ya están bien perfilados, ajustar simultáneamente los tamaños continuos de lote $q_1,\dots,q_T$ acoplados por inventario multi-periodo es un problema continuo no separable donde los vectores diferencia de DE se adaptan automáticamente a la escala y correlación del paisaje.
- **GA-SA (Híbrido Memético):** Corre GA global y, cada $k$ generaciones, toma los mejores individuos (*top-k*) y les aplica una ráfaga corta de pulido local con SA.

### 4.3. ¿Por qué calibramos con Optuna/TPE (Akiba et al., 2019)?
Ajustar hiperparámetros a mano («le puse población 50 a GA y 100 a mi híbrido») es una de las mayores fuentes de sesgo en literatura de metaheurísticas. Con **Optuna** y el muestreador bayesiano **TPE (*Tree-structured Parzen Estimator*)**, un proceso automático modela qué regiones de hiperparámetros dan mayor $Z$ sobre instancias separadas de calibración (`30` trials/algoritmo en v1; **re-calibración simétrica de `40` trials/algoritmo en v2**). Todo quedó guardado en JSON/CSV auditable.

---

## 5. El Giro Científico de la Tesis: Campaña v1 vs. Campaña v2 (Capítulo 7)

Muchos estudiantes entran en pánico cuando su primer experimento da un resultado inesperado. En esta tesis, **convertir el diagnóstico de v1 en la hipótesis estructural de v2 es precisamente lo que le da nivel de Maestría en IO y Estadística**.

| Pregunta | Campaña Diagnóstica (`v1`) | Campaña Confirmatoria (`v2`) |
|----------|----------------------------|------------------------------|
| **¿Cómo era la planta simulada?** | **Régimen saturado:** la demanda superaba la capacidad máxima y abrir la línea costaba apenas `0.5M COP` (~0.05% del ingreso). | **Régimen operativo:** abrir la línea cuesta `50M COP/día`, hay holgura de capacidad (`10–12k`), demanda volátil y parvada mixta (`30/50/20`). |
| **¿Qué hace el óptimo exacto (CBC)?** | Enciende la línea **todos los días casi a capacidad máxima $Q^{\max}$**. | **Apaga la línea entre 1 y 5 días** por horizonte y consolida lotes para ahorrar setups de 50M y evitar merma FIFO. |
| **¿Qué pasa con el Baseline trivial?** | Como la regla simple ya producía cerca de $Q^{\max}$, **queda a ~1–3% del óptimo**. ¡No había margen físico para mejorar $\ge 5\%$! | El baseline deja la línea encendida en días no rentables y acumula inventario: **se degrada de 9.88% (*Small*) a 23.02% (*Medium*) y 28.55% (*Large*) de gap**. |
| **Diseño estadístico** | $n = 9$ instancias × 30 semillas (`1,098` corridas); presupuesto desigual (SA sin reinicios). Potencia para H1 $\approx 0$. | **$n = 30$ instancias** (10 por estrato) × 6 semillas (`780` corridas); **20,000 evals igualadas** + re-calibración TPE de 40 trials. **Potencia = 1.000**. |
| **Veredicto H1 ($\ge 5\%$ en $Z$ vs. baseline)** | No soportada (`+0.59% a +1.10%`, $p=1.0$). | **SOPORTADA:** **`+20.2% a +20.8%`** ($p < 10^{-4}$, hasta **+219M COP** en *Large*). |
| **Veredicto H2 (GA-SA $\le 2\%$ vs. mejor MH)** | Soportada en calidad (`−0.02%`, $p=0.002$). | **SOPORTADA en calidad:** GA-SA queda a **`+0.54%`** de DE ($\le 2\%$). |
| **Veredicto H3 ($\ge 15\%$ menos inventario)** | No soportada (`−12% a −17%`, NS). | **SOPORTADA:** **`−28.3% a −31.0%`** ($p < 10^{-4}$). |
| **Ranking entre las 4 MH** | `GA-SA ≈ DE > GA > SA` (SA penalizado por menor presupuesto). | **Convergencia a `4.57%–5.91%` de gap**; Nemenyi sitúa a **DE en 1.77** y a GA, SA y GA-SA empatados (`2.73–2.77`, $CD=0.856$). |

### ¿Por qué las 4 metaheurísticas se estabilizan alrededor de ~4.6%–5.9% de gap frente a CBC en v2?
Esta es una explicación técnica de altísimo nivel por si un jurado observador lo nota:
- **No es que a las 4 metaheurísticas les falte explorar** (con 20,000 evaluaciones y re-calibración TPE las cuatro chocan contra exactamente el mismo techo de ~4.8%).
- Esa diferencia residual (~4.8%) es el **costo estructural del decodificador greedy miope de segunda etapa** frente al **recourse LP anticipativo** que resuelve CBC dentro de cada escenario $\omega$. CBC puede guardar inventario hoy dentro de un escenario específico anticipando un pico tres días después en ese escenario; el decodificador vectorizado despacha FIFO periodo a periodo con regla greedy + `demand_cap` a cambio de evaluar 20,000 soluciones en segundos sin resolver 100 programas lineales en cada evaluación.
- Aun con ese ~5% de brecha frente al óptimo omnisciente de 2ª etapa, las metaheurísticas capturan **más del 80% de toda la ganancia económica disponible sobre el plan tradicional** (+20.5% de incremento en $Z$ y −30% de inventario).

---

## 6. Guía Rápida para Entender (y Explicar) tu Aparato Estadístico

Como tu título es de **Magíster en Investigación de Operaciones y Estadística**, el jurado valorará enormemente que expliques el *porqué* estadístico con naturalidad:

1. **¿Qué es la pseudorreplicación y por qué bloqueamos por instancia?**
   - Si corres 30 semillas aleatorias sobre la misma instancia `large_seed301`, esas 30 corridas comparten exactamente la misma matriz de demandas y costos: **no son 30 plantas independientes**, son 30 mediciones repetidas del mismo sujeto.
   - Además, una instancia *Small* genera ~500M COP y una *Large* ~1,600M COP. Si metes las 1,080 corridas de v1 en un ANOVA de 1 vía sin bloquear, la enorme diferencia de escala entre *Small* y *Large* (~10× mayor que la diferencia entre algoritmos) infla la varianza del error y el ANOVA dice erróneamente $p = 0.855$ («no pasa nada»).
   - Siguiendo a **Demšar (2006)**, primero promediamos las semillas dentro de cada instancia para obtener **una observación independiente por bloque (instancia)** ($n=9$ en v1, $n=30$ en v2) y aplicamos pruebas **no paramétricas pareadas/bloqueadas** (que además no exigen normalidad gaussiana, rechazada por Shapiro-Wilk). Al bloquear, Friedman detecta inmediatamente la diferencia real ($p = 0.0011$ en v1; $p \le 0.03$ por estrato en v2).

2. **¿Cómo funcionan Friedman, Wilcoxon-Holm y el Diagrama CD de Nemenyi?**
   - **Friedman:** Dentro de cada instancia, ordena las 4 metaheurísticas del rango `1` (la mejor) al `4` (la peor) y promedia los rangos en las 30 instancias. Si todas fueran iguales, todas tendrían rango promedio `2.5`. En v2, **DE obtuvo `1.77`** y las otras tres `2.73–2.77`.
   - **Diferencia Crítica de Nemenyi ($CD = 0.856$ en v2 con $k=4, n=30, \alpha=0.05$):** Dos algoritmos son estadísticamente distintos si sus rangos medios difieren en más de `0.856`. Como $2.73 - 1.77 = 0.96 > 0.856$, **DE supera significativamente al grupo {GA, SA, GA-SA}**, mientras que dentro del grupo {GA, SA, GA-SA} las diferencias son $\le 0.04 < 0.856$ (barra horizontal gris de empate en la figura).
   - **Wilcoxon con corrección de Holm:** Compara pares específicos sobre las diferencias pareadas por instancia y ajusta los valores $p$ secuencialmente (Holm es uniformemente más potente que Bonferroni controlando la misma tasa de error familiar FWER $\alpha = 0.05$).

3. **¿Qué son el tamaño del efecto pareado ($d_z$) y la potencia ($1-\beta = 1.000$)?**
   - Un valor $p$ pequeño solo dice que el efecto no es cero; **$d_z = \bar{\Delta} / s_{\Delta}$** mide cuántas desviaciones estándar se separa la mejora pareada del umbral. En v2, para H1 y H3, el cambio es tan consistente instancia tras instancia que la potencia estadística es **`1.000`** (riesgo de error Tipo II $\beta < 0.001$; de hecho, el análisis de tamaño muestral mostró que bastaban 6 instancias para H1 y 3 para H3, y evaluamos 30).

4. **¿Cómo se lee el Perfil de Desempeño de Dolan-Moré (2002)?**
   - Para cada corrida, define el cociente $\tau = t_{\text{algoritmo}} / t_{\text{más rápido}}$. La curva $\rho(\tau)$ muestra en el eje vertical **qué fracción de problemas resuelve un algoritmo dentro de un factor $\tau$ del más rápido**.
   - En $\tau = 1$ ($\log_2 \tau = 0$), $\rho(1)$ es la probabilidad de ser **el más rápido absoluto**. Una curva que sube rápido a `1.0` a la izquierda es veloz; por eso debe leerse siempre junto a la tabla de calidad ($Z$ o gap).

---

## 7. Guía de Storytelling para el Día de la Defensa (4 Actos, ~39 min)

La presentación [sustentacion_coproductos.html](file:///home/antigravity/DanAndCastRod/OBC/docs/presentacion/sustentacion_coproductos.html) está estructurada como una narrativa causal sin saltos hacia atrás:

1. **Apertura + Acto I — El Problema (`Portada → Lámina 7`, ~12.5 min):**
   - *Emoción/Tono:* Claridad ejecutiva e importancia industrial.
   - *Ancla verbal (Láminas 1–2):* «Nadie puede criar un pollo que tenga solo pechugas. Cada decisión de producción abre un problema acoplado de inventario y perecibilidad».
   - *Gancho temprano (Lámina 4):* Muestra desde el inicio las etiquetas rojas (`v1`) y verdes (`v2`) en H1–H3 para sembrar intriga: *«Verán que la misma hipótesis falla en un régimen y se confirma con potencia 1.000 en el otro; entender por qué es el corazón de esta tesis»*.

2. **Acto II — Modelo y Algoritmos (`Divisoria II → Lámina 11`, ~7 min):**
   - *Emoción/Tono:* Rigor matemático y limpieza de ingeniería.
   - *Ancla verbal (Láminas 8 y 10):* No recites subíndices letra por letra. Señala los bloques: «Primera etapa *here-and-now*: solo $2T$ decisiones ($y_t, q_t$). Segunda etapa *wait-and-see*: ventas, inventario FIFO y faltantes en $|\Omega|$ escenarios. Como las cuatro metaheurísticas comparten exactamente el mismo cromosoma y el mismo decodificador vectorizado, aquí medimos motores de búsqueda en igualdad absoluta».

3. **Acto III — La Evidencia (`Divisoria III → Lámina 20`, ~12.5 min):**
   - *Fase 1 — El misterio diagnóstico de v1 (`Láminas 12–17`):*
     - En `13–14`: muestra cómo bloquear por instancia revela diferencias estadísticas ($p=0.0011$), **pero** el baseline trivial empata (~1%). Haz una pausa de 2 segundos y di: *«Lejos de esconder este empate, nos preguntamos qué nos estaba diciendo la física del modelo: si la demanda supera la capacidad y abrir la planta cuesta solo 500 mil pesos, producir a tope todos los días ES casi óptimo»*.
     - En `15–17`: cierra la autopsia técnica de v1 — la ganancia ocurre temprano, el **81% del CPU** vive en el decodificador FIFO (`cProfile`), y SA corría con menos evaluaciones que las poblacionales.
   - *Fase 2 — El giro estructural y el clímax confirmatorio (`Láminas 18–19`):*
     - En `18` (*El giro*): apóyate en la tabla comparativa y en `regimes_comparison.png`. Explica las 4 correcciones de diseño: $n=9 \to 30$, setup `0.5M → 50M COP/día` con holgura, parvada mixta y `20,000` evaluaciones igualadas + re-calibración TPE.
     - En `19` (*El clímax*): revela pausadamente los fragmentos: `+20.2%–20.8%` en beneficio, `−28.3%–31.0%` en inventario, potencia `1.000`, diagrama de Nemenyi (`DE 1.77`, paridad calibrada) y curvas *anytime* (`17.4 s` de DE al 99% vs. `159.4 s` de CBC en *Large*).
   - *Fase 3 — Robustez bajo estrés (`Lámina 20`):* en `675` corridas de sensibilidad, `100%` de factibilidad; la incertidumbre de demanda mueve $Z$ menos de `2.5%` mientras que los precios son la palanca comercial crítica (`±47%` en v2).

4. **Acto IV — Qué Significa (`Divisoria IV → ¿Preguntas?`, ~7 min):**
   - *Emoción/Tono:* Madurez científica y visión aplicada.
   - Declara las limitaciones antes de que te las pregunten (`Lámina 21`), recorre `OE1–OE5` cumplidos (`Lámina 22`) y cierra con la regla de decisión gerencial y el benchmark abierto (`Lámina 23`).

---

## 8. Banco de Preguntas Duras del Jurado y Respuestas Blindadas

### Pregunta 1 (La pregunta clásica de IO): *«Si CBC resolvió las 39 instancias a optimalidad exacta en menos de 3 minutos, ¿por qué usar metaheurísticas y no quedarse simplemente con CBC?»*
**Respuesta estructurada en tres niveles:**
1. **En el horizonte táctico estudiado ($T \le 24, |\Omega| \le 100$, hasta 57,840 variables), CBC fue deliberadamente incluido como "patrón oro":** gracias a que CBC certificó el óptimo exacto, pudimos medir con certeza matemática que las metaheurísticas quedan a ~4.6%–5.9% del óptimo global (algo imposible de saber sin un solver exacto).
2. **Respuesta *anytime* para replanificación interactiva:** en instancias *Large* de v2, DE alcanza el 99% de su calidad en una mediana de **17.4 segundos** frente a **159.4 segundos** de CBC (~9× más rápido para evaluar escenarios "¿qué pasa si?" en una reunión S&OP).
3. **Escalabilidad a horizonte anual e incorporación de no linealidades:** en el equivalente determinista MILP, el número de variables y restricciones crece linealmente con $P \times T \times |\Omega|$ y la matriz del LP debe construirse y factorizarse completa en memoria. Al escalar a un horizonte anual industrial (**52 semanas × 150 escenarios × 8 formas**, >250,000 variables), la sola construcción y resolución del MILP en PuLP/CBC supera varios minutos, mientras que el cromosoma de DE solo crece a **$2T = 104$ variables** y logra mejoras de **+5.8% (+83M COP)** sobre el baseline en ~98 segundos ya con 1,500 evaluaciones rápidas. Además, el decodificador admite curvas de descuento de precio por frescura o costos no lineales sin cambiar una sola línea de los algoritmos de búsqueda, mientras que el MILP perdería su linealidad.

---

### Pregunta 2 (Estadística): *«¿Por qué en v1 usaron 9 instancias × 30 semillas y en v2 cambiaron a 30 instancias × 6 semillas?»*
**Respuesta:**
> *«Fue una decisión directa del análisis de varianza y potencia estadística. En v1 comprobamos que la varianza entre instancias es cerca de diez veces mayor que la varianza entre semillas de una misma instancia. Como la unidad experimental independiente para inferencia generalizable es la **instancia** (el bloque) y no la semilla, tener 30 semillas en solo 9 instancias daba mucha precisión intra-instancia pero solo $n=9$ grados de libertad efectivos entre bloques. En v2 reasignamos el presupuesto computacional a **30 instancias independientes** (10 por estrato) con 6 semillas por instancia para estabilizar la media del bloque, elevando el tamaño muestral efectivo de $n=9$ a $n=30$ y alcanzando una potencia estadística verificada de $1-\beta = 1.000$.»*

---

### Pregunta 3 (Metaheurísticas): *«Ustedes propusieron el híbrido memético GA-SA (H2), pero en Nemenyi de v2 el mejor rango lo tuvo DE (1.77) y GA-SA empató con GA y SA (2.73–2.77). ¿Significa que la hibridación no sirvió?»*
**Respuesta:**
> *«H2 postulaba que GA-SA quedaría a no más de 2% de la mejor metaheurística individual, lo cual se cumplió tanto en v1 (−0.02%) como en v2 (+0.54%). Pero el hallazgo científico es aún más valioso que simplemente declarar ganador al híbrido: en la literatura reciente (como Akbari-Aghghaleh et al., 2025), suele reportarse superioridad amplia de híbridos GA-SA frente a algoritmos simples; nuestro experimento controlado demuestra que cuando se **iguala estrictamente el presupuesto de evaluaciones** (dándole reinicios a SA hasta 20,000 evaluaciones) y se **re-calibra simétricamente cada método con 40 trials de Optuna/TPE** para el régimen operativo, las cuatro familias convergen a menos de un punto porcentual entre sí (4.6%–5.9% de gap), y DE toma una ligera ventaja porque su mutación diferencial vectorial explota muy bien las variables continuas acopladas $q_t$. Reportar esa paridad bajo calibración justa es una contribución metodológica honesta contra el sesgo de calibración.»*

---

### Pregunta 4 (Datos y Validación): *«Sus datos son sintéticos y la correlación directa con FENAVI fue baja (0.19). ¿Cómo defiende la validez práctica del estudio?»*
**Respuesta:**
> *«Distinguimos con total transparencia entre **validez paramétrica/estructural** y **pronóstico serie-a-serie**. Las instancias respetan las proporciones anatómicas reales de la canal avícola, los precios relativos por corte del mercado colombiano (DANE/FENAVI), las vidas útiles reales de refrigeración (3–7 días) y las escalas de planta. La correlación contemporánea sin desfase ($|\rho| \approx 0.19$) es baja porque una instancia estocástica simula realizaciones de demanda diaria/semanal y no pretende pronosticar el mes exacto del agregado nacional; cuando se evalúa la estructura dinámica con rezagos, la correlación sube a $|\rho_{\text{lag}}| \approx 0.65$. Por eso declaramos en las limitaciones (§8.2 y Lámina 21) que la validez interna del optimizador está certificada en 39 instancias y que el paso siguiente es conectarlo en esquema rolling-horizon a los pedidos ERP de una planta específica.»*

---

### Pregunta 5 (Sensibilidad): *«¿Por qué una variación de ±20% en la volatilidad de la demanda cambia el beneficio esperado en menos de 2.5%, mientras los precios lo cambian en ±47%?»*
**Respuesta:**
> *«Por dos razones matemáticas complementarias. Primero, los precios $r_p$ multiplican directamente cada kilogramo vendido en la función objetivo sin alterar la factibilidad física, por lo que una variación del 20% en ingresos brutos se amplifica sobre el margen neto (apalancamiento operativo). Segundo, la baja sensibilidad ante $\sigma_D$ ($\le 0.35\%$ en v1 y $\le 2.5\%$ en v2) demuestra precisamente el valor del **modelo estocástico de dos etapas con tope newsvendor (`demand_cap`)**: como las decisiones de primera etapa $(y_t, q_t)$ ya se optimizan sobre una nube de 20 a 100 escenarios, el plan resultante incorpora un colchón implícito que absorbe colas de demanda sin disparar ni las multas por faltante ni la merma por vencimiento.»*

---

## 9. Mapa Rápido de Archivos Clave del Repositorio

- **Documento maestro de la tesis:** [tesis_coproductos.md](file:///home/antigravity/DanAndCastRod/OBC/tesis/tesis_coproductos.md) → compilado en [tesis_coproductos.pdf](file:///home/antigravity/DanAndCastRod/OBC/tesis/tesis_coproductos.pdf) y [output/tesis_coproductos.pdf](file:///home/antigravity/DanAndCastRod/OBC/output/tesis_coproductos.pdf) mediante [generar_tesis.py](file:///home/antigravity/DanAndCastRod/OBC/tesis/generar_tesis.py).
- **Bibliografía verificada (44/44 entradas 100% citadas):** [referencias_coproductos.bib](file:///home/antigravity/DanAndCastRod/OBC/tesis/referencias_coproductos.bib).
- **Presentación interactiva de defensa:** [sustentacion_coproductos.html](file:///home/antigravity/DanAndCastRod/OBC/docs/presentacion/sustentacion_coproductos.html), PDF plan B [sustentacion_coproductos_backup.pdf](file:///home/antigravity/DanAndCastRod/OBC/docs/presentacion/sustentacion_coproductos_backup.pdf) (35 páginas) y manual operativo [README_DIA_D.md](file:///home/antigravity/DanAndCastRod/OBC/docs/presentacion/README_DIA_D.md).
- **Núcleo matemático y algorítmico:**
  - Parámetros e instancias: [parameters.py](file:///home/antigravity/DanAndCastRod/OBC/src/model/parameters.py) y [generator.py](file:///home/antigravity/DanAndCastRod/OBC/src/instances/generator.py)
  - Solver exacto MILP (PuLP/CBC): [solver.py](file:///home/antigravity/DanAndCastRod/OBC/src/model/solver.py)
  - Decodificador FIFO vectorizado y `demand_cap`: [decoder.py](file:///home/antigravity/DanAndCastRod/OBC/src/model/decoder.py)
  - Codificación `(y, q)` y operadores: [encoding.py](file:///home/antigravity/DanAndCastRod/OBC/src/metaheuristics/encoding.py)
  - Metaheurísticas: [ga.py](file:///home/antigravity/DanAndCastRod/OBC/src/metaheuristics/ga.py), [sa.py](file:///home/antigravity/DanAndCastRod/OBC/src/metaheuristics/sa.py), [de.py](file:///home/antigravity/DanAndCastRod/OBC/src/metaheuristics/de.py), [ga_sa.py](file:///home/antigravity/DanAndCastRod/OBC/src/metaheuristics/ga_sa.py)
- **Resultados y pruebas estadísticas reproducibles:** `experiments/results/` (`v1`), `experiments/results_v2/` (`v2`) y [run_statistical_tests.py](file:///home/antigravity/DanAndCastRod/OBC/experiments/scripts/run_statistical_tests.py).
