import tkinter as tk 
from tkinter import messagebox # Para mensajes emergentes
from tkinter import ttk
from frame.modelo import Agencia_espacial_bd

class Home(tk.Frame):
    def __init__(self, padre, controlador):
        super().__init__(padre, bg="lightgreen")
        # Widgets
        tk.Label(self, text="Bienvenido al Sistema",  font=("Arial", 20)).pack(pady=20)
        tk.Button(self, text="Salir", command=lambda: controlador.mostrar_frame('Login')).pack()
        
        # id
        idagencia_espacial = tk.Frame(self, bg="#f0f0f0")
        idagencia_espacial.pack(pady=5)
        tk.Label(idagencia_espacial, text="id de agencia espacial:", width=15, anchor="e", bg="#f0f0f0").pack(side="left")
        self.entry_idagencia_espacial = tk.Entry(idagencia_espacial, width=30)
        self.entry_idagencia_espacial.pack(side="left", padx=5)

        # nombre
        nombre_agencia = tk.Frame(self, bg="#f0f0f0")
        nombre_agencia.pack(pady=5)
        tk.Label(nombre_agencia, text="Nombre de agencia espacial:", width=15, anchor="e", bg="#f0f0f0").pack(side="left")
        self.entry_nombre_agencia = tk.Entry(nombre_agencia, width=30)
        self.entry_nombre_agencia.pack(side="left", padx=5)


        #pais origen
        pais_de_origen = tk.Frame(self, bg="#f0f0f0")
        pais_de_origen.pack(pady=5)
        
        tk.Label(pais_de_origen, text="Pais de origen:", width=15, anchor="e", bg="#f0f0f0").pack(side="left")
        self.entry_pais_de_origen = tk.Entry(pais_de_origen, width=30)
        self.entry_pais_de_origen.pack(side="left", padx=5)

        # fecha de creacion unica.
        fecha_de_creacion_unica = tk.Frame(self, bg="#f0f0f0")
        fecha_de_creacion_unica.pack(pady=5)
        
        tk.Label(fecha_de_creacion_unica, text="Fecha (aaaa-mm-dd):", width=15, anchor="e", bg="#f0f0f0").pack(side="left")
        self.entry_fecha_de_creacion_unica = tk.Entry(fecha_de_creacion_unica, width=15)
        self.entry_fecha_de_creacion_unica.pack(side="left", padx=5)



# --- SECCIÓN DE BOTONES (CRUD) ---
        f_botones = tk.Frame(self, bg="lightgreen")
        f_botones.pack(pady=20)

        # Cada botón tiene su onclick como js (command) relacionado a una función
        tk.Button(f_botones, text="Agregar", command=self.registrar_agencia, bg="white").grid(row=0, column=0, padx=5)
        tk.Button(f_botones, text="Mostrar", command=self.mostrar_agencias, bg="white").grid(row=0, column=1, padx=5)
        tk.Button(f_botones, text="Actualizar", command=self.actualizar_agencia, bg="white").grid(row=0, column=2, padx=5)
        tk.Button(f_botones, text="Borrar", command=self.borrar_agencia, bg="red", fg="white").grid(row=0, column=3, padx=5)

        
        #funciones
    def registrar_agencia(self):#  .get() para capturar el texto 
        nombre_agencia = self.entry_nombre_agencia.get()
        pais_de_origen = self.entry_pais_de_origen.get()
        fecha_de_creacion_unica = self.entry_fecha_de_creacion_unica.get()
        if not nombre_agencia or not pais_de_origen or not fecha_de_creacion_unica:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return 
        mensaje_final = f"Agencia espacial Guardada:\n\nNombre: {nombre_agencia}\nPais de origen: { pais_de_origen}\nFecha de creacion unica: {fecha_de_creacion_unica}"
        datos = {"nombre": nombre_agencia,
        "pais_de_origen":pais_de_origen,
        "fecha_de_creacion_unica":fecha_de_creacion_unica}
        Agencia_espacial_bd.create(datos)
        messagebox.showinfo("detalles Agencia", mensaje_final)
        self.limpiar_formulario() 
    def mostrar_agencias(self):
        lista_agencias=Agencia_espacial_bd.read_agencia_espacial_lista()
        listado_agencias=''
        for agencia in lista_agencias:
            listado_agencias+=f"{agencia.idagencia_espacial}: {agencia.nombre}, {agencia.pais_de_origen}, {agencia.fecha_de_creacion_unica}\n"

        messagebox.showinfo("Agencias", listado_agencias)
        
        

    def actualizar_agencia(self):
        idagencia_espacial = self.entry_idagencia_espacial.get()
        nombre_agencia = self.entry_nombre_agencia.get()
        pais_de_origen = self.entry_pais_de_origen.get()
        fecha_de_creacion_unica = self.entry_fecha_de_creacion_unica.get()
        datos = {"id":idagencia_espacial,
        "nombre": nombre_agencia,
        "pais_de_origen":pais_de_origen,
        "fecha_de_creacion_unica":fecha_de_creacion_unica}
        cambiar_datos_agencia=Agencia_espacial_bd.update(datos)
    def borrar_agencia(self):
        respuesta = messagebox.askyesno('Confirmación de borrar', "Está seguro que quiere borrar la información")
        if respuesta:
            idagencia_espacial = self.entry_idagencia_espacial.get()
            borrar= Agencia_espacial_bd.delete({'id': idagencia_espacial })
    def limpiar_formulario(self):
        #  Borra cajas de texto Entry Desde el inicio (0) al final ('end')
        self.entry_nombre.delete(0, 'end')
        self.entry_frame_pais_de_origen.delete(0, 'end')
        self.entry_frame_fecha_de_creacion_unica.delete(0, 'end')

    


