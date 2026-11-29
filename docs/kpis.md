# KPIs por corte

Una fila por corte. La fila de cada corte se llena **después** de correr la
suite completa ese día, con los números que salen de esa corrida.

| Corte | VP | VG | Horas reales | IAC | RF verificados | CRV | DSA | ACP |
|---|---|---|---|---|---|---|---|---|
| ~~11/10/2026~~ (original, reemplazada) | 75 | 84.8 | 75 | 1.13 | 7 de 12 | 58.3% | 1 | 100% |
| 11/10/2026 corregido | 75 | — | 75 | 0.80 | 0 de 12 | 0% | 2 | 100% |
| ~~18/10/2026~~ (reemplazada) | 90 | 92.8 | 90 | 1.03 | 8 de 12 | 66.7% | 0 | 100% |
| 18/10/2026 corregido | 90 | 88.4 | 90 | 0.98 | 7 de 12 | 58.3% | 0 | 100% |
| 25/10/2026 | 105 | 108.8 | 105 | 1.04 | 9 de 12 | 75% | 0 | 100% |
| ~~01/11/2026~~ (reemplazada el 02/11) | 120 | 116 | 120 | 0.97 | 11 de 12 | 91.7% | 0 | 100% |
| 01/11/2026 corregido (02/11) | 120 | 112.4 | 120 | 0.94 | 10 de 12 | 83.3% | 0 | 100% |
| 08/11/2026 (medido el 13/11) | 135 | 111.6 | 135 | 0.83 | 10 de 12 | 83.3% | 0 | 100% |
| 14/11/2026 (H4, medido el 22/11) | 150 | 123.6 | 150 | 0.82 | 11 de 12 | 91.7% | 0 | 100% |
| 22/11/2026 | 165 | 151 | 165 | 0.92 | 12 de 12 | 100% | 0 | 100% |
| 29/11/2026 | 180 | 182 | *por registrar* | 1.01 | 12 de 12 | 100% | 0 | 100% (H1 a H4) |

### Contra las metas

| KPI | 11/10 corregido | 18/10 corregido | 25/10 | 01/11 corregido | Meta |
|---|---|---|---|---|---|
| P1. IAC | 0.80 (60 ÷ 75) | 0.98 (88.4 ÷ 90) | 1.04 (108.8 ÷ 105) | 0.94 (112.4 ÷ 120) | ≥ 0.95 ⚠️ |
| P2. CRV | 0% | 58.3% (7 de 12) | 75% (9 de 12) | 83.3% (10 de 12) | 50% en H3 ✅; 100% en H4 |
| Q1. DSA | 2 | 0 | 0 | 0 | 0 ✅ |
| Q2. ACP | 100% | 100% | 100% | 100% (H1, H2, H3) | 100% ✅ |

- **VG** es la suma de las horas planeadas del trabajo verificado (Actividad
  3). El paquete 3.2, de 18 h, agrupa RF06 a RF10, así que cada RF verificado
  de ese paquete gana 3.6 h.
- **01/11 corregido (02/11).** La revisión de RF09 y RF10 contra su texto en
  E1 (AP-5, `docs/verificacion-RF09-RF10.md`) se hizo el 02/11. RF09 cuenta
  como verificado; RF10 no, por el defecto 31 y por cinco funciones sin
  prueba de cálculo. VG = 108.8 + 3.6 (RF09) = 112.4 h; IAC 0.94, debajo de
  la meta por un corte. El disparador de la Actividad 1 es dos cortes
  seguidos por debajo de 0.90, así que no se activa.
- **Seguimiento del 02/11.** El defecto 31 se corrigió y RF10 quedó
  verificado ese día (`docs/verificacion-RF09-RF10.md`). Suma 3.6 h al VG del
  siguiente corte (08/11): 116 h con lo verificado al 02/11.
