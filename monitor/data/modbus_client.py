"""Загрузка данных Modbus и управление циклом опроса."""

# DATA LOAD AND PROCESSING
from dataclasses import dataclass
from typing import Optional, Sequence, Tuple

import modbus_tk.modbus_tcp as modbus_tcp

from monitor.config import get_config
from monitor.data.poller import BackgroundPoller


@dataclass
class PollResult:
    """Результат одной итерации опроса контроллера."""

    ok: bool
    values: Optional[Sequence[float]] = None
    error: Optional[str] = None


_config = get_config()

master = modbus_tcp.TcpMaster(host=_config.modbus.host, port=_config.modbus.port)
master.set_timeout(float(_config.modbus.timeout))

POLL_INTERVAL_MS = int(_config.modbus.poll_interval_ms)
DISPATCH_INTERVAL_MS = int(_config.modbus.dispatch_interval_ms)

updateFlag = False
_data_poller: Optional[BackgroundPoller] = None
_dispatch_job = None
_window_ref = None


def controller_link() -> PollResult:
    """Выполнить однократный запрос Modbus и вернуть его результат."""

    try:
        get_regs: Tuple[float, ...] = master.execute(
            slave=1,
            function_code=3,
            starting_address=8000,
            quantity_of_x=6,
            data_format='>fff'
        )
        print("userConnection successful")
        return PollResult(ok=True, values=get_regs)

    except Exception as error:
        print("userConnection failed:", error)
        return PollResult(ok=False, error=str(error))


def start_data_updates(callback, window) -> None:
    """Запустить асинхронный опрос и диспетчеризацию в главный поток."""
    global updateFlag, _data_poller
    if updateFlag:
        return

    if _data_poller is None:
        _data_poller = BackgroundPoller(POLL_INTERVAL_MS, controller_link)

    updateFlag = True
    _data_poller.start()
    _schedule_dispatch(callback, window)


def stop_data_updates() -> None:
    """Остановить опрос и отменить отложенные задачи Tk."""
    global updateFlag, _dispatch_job, _window_ref
    updateFlag = False

    if _window_ref and _dispatch_job:
        try:
            _window_ref.after_cancel(_dispatch_job)
        except Exception:
            pass
        finally:
            _dispatch_job = None

    if _data_poller:
        _data_poller.stop()


def data_processor(callback, window) -> None:
    """Адаптер для старого API `data_processor`."""
    start_data_updates(callback, window)


def _schedule_dispatch(callback, window) -> None:
    """Поддерживать периодическую доставку данных в обработчик Tk."""
    global _dispatch_job, _window_ref
    _window_ref = window

    def dispatcher():
        global _dispatch_job
        if not updateFlag or _data_poller is None:
            _dispatch_job = None
            return

        has_value, payload = _data_poller.get_latest()
        if has_value:
            callback(payload)

        _dispatch_job = window.after(DISPATCH_INTERVAL_MS, dispatcher)

    _dispatch_job = window.after(0, dispatcher)
