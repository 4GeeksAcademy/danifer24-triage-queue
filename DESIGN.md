# Nota de diseño

## Estructura de datos

He elegido un `heap` mediante el módulo `heapq` de Python. Cada entrada contiene:

1. el nivel de triaje;
2. un contador FIFO;
3. el objeto `Patient`.

Los niveles son números del `1` al `3`, por lo que el menor nivel tiene mayor prioridad. El contador garantiza que, dentro del mismo nivel, el primer paciente en llegar sea atendido primero. Esta estructura evita reordenar toda la cola al insertar un paciente crítico.

## Operaciones

- `enqueue`: inserta una entrada con complejidad promedio $O(\log n)$.
- `dequeue`: elimina la entrada con mayor prioridad en $O(\log n)$.
- `peek`: consulta la raíz del heap en $O(1)$.
- `list_queue`: crea una lista ordenada sin modificar la cola en $O(n \log n)$.
- `stats`: recorre las entradas actuales en $O(n)$.

Una lista sería más fácil de implementar, pero una inserción crítica podría obligar a desplazar todos los pacientes. Tres colas separadas (`deque`) también serían válidas, pero requerirían elegir explícitamente la cola activa y mantener el FIFO dentro de cada nivel.

## Mutación concurrente

Si varios workers acceden a la cola al mismo tiempo, cada operación debe protegerse con un `Lock` o `RLock`. El bloqueo debe cubrir tanto `heappush` como `heappop`, además del contador FIFO, para evitar intercalaciones inconsistentes entre dos pacientes simultáneos.

Por ejemplo, si un worker extrae un paciente crítico mientras otro lo añade, el lock garantiza una única operación observable a la vez. El nuevo paciente aparece correctamente antes que los niveles `2` y `3`, aunque haya llegado durante el procesamiento. En una aplicación real, esta cola debe mantenerse como un único recurso compartido con un bloqueo alrededor de todas las mutaciones.
