# Gestión del proyecto y marco Scrum — Módulo III

Documento de coordinación ágil del Equipo 3 (Grupo C, Tribu Finanzas).
Responsable: Scrum Master / Project Manager.

## 1. Roles

| Rol | Responsabilidad en el módulo |
|---|---|
| Product Owner | Prioriza el Product Backlog y define la Matriz de Aceptación. |
| Scrum Master / Project Manager | Facilita las ceremonias, gestiona riesgos y dependencias con los Equipos 1 y 2, controla el tablero y el flujo de ramas. |
| Equipo de desarrollo | Backend (Django REST), Frontend (React + TS + MUI), base de datos (Supabase/PostgreSQL), QA y DevOps. |

## 2. Ceremonias

| Ceremonia | Propósito | Evidencia |
|---|---|---|
| Sprint Planning | Seleccionar issues del tablero para el sprint. | Issues asignadas en GitHub Projects. |
| Daily | Qué se hizo, qué se hará, qué bloquea. | Registro o video de la reunión. |
| Sprint Review | Demostrar el incremento al docente / tribu. | Demo de pantallas y endpoints. |
| Retrospectiva | Acordar mejoras del proceso. | Acciones de mejora en el tablero. |

## 3. Definition of Done (DoD)

Una issue se considera terminada cuando:

1. El código está en una rama `feature/*` y se integró a `develop` mediante Pull Request revisado.
2. El CI (build del frontend y pruebas del backend) pasa sin errores.
3. Cumple los criterios de la Matriz de Aceptación definidos por el Product Owner.
4. Respeta las reglas de la tribu: moneda única PEN, `empresa_id` en todas las tablas, solo lectura sobre M1/M2.
5. La documentación afectada (README, diccionario, arquitectura) quedó actualizada.

## 4. Convenciones de Git

- Ramas: `feature/<descripcion>`, `fix/<descripcion>`, `docs/<descripcion>`.
- Commits: `tipo(alcance): descripción` — `feat`, `fix`, `docs`, `test`, `ci`, `refactor`.
- Prohibido el push directo a `main`; `develop` → `main` solo tras la Matriz de Aceptación.

## 5. Gestión de riesgos

| Riesgo | Impacto | Mitigación |
|---|---|---|
| Retraso de los Equipos 1 y 2 en publicar plan de cuentas, presupuesto o saldos cerrados. | Alto: el Módulo III es el último eslabón de la cadena. | Script semilla y simulación de tablas espejo M1/M2 (`database/seeds_simulacion_m1_m2.sql`). |
| Cambios en el esquema unificado de Supabase. | Medio | Consultas aisladas por capa; cambio mínimo al apuntar a las tablas definitivas. |
| Escritura cruzada entre módulos. | Alto: pérdida de trazabilidad. | Solo lectura hacia afuera; escritura exclusiva en tablas `m3_*`. |
| Reportes duplicados o no oficiales en el dashboard. | Alto | Ciclo BORRADOR → VALIDADO → APROBADO y un único APROBADO por empresa, tipo, año y mes. |
