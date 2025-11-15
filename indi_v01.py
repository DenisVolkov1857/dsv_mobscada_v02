# INDICATORS HANDLING
import const_v01
import mod01_v01


def get_indicator(curStatus):
    if curStatus == 1:
        mod01_v01.indiBox.itemconfig(mod01_v01.statIndicator, fill=const_v01.GREEN)
        mod01_v01.indiBox.itemconfig(mod01_v01.dataIndicator, fill=const_v01.GREEN)
    elif curStatus == 2:
        mod01_v01.indiBox.itemconfig(mod01_v01.statIndicator, fill=const_v01.YELLOW)
        mod01_v01.indiBox.itemconfig(mod01_v01.dataIndicator, fill=const_v01.GRAY)
    elif curStatus == 3:
        mod01_v01.indiBox.itemconfig(mod01_v01.statIndicator, fill=const_v01.RED)
        mod01_v01.indiBox.itemconfig(mod01_v01.dataIndicator, fill=const_v01.GRAY)
    else:
        mod01_v01.indiBox.itemconfig(mod01_v01.statIndicator, fill=const_v01.GRAY)
        mod01_v01.indiBox.itemconfig(mod01_v01.dataIndicator, fill=const_v01.GRAY)