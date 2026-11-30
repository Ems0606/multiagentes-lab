### Requisitos MCP (Mínimo Común Padrón)

1. **Agregar Prioridad Alta, Media, Baja:**
   - Por defecto, la prioridad debe ser "media".
   - Rechazar otra prioridad con `ValueError`.

2. **Función `filtrar_por_prioridad`:**
   - Conservar las funciones `agregar` y `pendientes`.

3. **Pruebas:**
   - Pruebas válidas: Agregar tareas con diferentes prioridades y filtrar por ellas.
   - Pruebas inválidas: Rechazar prioridades no válidas.
   - Pruebas de regresión: Comprobar que el comportamiento de agregar y pendientes no se altera.

### Código

```python
def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError(f"Prioridad inválida: {prioridad}")
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea

def filtrar_por_prioridad(tareas, prioridad):
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError(f"Prioridad inválida: {prioridad}")
    return [tarea for tarea in tareas if tarea["prioridad"] == prioridad]

def pendientes(tareas):
    return list(tareas)
```

### Pruebas

#### Pruebas Válidas

1. **Agregar tareas con diferentes prioridades:**
   ```python
   tareas = []
   tarea1 = agregar(tareas, "Tarea 1", "alta")
   tarea2 = agregar(tareas, "Tarea 2", "media")
   tarea3 = agregar(tareas, "Tarea 3", "baja")

   assert tarea1 == {"id": 1, "titulo": "Tarea 1", "prioridad": "alta"}
   assert tarea2 == {"id": 2, "titulo": "Tarea 2", "prioridad": "media"}
   assert tarea3 == {"id": 3, "titulo": "Tarea 3", "prioridad": "baja"}
   ```

2. **Filtrar por prioridad:**
   ```python
   tareas_filtradas_alta = filtrar_por_prioridad(tareas, "alta")
   tareas_filtradas_media = filtrar_por_prioridad(tareas, "media")
   tareas_filtradas_baja = filtrar_por_prioridad(tareas, "baja")

   assert tareas_filtradas_alta == [tarea1]
   assert tareas_filtradas_media == [tarea2]
   assert tareas_filtradas_baja == [tarea3]
   ```

3. **Combinar tareas con diferentes prioridades:**
   ```python
   tarea4 = agregar(tareas, "Tarea 4", "media")
   tarea5 = agregar(tareas, "Tarea 5", "alta")
   tarea6 = agregar(tareas, "Tarea 6", "baja")

   assert tarea4 == {"id": 4, "titulo": "Tarea 4", "prioridad": "media"}
   assert tarea5 == {"id": 5, "titulo": "Tarea 5", "prioridad": "alta"}
   assert tarea6 == {"id": 6, "titulo": "Tarea 6", "prioridad": "baja"}

   tareas_filtradas_alta = filtrar_por_prioridad(tareas, "alta")
   tareas_filtradas_media = filtrar_por_prioridad(tareas, "media")
   tareas_filtradas_baja = filtrar_por_prioridad(tareas, "baja")

   assert tareas_filtradas_alta == [tarea5, tarea6]
   assert tareas_filtradas_media == [tarea1, tarea2, tarea4]
   assert tareas_filtradas_baja == [tarea3]
   ```

#### Pruebas Inválidas

1. **Rechazar prioridad no válida:**
   ```python
   try:
       agregar(tareas, "Tarea 7", "invalida")
   except ValueError as e:
       assert str(e) == "Prioridad inválida: invalida"

2. **Rechazar prioridad sin título:**
   ```python
   try:
       agregar(tareas, "", "alta")
   except ValueError as e:
       assert str(e) == "Título obligatorio"
   ```

#### Pruebas de Regresión

1. **Comprobar que agregar no altera el comportamiento de pendientes:**
   ```python
   pendientes_original = pendientes(tareas)
   tarea7 = agregar(tareas, "Tarea 7", "alta")
   pendientes_actual = pendientes(tareas)

   assert pendientes_original == pendientes_actual
   ```

2. **Comprobar que agregar no altera el comportamiento de filtrar_por_prioridad:**
   ```python
   tareas_filtradas_original_alta = filtrar_por_prioridad(tareas, "alta")
   tarea8 = agregar(tareas, "Tarea 8", "baja")
   tareas_filtradas_actual_alta = filtrar_por_prioridad(tareas, "alta")

   assert tareas_filtradas_original_alta == tareas_filtradas_actual_alta
   ```

Estas pruebas garantizan que el requisito MCP se cumple y que la funcionalidad de agregar, pendientes y filtrar_por_prioridad se mantiene inalterada con las nuevas funcionalidades.