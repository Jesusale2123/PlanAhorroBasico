from tkinter import *
from ventana import *

def main():
    root = Tk()
    root.wm_title("Python")
    root.geometry("500x700")  # Establecer tamaño de ventana a 700x700
    app = Ventana(root)
    app.mainloop()

if __name__ == "__main__":
    main()
