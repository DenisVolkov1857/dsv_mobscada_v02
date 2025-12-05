"""Подсистема работы с данными и внешним контроллером."""

from .modbus_client import start_data_updates, stop_data_updates, controller_link

__all__ = ["start_data_updates", "stop_data_updates", "controller_link"]
