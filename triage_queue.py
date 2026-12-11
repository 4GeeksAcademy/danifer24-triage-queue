from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from heapq import heappop, heappush
from itertools import count


@dataclass
class Patient:
    name: str
    triage_level: int
    arrived_at: datetime | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("El nombre del paciente no puede estar vacío")

        if self.triage_level not in (1, 2, 3):
            raise ValueError("El nivel de triaje debe ser 1, 2 o 3")

        self.name = self.name.strip()
        if self.arrived_at is None:
            self.arrived_at = datetime.now()


class TriageQueue:
    def __init__(self) -> None:
        self._heap: list[tuple[int, int, Patient]] = []
        self._arrival_sequence = count()

    def enqueue(self, patient: Patient) -> None:
        if not isinstance(patient, Patient):
            raise ValueError("Solo se pueden encolar objetos Patient")

        heappush(
            self._heap,
            (patient.triage_level, next(self._arrival_sequence), patient),
        )

    def dequeue(self) -> Patient:
        if not self._heap:
            raise IndexError("La cola de triaje está vacía")
        return heappop(self._heap)[2]

    def peek(self) -> Patient:
        if not self._heap:
            raise IndexError("La cola de triaje está vacía")
        return self._heap[0][2]

    def list_queue(self) -> list[Patient]:
        return [entry[2] for entry in sorted(self._heap)]

    def stats(self) -> dict[int, int]:
        result = {1: 0, 2: 0, 3: 0}
        for _, _, patient in self._heap:
            result[patient.triage_level] += 1
        return result


def format_patient(patient: Patient) -> str:
    arrival = patient.arrived_at.strftime("%Y-%m-%d %H:%M:%S")
    return f"{patient.name} (nivel {patient.triage_level}, llegada: {arrival})"


def main() -> None:
    queue = TriageQueue()

    while True:
        print("\nTriage Queue")
        print("1. Añadir paciente")
        print("2. Llamar al siguiente paciente")
        print("3. Ver siguiente paciente")
        print("4. Ver la cola actual")
        print("5. Ver estadísticas")
        print("6. Salir")

        option = input("Elige una opción: ").strip()

        if option == "1":
            name = input("Nombre del paciente: ").strip()
            try:
                triage_level = int(input("Nivel de triaje (1-3): ").strip())
                queue.enqueue(Patient(name=name, triage_level=triage_level))
                print("Paciente añadido correctamente.")
            except (TypeError, ValueError) as error:
                print(f"Error: {error}")

        elif option == "2":
            try:
                print(f"Siguiente paciente: {format_patient(queue.dequeue())}")
            except IndexError as error:
                print(f"Error: {error}")

        elif option == "3":
            try:
                print(f"Siguiente paciente: {format_patient(queue.peek())}")
            except IndexError as error:
                print(f"Error: {error}")

        elif option == "4":
            patients = queue.list_queue()
            if not patients:
                print("La cola está vacía.")
            else:
                print("Pacientes en orden de atención:")
                for position, patient in enumerate(patients, start=1):
                    print(f"{position}. {format_patient(patient)}")

        elif option == "5":
            statistics = queue.stats()
            print(
                f"Nivel 1: {statistics[1]} | "
                f"Nivel 2: {statistics[2]} | "
                f"Nivel 3: {statistics[3]}"
            )

        elif option == "6":
            print("Saliendo del programa...")
            break

        else:
            print("Error: introduce una opción del 1 al 6")


if __name__ == "__main__":
    main()
