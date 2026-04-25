# Plan por fases (continuación post fase 5)

**Fecha:** 2026-04-25  
**Contexto:** El proyecto reporta avance completado hasta fase 5; este plan propone la ruta de ejecución desde fase 5.1 hacia producción robusta.

## Fase 5.1 — Voz real en producción (1–2 semanas)

### Objetivo
Reemplazar el pipeline mock por integración real de TTS y modulación de voz, manteniendo una arquitectura desacoplada por proveedores.

### Entregables
- Integración de proveedor TTS real (selección por configuración).
- Integración de modulador (MMVC/RVC) detrás de feature flag.
- Contrato de audio definido: sample rate, formato, duración máxima, latencia objetivo.
- Pruebas de regresión de audio básicas.

### Criterio de salida
- Endpoint `/voice/chat` funcional con voz real en entorno de prueba.
- Latencia p95 medida y documentada.
- Smoke tests de voz pasando en CI.

---

## Fase 6 — Escalabilidad operativa (1 semana)

### Objetivo
Preparar la plataforma para carga real y tareas pesadas de audio con procesamiento desacoplado.

### Entregables
- Cola de trabajos para TTS/modulación asíncrona.
- Separación de responsabilidades: API / workers / almacenamiento.
- Estrategia de idempotencia y reintentos con backoff.

### Criterio de salida
- Procesamiento asíncrono estable.
- Reintentos funcionales sin duplicados.
- Métricas de cola (backlog, tiempo medio por job).

---

## Fase 7 — Observabilidad y SLOs (1 semana)

### Objetivo
Observar, detectar y responder a degradaciones antes de impacto alto al usuario.

### Entregables
- Tracing distribuido en flujo principal.
- Dashboard con SLOs mínimos: latencia, error rate, disponibilidad.
- Alertas automáticas por degradación.

### Criterio de salida
- Dashboard operativo para monitoreo diario.
- Alertas con umbrales calibrados (evitar ruido).
- Runbook breve de atención de incidentes.

---

## Fase 8 — Seguridad + Gobierno técnico (1 semana)

### Objetivo
Cerrar riesgos de despliegue y formalizar procesos de release.

### Entregables
- Gestión de secretos por entorno.
- Autenticación y autorización en endpoints críticos.
- Auditoría de eventos sensibles.
- Checklist de release + changelog + Definition of Done por fase.

### Criterio de salida
- Secretos fuera de código y con rotación básica.
- Endpoints críticos protegidos.
- Proceso de release repetible por cualquier miembro del equipo.

---

## Orden recomendado
1. Fase 5.1 (voz real)
2. Fase 6 (escalabilidad)
3. Fase 7 (observabilidad)
4. Fase 8 (seguridad y gobierno)

## Primer sprint sugerido (inicio inmediato)
1. Definir interfaz de proveedor TTS y configuración por entorno.
2. Implementar primer proveedor real detrás de feature flag.
3. Agregar pruebas de contrato para `/voice/chat`.
4. Medir latencia base y publicar dashboard mínimo.
