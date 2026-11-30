import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad

class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)
    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    # --- pruebas nuevas de prioridad ---
    def test_prioridad_por_defecto_media(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["prioridad"], "urgente")

    def test_prioridades_validas(self):
        tareas = []
        for p in ("alta", "media", "baja"):
            self.assertEqual(agregar(tareas, "Tarea " + p, p)["prioridad"], p)

    def test_prioridad_invalida(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Leer", "urgente")
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad(self):
        tareas = []
        a = agregar(tareas, "A", "alta")
        agregar(tareas, "B", "baja")
        c = agregar(tareas, "C", "alta")
        self.assertEqual(filtrar_por_prioridad(tareas, "alta"), [a, c])
        self.assertEqual(filtrar_por_prioridad(tareas, "media"), [])

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")

    # --- regresión de la API antigua ---
    def test_regresion_pendientes_devuelve_copia(self):
        tareas = []
        agregar(tareas, "Leer")
        copia = pendientes(tareas)
        self.assertEqual(copia, tareas)
        self.assertIsNot(copia, tareas)

if __name__ == "__main__":
    unittest.main()
