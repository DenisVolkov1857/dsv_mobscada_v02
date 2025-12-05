"""Запуск приложения мониторинга."""
from tkinter import Tk

from monitor.ui import MonitorUI
from monitor.ui import constants


def run_app():
    """Создать окно Tk и запустить интерфейс мониторинга."""
    window = Tk()
    window.title(constants.WINDOW)
    window.geometry("400x236")

    ui = MonitorUI(window)
    ui.run()

    window.mainloop()
