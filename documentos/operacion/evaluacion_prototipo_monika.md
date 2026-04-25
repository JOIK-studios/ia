# Evaluación del prototipo compartido: "Monika Neural"

**Fecha:** 2026-04-25  
**Entrada analizada:** prototipo Flask + SQLite + carga de imágenes + red neuronal simple en NumPy.

## Resumen ejecutivo
El prototipo es útil como **prueba de concepto local** para demostrar:
- formulario web,
- persistencia básica en SQLite,
- inferencia binaria con red neuronal pequeña,
- carga de imágenes asociadas a texto.

Sin embargo, no está listo para integrarse tal cual al MVP actual de asistente. Requiere endurecimiento de seguridad, separación por capas y pruebas.

## Aportes que sí podemos reutilizar
1. Flujo de "enseñar" con texto + imagen para capturar datos de usuario.
2. Esquema inicial de tabla `aprendizaje` para memoria multimodal simple.
3. Demostrador de inferencia reproducible (entrada pequeña, salida + confianza).

## Riesgos al integrarlo sin cambios
1. **Seguridad de archivos**: guarda `archivo.filename` directo; falta sanitización y control de extensiones.
2. **Plantilla inline** con `render_template_string`; difícil de mantener y auditar.
3. **Conexión SQLite global** compartida; limita escalado y puede causar bloqueos.
4. **Entrenamiento al arranque** del proceso; no separa entrenamiento vs. inferencia.
5. **Sin autenticación/autorización** en escritura de aprendizaje.
6. **Sin validación robusta** de inputs (tipos, tamaños, límites).

## Propuesta de integración al proyecto actual (sin romper el MVP)

### Paso A — Encapsular como módulo de laboratorio
- Crear módulo `ml_lab.py` con funciones puras de entrenamiento/inferencia.
- Mantenerlo detrás de flag (`ENABLE_ML_LAB=false` por defecto).

### Paso B — Persistencia alineada con el repositorio
- Reutilizar utilidades existentes de base de datos del proyecto.
- Crear migración para tabla `aprendizaje` (si aplica) y evitar conexiones globales.

### Paso C — Endpoint controlado
- Exponer endpoint de laboratorio (`/ml/predict`) separado de `/chat` y `/voice/chat`.
- Validar payload y devolver contrato JSON estable (`ok`, `result`, `confidence`, `error_code`).

### Paso D — Seguridad mínima
- Sanitizar nombres de archivo.
- Limitar tamaño y tipo MIME.
- Guardar fuera de rutas públicas.
- Registrar auditoría de altas en tabla de eventos.

### Paso E — Calidad
- Tests unitarios para `sigmoid`, entrenamiento e inferencia.
- Tests API para endpoint de laboratorio.
- Métricas de latencia/errores del módulo.

## Cómo encaja con el plan por fases
- **Fase 5.1**: solo habilitar inferencia controlada y almacenamiento seguro.
- **Fase 6**: mover entrenamiento pesado a worker/cola.
- **Fase 7**: instrumentar trazas y dashboard del módulo.
- **Fase 8**: proteger endpoints con auth y auditoría completa.

## Decisión recomendada
Integrar el prototipo como **feature experimental** y no como reemplazo del flujo principal del asistente.
