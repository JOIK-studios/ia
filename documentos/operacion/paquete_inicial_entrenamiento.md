# Paquete inicial de entrenamiento (v1)

**Fecha:** 2026-04-25

## Objetivo
Tener un set base, pequeño y limpio, para arrancar ciclos de entrenamiento/evaluación sin romper el MVP.

## Archivo incluido
- `data/training_seed_v1.jsonl`

## Estructura de cada registro
```json
{"texto":"...","intencion":"...","respuesta_esperada":"..."}
```

## Cobertura de intenciones (v1)
- `saludo`
- `ayuda`
- `crear_cliente`
- `listar_clientes`
- `registrar_historial`
- `ver_historial`
- `fallback`

## Reglas para aportar nuevos ejemplos
1. Mantener lenguaje real de usuario (faltas, variaciones, frases cortas).
2. No incluir datos personales reales.
3. Cada intención nueva debe tener mínimo 20 ejemplos antes de usarla en producción.
4. Revisar balance de clases para evitar sesgo fuerte.

## Cómo usar este seed
1. Validar que cada línea sea JSON válido.
2. Revisar conteo por intención.
3. Entrenar/probar en entorno experimental.
4. Agregar ejemplos solo de los casos donde el modelo falle.

## Próximo incremento recomendado
- Subir de 42 a 150-300 ejemplos curados.
- Añadir variantes con ruido (ortografía, abreviaturas, spanglish).
- Versionar dataset por fecha (`training_seed_v2_YYYYMMDD.jsonl`).
