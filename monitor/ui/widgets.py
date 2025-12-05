"""Графические виджеты основного окна и логика управления потоком данных."""

from tkinter import BOTH, Button, Canvas, Label, LabelFrame
from tkinter import font

from monitor.data import modbus_client
from monitor.ui import constants
from monitor.ui.indicators import IndicatorSet


class MonitorUI:
    """Инкапсулирует создание и управление элементами интерфейса."""

    def __init__(self, window):
        self.window = window
        self.is_streaming = False
        self.is_connecting = False

        self._font_normal = font.Font(family='Calibri', size=13, weight='normal')
        self._font_bold = font.Font(family='Calibri', size=13, weight='bold')

        self._build_measurements_frame()
        self._build_indicator_frame()
        self._build_controls()

        self.indicators.set_status(0)
        self._reset_labels()

    def run(self):
        """Сбросить значения при запуске интерфейса."""
        self._reset_labels()

    def _build_measurements_frame(self):
        self.measure_frame = LabelFrame(self.window, text=constants.FRAME_1)
        self.measure_frame.place(x=16, y=10, width=230, height=130)

        self.temp_label = self._create_measure_row(
            row=0,
            name=constants.TEMP_LBL,
            default=constants.TEMP_DEFVAL,
            unit=constants.TEMP_EU
        )
        self.pressure_label = self._create_measure_row(
            row=1,
            name=constants.PRES_LBL,
            default=constants.PRES_DEFVAL,
            unit=constants.PRES_EU
        )
        self.flow_label = self._create_measure_row(
            row=2,
            name=constants.FR_LBL,
            default=constants.FR_DEFVAL,
            unit=constants.FR_EU
        )

    def _create_measure_row(self, row, name, default, unit):
        label_name = Label(
            master=self.measure_frame,
            font=self._font_normal,
            text=name,
            bg=constants.GRAY,
            width=12,
            anchor='e'
        )
        label_name.grid(row=row, column=0, pady=(10, 2) if row == 0 else (2, 2))

        label_value = Label(
            master=self.measure_frame,
            font=self._font_bold,
            text=default,
            bg=constants.YELLOW,
            width=6
        )
        label_value.grid(row=row, column=1, pady=(10, 2) if row == 0 else (2, 2))

        label_unit = Label(
            master=self.measure_frame,
            font=self._font_normal,
            text=unit,
            bg=constants.GRAY,
            width=4,
            anchor='w'
        )
        label_unit.grid(row=row, column=2, pady=(10, 2) if row == 0 else (2, 2))

        return label_value

    def _build_indicator_frame(self):
        frame = LabelFrame(self.window, text=constants.FRAME_2)
        frame.place(x=16, y=144, width=140, height=64)

        canvas = Canvas(frame, width=104, height=26, bg=constants.GRAY)
        canvas.pack(expand=True, fill=BOTH, padx=8, pady=4)

        data_indicator = canvas.create_oval(8, 5, 28, 25, fill=constants.GRAY)
        stat_indicator = canvas.create_oval(56, 5, 76, 25, fill=constants.GRAY)

        self.indicators = IndicatorSet(
            canvas=canvas,
            stat_indicator=stat_indicator,
            data_indicator=data_indicator
        )

    def _build_controls(self):
        self.control_button = Button(
            self.window,
            bg=constants.GRAY,
            text=constants.START_TXT,
            font=self._font_bold,
            command=self._on_click_button
        )
        self.control_button.place(x=268, y=30, width=100, height=40)

    def _on_click_button(self):
        if self.is_streaming or self.is_connecting:
            self._stop_streaming()
        else:
            self._start_streaming()

    def _start_streaming(self):
        if self.is_streaming or self.is_connecting:
            return

        self.is_connecting = True
        self.control_button.config(text=constants.CONNECT_TXT, state='disabled')
        self.indicators.set_status(2)
        modbus_client.start_data_updates(self._handle_poll_result, self.window)

    def _stop_streaming(self, indicator_status=2):
        modbus_client.stop_data_updates()
        self.is_streaming = False
        self.is_connecting = False
        self.control_button.config(text=constants.START_TXT, state='normal')
        self.indicators.set_status(indicator_status)

    def _handle_poll_result(self, result):
        if not result or not result.ok or not result.values:
            self._reset_labels()
            self._stop_streaming(indicator_status=3)
            return

        if self.is_connecting:
            self.is_connecting = False
            self.is_streaming = True
            self.control_button.config(text=constants.STOP_TXT, state='normal')

        self._update_labels(result.values)
        self.indicators.set_status(1)

    def _reset_labels(self):
        self.temp_label.config(text=constants.TEMP_DEFVAL)
        self.pressure_label.config(text=constants.PRES_DEFVAL)
        self.flow_label.config(text=constants.FR_DEFVAL)

    def _update_labels(self, values):
        try:
            temp, pressure, flow = values[:3]
        except (TypeError, ValueError):
            self._reset_labels()
            return

        self.temp_label.config(text=f"{temp:.2f}")
        self.pressure_label.config(text=f"{pressure:.3f}")
        self.flow_label.config(text=f"{flow:.2f}")
