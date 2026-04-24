# Próximos pasos recomendados (fase 5.1 en adelante)

## 1) Voz productiva
- Integrar TTS real y capa de modulación.
- Definir contrato de calidad de audio (latencia, bitrate, formato).
- Crear pruebas de regresión de audio.

## 2) Escalabilidad
- Introducir cola de trabajos para tareas pesadas.
- Separar API, workers y almacenamiento por responsabilidad.
- Definir estrategia de idempotencia y reintentos.

## 3) Observabilidad
- Agregar tracing distribuido.
- Dashboard con SLOs (latencia, error rate, disponibilidad).
- Alertas automáticas por degradación.

## 4) Seguridad
- Gestión de secretos por entorno.
- Autenticación y autorización para endpoints críticos.
- Auditoría de eventos sensibles.

## 5) Gobierno técnico
- Checklist de release.
- Convenciones de documentación y changelog.
- Criterios de salida por fase (Definition of Done).
