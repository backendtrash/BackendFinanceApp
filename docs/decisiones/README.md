# Decisiones

Actas firmadas que deciden algo que el código no puede decidir solo.

| Archivo | Decide | Estado |
|---|---|---|
| `acta-analitica.pdf` | El valor correcto de los cálculos de analítica, defectos 7 a 10 | Firmada. Opción A en los cuatro |

## Fechas del acta de analítica

| Qué | Fecha |
|---|---|
| Emitida (según el acta) | 18/10/2026 |
| Decisión y revisión con el coach, en H3 | 23/10/2026 |
| Fecha escrita junto a la firma | 23/10/2026 |
| Foto de la página firmada recibida | 27/10/2026 |
| Entra al repositorio | 01/11/2026 |

El PDF son las páginas del acta con las decisiones marcadas; su última
página es la foto de la página firmada. La foto se guardó sin sus metadatos
de cámara.

## Cómo se usa

1. Lo que el código no puede decidir solo se presenta al coach como acta,
   con las opciones, un ejemplo de cada una y una recomendación.
2. El coach marca una opción y firma. El acta firmada se guarda aquí.
3. Solo entonces se cierra el defecto. Su prueba en
   `tests/test_analytics_calcs.py` deja de ser `xfail`, y `docs/defects.md`
   registra el cierre con la fecha en que el acta entra al repositorio y el
   commit de la corrección.

Las pruebas `xfail` llevan `raises=AssertionError`: solo cuentan como fallo
esperado si falla la aserción del defecto, y no cualquier otro error.

Las actas de los puntos de control están en `docs/hitos/`.

## Studio JJPT y Studio A

Son la misma empresa. Studio JJPT es su nombre legal y es el que aparece como
responsable en el aviso de privacidad (`/privacidad`). Studio A es el nombre
con el que los documentos del curso (Evidencias, actividades y actas) se
refieren al cliente del proyecto. Registrado el 13/11/2026 (defecto 34).

## Fecha de entrega: 30/11/2026, no 07/12

Registrado el 28/11/2026.

**Qué pasó:** el plan de cierre ponía la entrega final, con H7, el 07/12.
El 28/11 se aclaró que fue un error de cálculo: la entrega es el **lunes
30/11**.

**Qué cambia:**

| | Plan anterior | Ahora |
|---|---|---|
| H7 y carta de la empresa | 07/12 | Antes de la entrega, el 29 o el 30/11, según la disponibilidad del coach |
| Cronometraje del cierre mensual (M6) | 01 al 03/12, con noviembre cerrado | 29/11, con noviembre hasta ese día. Falta un día del mes; se dice así en el resultado |
| Video del pitch | 05/12 | 29/11 |
| Disponibilidad (M5) | Del 28/11 al 07/12 | Lo que se alcance a medir hasta la entrega, con su periodo exacto |
| Dominio propio | 26/11 | Se compra el 30/11; si no resuelve antes de la entrega, queda pendiente |
| Horas | 195 al 07/12 | Las que se trabajen de verdad hasta el 30/11 |

**Lo que ya estaba hecho de las semanas 13 y 14:** E10 (documento de
arquitectura y operación) y el manual de usuario se integraron el 28/11.

**Cómo se mide el avance:** el valor planeado (VP) sigue siendo el de la
línea base. El 29 y el 30/11 no tenían sesión en el plan, así que el VP se
queda en 180 h. Lo que se adelante de la semana 13 se gana cuando su
entregable esté completo, como siempre; no se adelanta valor planeado para
que el IAC se vea mejor.

