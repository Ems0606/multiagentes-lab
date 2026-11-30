PRIORIDADES = ("alta", "media", "baja")


def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    if prioridad not in PRIORIDADES:
        raise ValueError(f"Prioridad inválida: {prioridad}")
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea

def filtrar_por_prioridad(tareas, prioridad):
    if prioridad not in PRIORIDADES:
        raise ValueError(f"Prioridad inválida: {prioridad}")
    return [t for t in tareas if t["prioridad"] == prioridad]

def pendientes(tareas):
    return list(tareas)
