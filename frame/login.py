import tkinter as tk 

# class LoginFrame extends Frame
class Login(tk.Frame):
    def __init__(self, padre, controlador):
        super().__init__(padre, bg="lightblue")# padre y el color.
        # this.controlador = controlador;
        self.controlador = controlador
        self.config(bg="#f0f0f0") #configura color.
        # Widgets
        saludo=tk.Label(self, text="Bienvenido")
        saludo.pack()

        entrada=tk.Label(self, text="Ingrese su clave", font=("Arial", 20))
        entrada.pack(pady=20)
        self.entry_password = tk.Entry(self) #texto de entrada.
        self.entry_password.pack(pady=5)


        boton=tk.Button(self, text="Entrar", command=self.revisar_password)
        boton.pack()

        btn_ingresar = tk.Button(self, text="Ingresar al Sistema", bg="white",command=lambda: controlador.mostrar_frame('Home'))
        btn_ingresar.pack(pady=20)

        
    def revisar_password(self):
        # codigo revisar password
        self.controlador.mostrar_frame('Home')