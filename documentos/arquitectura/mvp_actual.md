# Arquitectura actual (MVP)

## Componentes
- **API HTTP**: expone endpoints de salud, chat de texto y chat de voz.
- **Core conversacional**: resuelve prompts y generación de respuesta.
- **Pipeline de voz (mock)**: punto de extensión para TTS/modulación real.
- **Métricas**: contadores básicos para operación inicial.

## Principios de diseño actuales
- Simplicidad primero: flujo síncrono y fácil de depurar.
- Desacople progresivo: preparar separación por módulos antes de escalar.
- Iteración por fases: cada fase agrega capacidad verificable.

## Límites del MVP
- Pipeline de voz aún no productivo (mock).
- Escalado horizontal sin estrategia explícita de colas/workers.
- Seguridad y políticas de acceso aún en nivel básico.
