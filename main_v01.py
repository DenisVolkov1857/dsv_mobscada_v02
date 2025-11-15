from tkinter import Tk
import const_v01
import mod01_v01


def main():
    window = Tk()
    window.title(const_v01.WINDOW)
    window.geometry("400x236")

    mod01_v01.run_widgets(window)

    window.mainloop()

if __name__ == '__main__':
    main()