# Triage Queue

Aplicación de consola en Python para gestionar una cola de pacientes según su nivel de triaje y su orden de llegada.

## Requisitos

- Python 3.10 o superior

No requiere dependencias externas.

## Ejecución

Desde la raíz del proyecto:

```bash
python3 triage_queue.py
```

## Uso

El programa muestra un menú con las siguientes opciones:

1. Añadir un paciente indicando su nombre y nivel de triaje (`1`, `2` o `3`).
2. Llamar al siguiente paciente.
3. Mostrar el siguiente paciente sin retirarlo de la cola.
4. Mostrar todos los pacientes en orden de atención.
5. Consultar estadísticas por nivel de triaje.
6. Salir del programa.

## Reglas de prioridad

- Nivel `1`: crítico. Se atiende primero.
- Nivel `2`: urgente. Se atiende después de los pacientes críticos.
- Nivel `3`: estándar. Se atiende después de los demás niveles.
- Dentro del mismo nivel, los pacientes se atienden en orden FIFO.

## Prueba rápida

Puedes comprobar la cola sin utilizar el menú interactivo:

```bash
python3 - <<'PY'
from triage_queue import Patient, TriageQueue

queue = TriageQueue()
queue.enqueue(Patient("Ana", 2))
queue.enqueue(Patient("Bruno", 1))
queue.enqueue(Patient("Celia", 1))

assert [patient.name for patient in queue.list_queue()] == ["Bruno", "Celia", "Ana"]
assert queue.dequeue().name == "Bruno"
print(queue.stats())
PY
```

## Diseño

La implementación utiliza un heap de Python y un contador secuencial para garantizar prioridad y FIFO. Consulta [DESIGN.md](DESIGN.md) para más detalles.
