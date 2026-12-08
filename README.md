# cajero-automatico
# Cajero Automático Simulado

Proyecto de **Lógica de Programación** (Aprendizaje Autónomo 2), hecho en Python.

## Funcionalidades
- Validación de PIN con máximo de 3 intentos
- Consultar saldo
- Depositar y retirar (con validación de fondos y de entradas)
- Historial de movimientos
- Menú que se repite hasta que el usuario sale

## Estructuras utilizadas
- **Condicionales:** `if / elif / else` (menú, fondos suficientes, PIN)
- **Bucles:** `while` (menú, PIN, validación de montos) y `for` (historial)
- **Funciones:** cada funcionalidad está separada para mantener el código ordenado

## Cómo ejecutar
```bash
python cajero.py
```
PIN de prueba: `1234`

## Diagrama de flujo

```mermaid
flowchart TD
    A([Inicio]) --> B[/Ingresar PIN/]
    B --> C{¿PIN correcto?}
    C -- No --> D{¿Quedan intentos?}
    D -- Sí --> B
    D -- No --> E[Tarjeta bloqueada]
    E --> Z([Fin])
    C -- Sí --> F[Mostrar menú]
    F --> G[/Elegir opción/]
    G --> H{Opción}
    H -- 1 --> I[Consultar saldo] --> F
    H -- 2 --> J[/Monto a depositar/] --> K[Sumar al saldo y guardar en historial] --> F
    H -- 3 --> L[/Monto a retirar/] --> M{¿Monto <= saldo?}
    M -- Sí --> N[Restar saldo y guardar en historial] --> F
    M -- No --> O[Fondos insuficientes] --> F
    H -- 4 --> P[Mostrar historial] --> F
    H -- 5 --> Z
    H -- Otra --> Q[Opción inválida] --> F
```

## Posibles mejoras
- Guardar el saldo y el historial en un archivo
- Varios usuarios con distintos PIN
- Cambio de PIN