- **ACP:** H3 se aprobó a la primera el 23/10 (`docs/hitos/acta-H3.pdf`).
- **08/11, medido el 13/11.** Nada entró al repositorio entre el 03 y el
  13/11, así que la fila describe `main` al 08/11. RF10 suma 3.6 h (verificado
  el 02/11); RF05 deja de contar por el defecto 36, encontrado el 13/11: en
  producción solo existía MXN. VG = 60 (análisis y diseño) + 17.6 (3.1, cuatro
  de cinco) + 18 (3.2, cinco de cinco) + 16 (3.3) = 111.6 h; IAC 0.83. Es el
  segundo corte debajo de 0.95 y el primero debajo de 0.90: el disparador de la
  Actividad 1 pide dos seguidos debajo de 0.90. H4 no se hizo el 08/11; se
  revisa el 14/11.

### Por qué se corrigió la fila del 18/10

Esta tabla decía IAC 1.03 (92.8 ÷ 90) y 8 de 12. La Actividad 3 y el acta de
H3 reportan 0.98 (88.4 ÷ 90) y 7 de 12 (58.3%), que es la medición vigente; la
fila se corrigió el 02/11 para que coincida con los documentos entregados.

### Por qué se corrigió la fila del 11/10

- **CRV, de 58.3% a 0%.** Un RF solo cuenta como verificado cuando pasó la
  prueba con dos cuentas. El 11/10 esa prueba existía pero nunca se había
  ejecutado, así que ningún RF podía contar. La primera corrida fue el 18/10.
- **DSA, de 1 a 2.** El 11/10 había dos defectos de severidad alta sin
  atender, no uno: el 6 (la API no aplicaba las políticas por fila) y el 11
  (el tipo de cambio guardaba `"now()"` como fecha), que se vio ese día y
  después se clasificó como alta.
- **IAC, de 1.13 a 0.80.** Recalculado en la revisión del corte.

## Datos de la suite al 18/10/2026

Base de la fila del 18/10, sobre lo que estaba en `main` al cierre del día:

```
pytest                               ->  219 passed, 1 skipped, 4 xfailed
test_isolation.py contra staging     ->  24 passed
```

(Con lo integrado el 19/10 —defectos 15, 16 y 24— la suite sube a 234;
eso cuenta para el corte del 25/10.)

- **Skipped (1):** `tests/test_isolation.py` en la suite normal, que corre
  sin credenciales. **Sí se ejecutó** aparte, el 18/10, contra staging con
  dos cuentas reales: 24 passed. La primera corrida encontró los defectos 18
  a 21; ninguno fue una fuga de datos.
- **Xfailed (4):** los defectos de analítica 7 a 10, a la espera del acta
  del coach (`docs/decisiones/`).
- **Defectos** (de `docs/defects.md`): 24 registrados; 20 corregidos, 4
  abiertos (7–10, a la espera del acta).
- **CI:** hasta el defecto 22, el workflow nunca llegó a ejecutar una prueba
  (fallaba al arrancar). Los runs anteriores a ese arreglo no son evidencia.

## Datos de la suite al 01/11/2026

