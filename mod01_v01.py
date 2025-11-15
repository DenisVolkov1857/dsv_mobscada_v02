# WIDGETS
from tkinter import *
from tkinter import font

import const_v01
import mod02_v01
import indi_v01
from mod02_v01 import linkStatus


def get_label(lblText, lblFont, lblColumn, lblRow, lblBg):
    curLabel = Label(master=frm_1, font=lblFont, text=lblText, bg=lblBg)
    curLabel.grid(row=lblRow, column=lblColumn)
    return curLabel

# Update values in labels
def update_labels(valuesList):
    lbl_12.configure(text="{:.2f}".format(valuesList[0]))
    lbl_22.configure(text="{:.3f}".format(valuesList[1]))
    lbl_32.configure(text="{:.2f}".format(valuesList[2]))

def get_button(butText, butFont, butX, butY, butCmd):
    curButton = Button(bg=const_v01.GRAY, text=butText, font=butFont, command=butCmd)
    curButton.place(x=butX, y=butY, width=100, height=40)
    return curButton

# On Click Button Procedure
buttonSet = False
def on_click_button():
    global buttonSet
    mod02_v01.controller_link()
    print("Current link status:", mod02_v01.linkStatus)

    if not buttonSet:
        ctlButton.config(text=const_v01.STOP_TXT)
        if mod02_v01.linkStatus:
            mod02_v01.updateFlag = True
            indi_v01.get_indicator(1)
            mod02_v01.data_processor(update_labels, window)
        else:
            mod02_v01.updateFlag = False
            indi_v01.get_indicator(3)

    else:
        ctlButton.config(text=const_v01.START_TXT)
        mod02_v01.updateFlag = False
        indi_v01.get_indicator(2)

    buttonSet = not buttonSet

# MAIN FUNCTION
def run_widgets(main_window):
    global window
    window = main_window

    global lbl_12
    global lbl_22
    global lbl_32

    global indiBox
    global statIndicator
    global dataIndicator
    global ctlButton

# FONTS
    font_1 = font.Font(family='Calibri', size=13, weight='normal')
    font_2 = font.Font(family='Calibri', size=13, weight='bold')

# FRAME #1
    global frm_1
    frm_1 = LabelFrame(text=const_v01.FRAME_1)
    frm_1.place(x=16, y=10, width=230, height=130)
  # Row #1
    lbl_11 = get_label(const_v01.TEMP_LBL, font_1, 0, 0, const_v01.GRAY)
    lbl_11.grid(pady=(10, 2))
    lbl_11['anchor'] = 'e'
    lbl_11['width'] = 12

    lbl_12 = get_label(const_v01.TEMP_DEFVAL, font_2, 1, 0, const_v01.YELLOW)
    lbl_12.grid(pady=(10, 2))
    lbl_12['width'] = 6

    lbl_13 = get_label(const_v01.TEMP_EU, font_1, 2, 0, const_v01.GRAY)
    lbl_13.grid(pady=(10, 2))
    lbl_13['anchor'] = 'w'
    lbl_13['width'] = 4

  # Row #2
    lbl_21 = get_label(const_v01.PRES_LBL, font_1, 0, 1, const_v01.GRAY)
    lbl_21.grid(pady=(2, 2))
    lbl_21['anchor'] = 'e'
    lbl_21['width'] = 12

    lbl_22 = get_label(const_v01.PRES_DEFVAL, font_2, 1, 1, const_v01.YELLOW)
    lbl_22.grid(pady=(2, 2))
    lbl_22['width'] = 6

    lbl_23 = get_label(const_v01.PRES_EU, font_1, 2, 1, const_v01.GRAY)
    lbl_23.grid(pady=(2, 2))
    lbl_23['anchor'] = 'w'
    lbl_23['width'] = 4

  # Row #3
    lbl_31 = get_label(const_v01.FR_LBL, font_1, 0, 2, const_v01.GRAY)
    lbl_31.grid(pady=2)
    lbl_31['anchor'] = 'e'
    lbl_31['width'] = 12

    lbl_32 = get_label(const_v01.FR_DEFVAL, font_2, 1, 2, const_v01.YELLOW)
    lbl_32.grid(pady=2)
    lbl_32['width'] = 6

    lbl_33 = get_label(const_v01.FR_EU, font_1, 2, 2, const_v01.GRAY)
    lbl_33.grid(pady=2)
    lbl_33['anchor'] = 'w'
    lbl_33['width'] = 4

# FRAME #2
    frm_2 = LabelFrame(text=const_v01.FRAME_2)
    frm_2.place(x=16, y=144, width=140, height=64)
  # Status Indicators
    indiBox = Canvas(width=104, height=26, bg=const_v01.GRAY)
    indiBox.place(x=42, y=164)
    dataIndicator = indiBox.create_oval(8, 5, 28, 25, fill=const_v01.GRAY)
    statIndicator = indiBox.create_oval(56, 5, 76, 25, fill=const_v01.GRAY)

# CONTROL BUTTON
    ctlButton = get_button(const_v01.START_TXT, font_2, 268, 30, on_click_button)