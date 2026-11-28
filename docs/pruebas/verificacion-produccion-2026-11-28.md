# Verificación de producción, 28/11/2026

Antes de la sesión de H5 y H6. Horas de Juárez (UTC−7).

## Hecho desde la red de desarrollo

| Qué | Resultado | Hora | Evidencia |
|---|---|---|---|
| Punto de salud de la API | `200 {"status":"healthy","app":"BackendFinance API","version":"0.1.0"}` | 15:22 | `curl https://backendfinanceapp-production.up.railway.app/health` |
| Frontend | `200`, certificado `*.vercel.app` de Google Trust Services, vigente hasta el 29/01/2027 | 15:22 | `openssl s_client` contra `frontend-finance-app.vercel.app` |
| Planificador | Corriendo, con sus tres tareas: recurrentes 00:00, tasas de cambio 06:00 y alertas de presupuesto 08:00 (UTC); siguiente corrida el 29/11 | 15:20 | `GET /scheduler` |
| Tasas de cambio | Actualizadas el 28/11 (US$1 = $19.627085) | 15:30 | CP-03 de la corrida de `casos-funcionales.md` |
| Recurrentes y alertas | Generan y avanzan (CP-08, CP-09); la alerta se registra al 82% (CP-07) | 15:30 | `casos-funcionales.md`, corrida del 28/11 |
| Último respaldo semanal | Corrida #12, 22/11, verde | — | [Actions, run 45045516186](https://github.com/backendtrash/BackendFinanceApp/actions/runs/45045516186) |
| Última verificación del esquema | Corrida #15, 22/11, verde | — | [Actions, run 45076289721](https://github.com/backendtrash/BackendFinanceApp/actions/runs/45076289721) |
| Corrección del defecto 40 en producción | El enlace "Help · user guide" está en el JavaScript que sirve Vercel | 15:25 | Búsqueda del texto en `/assets/index-*.js` |
| Casos por la API | 10 de 10 pasan, incluido CP-11 (409 ms de media) | 15:30 | `casos-funcionales.md` |

El respaldo y la verificación del esquema corren cada semana. La corrida del
29/11 se anota en el corte de ese día.

## Pendiente

| Qué | Por qué falta |
|---|---|
| Revisión desde un teléfono con datos móviles, fuera de la red de desarrollo | Se hace a mano, con captura y hora |
| Frontend en el dominio propio, con candado | El dominio todavía no se compra: se compra el lunes 30/11; después se apunta a Vercel y se revisa el certificado |
| Disponibilidad (M5) | `uptime.yml` está activo desde el 28/11, pero GitHub solo lo había corrido una vez a las 15:20, no cada 5 minutos. Ver `docs/kpis.md` en el corte del 29/11 |