Base de la fila del 01/11, sobre lo que estaba en `main` al cierre del día
(PR #21, #22 y front #7 integrados):

```
pytest                               ->  345 passed, 1 skipped, 0 xfailed
test_isolation.py en el CI de main   ->  verde (25 casos, contra producción)
```

- **Xfailed (0):** los defectos 7 a 10 están cerrados con el acta firmada
  (`docs/decisiones/acta-analitica.pdf`); sus pruebas ya son pruebas normales.
- **Skipped (1):** `tests/test_isolation.py` en la suite normal, sin
  credenciales. Corre en el CI de cada PR y de `main`, donde falla si faltan.
- **Producción, 01/11:** defecto 10 con un costo de prueba de $500 por
  semana: $2,214.29 en las cuatro vistas de diciembre. Defectos 7 y 8:
  patrimonio y tendencias cuadran con las filas de `prueba-a`.
- **Defectos** al 01/11 (de `docs/defects.md`): 30 registrados; 29
  corregidos, 1 abierto (30, severidad baja).
- **Corrección del 02/11.** "Patrimonio y tendencias cuadran" era cierto
  solo en parte: la comprobación recalculaba sobre las filas de `prueba-a`,
  y una de ellas era el arrastre de saldo, que no es un gasto. Con eso,
  patrimonio y tendencias cuentan dos veces el mismo dinero (defecto 31).
  Al cierre del 02/11: 31 registrados, 30 corregidos, 1 abierto (30); el 31
  se corrigió el mismo día.

## Cortes del 14/11 (H4) y del 22/11

Medidos el 22/11 sobre lo que había en `main` y en producción en cada fecha.
Regla de valor ganado de la Actividad 3: los paquetes 3.1 y 3.2 por RF
verificado (4.4 h y 3.6 h cada uno); 3.3 a 3.5 al cumplir el criterio de su
entregable; las compuertas al aprobarse.

| Concepto | 14/11 | 22/11 |
|---|---|---|
| Análisis y diseño | 60 | 60 |
| 3.1 (RF01 a RF05) | 17.6 (RF05 fuera, defecto 36) | 22 (RF05 con CP-03 y RF04 tras el defecto 39, los dos el 22/11) |
| 3.2 (RF06 a RF10) | 18 | 18 |
| 3.3 Frontend base | 16 | 16 |
| 3.4 Frontend de analítica | 10 (cinco gráficas el 13/11, RF12 el 14/11) | 10 |
| 3.5 Integración | 0 (faltaban las etiquetas de E5 y E6) | 7 (etiquetas `v1.0-h4` el 22/11) |
| 3.6 H3 y H4 | 2 (H4 aprobado el 14/11) | 2 |
| 4.1 Pruebas funcionales | — | 10: los 14 casos ejecutados con su resultado (13 pasan; CP-11 falla y va a 4.4) |
| 4.2 Pruebas de aislamiento | — | 6: 36 de 36 contra Railway y en el CI, y las 11 pantallas en el navegador con las dos cuentas |
| **VG** | **123.6** | **151** |

- **La Actividad 1 del bloque III reporta otras cifras para el 14/11** (IAC
  0.95 y 12 de 12). Con la regla de arriba no se sostienen: al 14/11 RF05 no
  cumplía (defecto 36, cerrado el 22/11) y E5 y E6 no estaban etiquetados.
- **RF04 el 22/11:** el defecto 39 (sin categorías predefinidas en
  producción) se encontró a las 14:30 y se corrigió y verificó a las 15:20,
  antes de llenar esta fila.
- **Disparador de la Actividad 1** (dos cortes seguidos debajo de 0.90): se
  cumplió con el 08/11 (0.83) y el 14/11 (0.82). Corresponde el plan de
  recuperación revisado con el coach. El 22/11 el IAC sube a 0.92, al
  cerrarse 4.1 y 4.2, todavía debajo de la meta de 0.95.
- **ACP-F** (compuertas firmadas en la fecha de la revisión) no se mide en esta
  tabla; la Actividad 1 la reporta en 50% (2 de 4).

## Datos de la suite al 22/11/2026

```
pytest                               ->  365 passed, 2 skipped
test_frontend_routes.py (frontend)   ->  2 passed
test_isolation.py contra Railway     ->  36 passed
casos_prueba.py contra producción    ->  9 de 10 pasan (CP-11 falla: defecto 37)
pruebas_navegador.py (frontend)      ->  5 de 5 pasan tras corregir el defecto 38; aislamiento en las 11 pantallas
```

- **Skipped (2):** `test_isolation.py` sin credenciales y
  `test_frontend_routes.py` sin el frontend; los dos corren en el CI, donde
  fallan si faltan, y se corrieron aparte el 22/11 (arriba).
- **Defectos** (de `docs/defects.md`): 39 registrados, 38 corregidos, 1
  abierto (37, severidad media).
- **4.1 y 4.2 se ganan completos** porque su entregable está completo: 4.1
  son los resultados de los catorce casos, incluido el que falla (su
  corrección pertenece a 4.4); 4.2 es el aislamiento verificado. La parte "en
  el navegador" de 4.2 la hizo un navegador real manejado por un script,
  con una captura por pantalla y cuenta, no una persona.

## Corte del 29/11/2026

Medido el 29/11 por la mañana, después de correr la suite (abajo), sobre lo
que había en `main` y en producción. Es antes de la sesión de H5, H6 y H7
con el coach, así que ninguna de esas tres compuertas cuenta todavía. Con la
entrega el 30/11 (`docs/decisiones/README.md`), el 29 y el 30/11 no tienen
sesión en la línea base, así que el VP se queda en 180.

| Concepto | Horas | Al 29/11 |
|---|---|---|
| VG al 22/11 | 151 | |
| 4.3 Pruebas de aceptación | 5 | Cinco usuarios, promedio 4.78 (`docs/reporte-pruebas.md`) |
| 4.4 Corrección de defectos | 7 | Bitácora sin defectos abiertos desde el 28/11 (37 y 40 cerrados) |
| 4.5 Reporte y punto de control H5 | 0 de 2 | El E8 está completo, pero H5 no se ha revisado |
| 5.1 Configuración de producción | 0 de 4 | Su criterio incluye el dominio y su certificado: se compra el 30/11 |
| 5.2 Publicación de backend y frontend | 6 | Railway y Vercel en línea; disponibilidad abajo |
| 5.3 Verificación en línea | 4 | Salud y tareas programadas verificadas el 28/11 (`docs/pruebas/verificacion-produccion-2026-11-28.md`) |
| 5.4 Punto de control H6 | 0 de 1 | No se ha revisado |
| 6.1 Documentación técnica | 5 | `docs/arquitectura-operacion.md`, integrada el 28/11 |
| 6.2 Manual de usuario | 4 | `docs/manual-usuario.md`, integrado el 28/11 |
| 6.3 Presentación de resultados | 0 de 4 | El video no está grabado |
| 6.4 Entrega formal y H7 | 0 de 2 | No se ha revisado |
| **VG** | **182** | IAC = 182 ÷ 180 = **1.01** |

- **El IAC pasa de 1.** El VP de la línea base no incluye la fase 6 antes del
  01/12, y 6.1 y 6.2 se terminaron el 28/11. Lo que falta (4.5, 5.1, 5.4, 6.3
  y 6.4) suma 13 h. Al aprobarse H5, H6 y H7, y con el video, se ganan 9 h
  más; 5.1 espera al dominio.
- **Horas reales:** por registrar; las sesiones del 24 al 28/11 se anotan en
  `docs/horas.md` con las horas trabajadas, no con las del plan.
- **Disponibilidad (M5), parcial:** 16 muestras, todas con la API y el
  frontend en 200, del 28/11 a las 15:29 al 29/11 a las 11:35 (hora de
  Juárez): 12 desde la máquina de desarrollo, cada 5 minutos, y 4 corridas
  de `uptime.yml`. **Hay 19 horas sin medir** (la máquina apagada; GitHub no
  corre `uptime.yml` cada 5 minutos). En las muestras, 100%; el periodo no
  alcanza para afirmar el 99% de la meta sobre todo el intervalo.

## Datos de la suite al 29/11/2026

```
pytest                               ->  383 passed, 2 skipped
test_frontend_routes.py (frontend)   ->  2 passed
test_isolation.py contra Railway     ->  36 passed
casos_prueba.py contra producción    ->  10 de 10 pasan (28/11, 15:30)
respaldo semanal (backup.yml)        ->  29/11, verde
verificación del esquema             ->  29/11, verde
```

