"""Утилиты фонового опроса блокирующих функций."""

# Background polling utilities
from queue import Empty, Queue
from threading import Event, Thread
from typing import Any, Callable, Optional, Tuple


class BackgroundPoller:
    """Запускает блокирующую функцию в отдельном потоке и хранит свежий результат."""

    def __init__(self, interval_ms: int, worker: Callable[[], Any]):
        """Сконфигурировать опросчик с интервалом в миллисекундах и рабочей функцией."""
        self._interval = max(10, interval_ms) / 1000.0
        self._worker = worker
        self._queue: Queue[Any] = Queue()
        self._stop_event = Event()
        self._thread: Optional[Thread] = None

    def start(self) -> None:
        """Создать поток, если он неактивен, и начать опрос."""
        if self._thread and self._thread.is_alive():
            return
        self._stop_event.clear()
        self._thread = Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        """Остановить поток и очистить результаты."""
        self._stop_event.set()
        self._thread = None
        self._drain_queue()

    def get_latest(self) -> Tuple[bool, Any]:
        """Вернуть последнее доступное значение, если оно есть."""
        latest = None
        has_value = False
        while True:
            try:
                latest = self._queue.get_nowait()
                has_value = True
            except Empty:
                break
        return has_value, latest

    def _run(self) -> None:
        """Главный цикл потокового опроса."""
        while not self._stop_event.is_set():
            payload = self._worker()
            self._queue.put(payload)
            self._stop_event.wait(self._interval)

    def _drain_queue(self) -> None:
        """Удалить накопленные элементы из очереди, чтобы не переполнять память."""
        while True:
            try:
                self._queue.get_nowait()
            except Empty:
                break
