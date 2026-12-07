# Portfolio OS

[![CI](https://github.com/manueldiazcoder/portafolio/actions/workflows/ci.yml/badge.svg)](https://github.com/manueldiazcoder/portafolio/actions/workflows/ci.yml)

> **English:** [README.md](README.md)

Un plan documentado para construir un portafolio que destaque por **diseño, experiencia y funcionalidades**.

**Método:** Scrum, adaptado a una sola persona, ejecutado en **Jira**.
**Revisores:** un panel fijo de expertos (reclutador, hiring manager, diseñador de producto, diseñador de ingeniería, psicólogo, especialista en accesibilidad, SEO/analytics, redactor).

**La regla de este repo:** los documentos son la fuente de verdad, Jira es la capa de ejecución, y cada sprint termina con evidencia que se puede señalar.

---

## Estado — 2026-12-04

| Campo | Valor |
|---|---|
| Fase | **Sprint 1 — Fundación (activo)** |
| Duración del sprint | 1 semana (lun → vie) |
| Ventana del Sprint 1 | Lun 2026-11-16 → **Vie 2026-12-11 18:00** (fecha extendida el 2026-12-04) |
| Capacidad | 20 puntos por sprint (40 h/semana) |
| Progreso del Sprint 1 | **2 de 7 historias hechas** · 0 en curso · 15 puntos restantes |
| Clave del proyecto en Jira | `POR` — 91 issues (14 épicas + 77 ítems, 221 pts), tablero verificado 2026-11-15 |
| Idioma del contenido | Inglés (ADR-010) — este README es la única excepción |

### Dónde estamos

| Sprint | Enfoque | Estado |
|---|---|---|
| **S0** | Descubrimiento: posicionamiento, audiencia, requisitos, stack | 🟡 en curso |
| S1 | Fundación: tipografía, color, tokens, repo, deploy | ⬜ siguiente |
| S2 | Primera sección: hero, índice de trabajos, un caso real | ⬜ |
| S3 | Profundidad de casos: decisiones, métricas, reflexión | ⬜ |
| S4 | Interacción firma | ⬜ |
| S5 | Ruta del reclutador y pulido de contenido | ⬜ |
| S6 | Pasada de calidad: accesibilidad y rendimiento | ⬜ |
| S7 | Preparación de lanzamiento: SEO, analytics, cross-browser | ⬜ |
| S8 | Lanzamiento | ⬜ |
| S9 | Buffer, luego v1.1 | ⬜ |

### Aprobaciones

| # | Decisión | Estado |
|---|---|---|
| 1 | El mensaje | ⬜ pendiente (titular apartado, ver abajo) |
| 2 | La audiencia | ⬜ pendiente |
| 3 | Tecnología | ✅ Next.js, SSR disponible por ruta |
| 4 | Estándar de calidad | ⬜ pendiente |
| 5 | Ritmo | ✅ Sprints de una semana |

### Siguiente acción

**POR-44** — deploys de preview y producción (3 pts). El roadmap lo tenía para el martes 8, pero POR-43 cerró el viernes 4, así que se puede adelantar al lunes 7 y ganar margen para **POR-23** (5 pts), la historia más riesgosa del sprint, el miércoles. Historial de defectos en `docs/sprints/jira-board-verification.md`.

> **Nota:** el titular de la portada es la historia **P-020**, programada para el Sprint 2. Está apartado a propósito. Es más fácil escribirlo cuando ya existen los casos de estudio y hay evidencia que señalar.

---

## Lee en este orden

| # | Documento | Qué responde | Frecuencia de actualización |
|---|---|---|---|
| 1 | [`docs/00-project-charter.md`](docs/00-project-charter.md) | Por qué existe, qué significa "terminado", qué queda fuera | Una vez, luego en cada cambio de fase |
| 2 | [`docs/01-product-vision.md`](docs/01-product-vision.md) | Para quién es, qué lo hace distinto, qué nunca será | Una vez, revisado en Sprint 0 |
| 3 | [`docs/02-expert-panel.md`](docs/02-expert-panel.md) | Qué juzga cada experto en los primeros 30 segundos, y sus alertas | Referencia durante las revisiones |
| 4 | [`docs/15-requirements.md`](docs/15-requirements.md) | Qué exigen los cinco expertos, dónde chocan y cómo se resuelve | Firmado una vez, enmendado en refinement |
| 5 | [`docs/03-scrum-playbook.md`](docs/03-scrum-playbook.md) | Cómo funciona Scrum de verdad en un proyecto de una persona | Referencia cada sprint |
| 6 | [`docs/04-jira-setup.md`](docs/04-jira-setup.md) | Configuración exacta de Jira, JQL, automatización, importación CSV | Una vez, luego cuando el flujo duela |
| 7 | [`docs/05-backlog.md`](docs/05-backlog.md) | Épicas, historias de usuario, criterios de aceptación, estimaciones | Cada sesión de refinement |
| 8 | [`docs/06-roadmap.md`](docs/06-roadmap.md) | Plan sprint por sprint y estrategia de release | Cada planificación de sprint |
| 9 | [`docs/07-definition-of-done.md`](docs/07-definition-of-done.md) | Las puertas de calidad sin las que nada se envía | Referencia durante las revisiones |
| 10 | [`docs/08-metrics-and-experiments.md`](docs/08-metrics-and-experiments.md) | Cómo sabrás que funciona y qué probarás | Mensual después del lanzamiento |
| 11 | [`docs/09-risk-register.md`](docs/09-risk-register.md) | Qué puede descarrilar esto y el disparador de cada mitigación | Cada revisión |
| 12 | [`docs/10-decision-log.md`](docs/10-decision-log.md) | Por qué se tomaron las decisiones, una página cada una | Cuando se toma una decisión |
| 13 | [`docs/11-content-templates.md`](docs/11-content-templates.md) | Formatos de caso de estudio, Acerca de y alineación con el CV | Al escribir contenido |
| 14 | [`docs/12-design-brief.md`](docs/12-design-brief.md) | Principios visuales, reglas de movimiento y el "presupuesto de wow" | Sprint 0, luego congelado para v1 |
| 15 | [`docs/14-engineering-plan.md`](docs/14-engineering-plan.md) | Stack, estructura del repo, modelo de contenido, presupuestos, pruebas | Sprint 1 |
| 16 | [`docs/sprints/sprint-0.md`](docs/sprints/sprint-0.md) | Plan día por día del sprint en el que estás ahora | Diario |
| 17 | [`docs/13-fact-base.md`](docs/13-fact-base.md) | Cada dato que afirma el sitio y la fuente de cada uno | Cuando cambia un dato |
| 18 | [`tools/jira-import/backlog.csv`](tools/jira-import/backlog.csv) | Backlog importable para Jira | Regenerado desde `docs/05-backlog.md` |

---

## Cómo usarlo en la práctica

1. **Lunes, 9:00 — Planificación del sprint (60–90 min).** Elige las historias que quepan en la meta. Muévelas de Backlog a Seleccionado en Jira. Escribe la meta del sprint en una sola frase.
2. **Diario, 5–10 min.** Responde tres preguntas en comentarios de Jira o en una nota: qué se movió, qué está bloqueado, qué sigue.
3. **Miércoles — Refinement (45 min).** Prepara el siguiente sprint. Nada entra a un sprint sin cumplir la Definition of Ready.
4. **Viernes — Review + Retro (60 min).** Muestra el incremento a ti mismo, corre la lista de verificación del panel de experto, registra decisiones, luego inspecciona el proceso y elige una mejora.
5. **Cualquier día — Decisión.** Si cuesta más de un día de trabajo o es difícil de revertir, escribe una entrada en `docs/10-decision-log.md` antes de construirlo.

---

## Leyenda de marcadores

| Marcador | Significado |
|---|---|
| `[TBD]` | Vacío deliberado. Se llena en el Sprint 0. |
| `[YOUR NAME]` | Dato personal aún sin capturar. |
| `⚠️ ASSUMPTION` | Algo tratado como cierto hasta validarlo. Se revisa en refinement. |

Busca `[TBD]` antes de cada planificación de sprint; uno sin resolver en una historia significa que la historia no está Ready.

---

## Definición de "especial" (un párrafo)

Un portafolio es especial cuando un desconocido puede (1) decir quién eres en menos de 10 segundos, (2) ver tres piezas de trabajo con decisiones reales y resultados medibles, y (3) sentir que el oficio del sitio en sí es prueba de la habilidad que se afirma. **Diseño**, **experiencia** y **funcionalidades** no son tres pistas separadas — son tres formas de probar la misma afirmación. Por eso este plan tiene un presupuesto de una interacción firma, tres casos de estudio profundos, y un piso duro de accesibilidad y rendimiento.
