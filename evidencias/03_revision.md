El código proporcionado cumple con los requisitos solicitados:

1. **Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError.**
   - Los métodos `agregar` y `filtrar_por_prioridad` validan la prioridad proporcionada. Si se proporciona una prioridad inválida, se lanza un `ValueError`.

2. **Crear filtrar_por_prioridad(tareas, prioridad). Conservar agregar(tareas, titulo) y pendientes(tareas).**
   - El método `filtrar_por_prioridad` se implementa correctamente y se conservan los métodos `agregar` y `pendientes`.

3. **Agregar pruebas válidas, inválidas y de regresión.**
   - Se han implementado varias pruebas:
     - Pruebas de validación de título vacío.
     - Pruebas para la prioridad por defecto y validas.
     - Pruebas para prioridades inválidas.
     - Pruebas para el filtrado de tareas por prioridad.
     - Pruebas para la regresión de la API antigua.

El resultado de las pruebas muestra que el código funciona correctamente para los requisitos solicitados.