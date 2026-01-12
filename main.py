import tkinter as tk
from frame.login import Login

from frame.home import Home

class Aplicacion_agencia_espacial(tk.Tk):
    def __init__(self):
        super().__init__() #llamada al constructor del Padre.
        # se construye frame la ventana base.

        self.geometry("400x300") # tamaño 
        self.title(" Agencias espaciales ")

        contenedor_principal = tk.Frame(self)
        contenedor_principal.pack(side="top", fill="both", expand=True)

        contenedor_principal.grid_rowconfigure(0, weight=1)
        contenedor_principal.grid_columnconfigure(0, weight=1)

        self.frames = {}

        for F in (Login, Home):
            nombre_pantalla = F.__name__ # se obtiene el nombre "login" o "home"
            frame = F(padre=contenedor_principal, controlador=self) # se crea la instancia
            self.frames[nombre_pantalla] = frame # se guarda en el diccionario
            #  todas las pantallas van en la misma celda (una encima de otra)
            frame.grid(row=0, column=0, sticky="nsew")
        self.mostrar_frame('Login')

    def mostrar_frame(self, nombre_clase):
        frame = self.frames[nombre_clase]
        frame.tkraise() # .tkraise() es como decir, traer al frente

if __name__ == "__main__":
    app = Aplicacion_agencia_espacial()
    app.mainloop()
