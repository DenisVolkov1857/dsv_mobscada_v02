"""Логика управления индикаторами состояния."""

from dataclasses import dataclass
from tkinter import Canvas

from monitor.ui import constants


@dataclass
class IndicatorSet:
    """Группа индикаторов состояния обмена данными."""

    canvas: Canvas
    stat_indicator: int
    data_indicator: int

    def set_status(self, status: int) -> None:
        """Применить цветовую схему в зависимости от режима."""
        fills = {
            1: (constants.GREEN, constants.GREEN),
            2: (constants.YELLOW, constants.GRAY),
            3: (constants.RED, constants.GRAY),
        }
        fill_stat, fill_data = fills.get(status, (constants.GRAY, constants.GRAY))
        self.canvas.itemconfig(self.stat_indicator, fill=fill_stat)
        self.canvas.itemconfig(self.data_indicator, fill=fill_data)
