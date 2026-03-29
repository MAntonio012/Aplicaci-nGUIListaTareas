import tkinter as tk

# Crear la ventana principal de la aplicación
ventana = tk.Tk()
ventana.title("Lista de Tareas")
ventana.geometry("400x400")

# Lista donde se almacenan las tareas (diccionarios)
tareas = []


# ---------------- FUNCIONES ---------------- #

def añadir_tarea(event=None):
    """
    Esta función se ejecuta al presionar el botón 'Añadir Tarea'
    o al presionar la tecla Enter.
    """
    tarea = entrada.get()  # Obtener texto del campo de entrada

    if tarea != "":
        # Agregar tarea como diccionario (texto + estado)
        tareas.append({"texto": tarea, "completada": False})

        actualizar_lista()  # Refrescar lista visual

        entrada.delete(0, tk.END)  # Limpiar campo de entrada


def marcar_completada():
    """
    Marca la tarea seleccionada como completada.
    """
    try:
        index = lista.curselection()[0]  # Obtener índice seleccionado

        tareas[index]["completada"] = True  # Cambiar estado

        actualizar_lista()  # Refrescar lista

    except:
        # Evita errores si no hay selección
        pass


def eliminar_tarea():
    """
    Elimina la tarea seleccionada de la lista.
    """
    try:
        index = lista.curselection()[0]  # Obtener índice

        tareas.pop(index)  # Eliminar tarea

        actualizar_lista()  # Actualizar lista

    except:
        pass  # Evita error si no hay selección


def actualizar_lista():
    """
    Actualiza la visualización de la lista de tareas.
    """
    lista.delete(0, tk.END)  # Limpiar lista visual

    for tarea in tareas:
        # Mostrar diferente si está completada
        if tarea["completada"]:
            lista.insert(tk.END, "✔ " + tarea["texto"])
        else:
            lista.insert(tk.END, tarea["texto"])


# ---------------- INTERFAZ ---------------- #

# Campo de entrada de texto
entrada = tk.Entry(ventana, width=30)
entrada.pack(pady=10)

# Evento: presionar Enter agrega tarea
entrada.bind("<Return>", añadir_tarea)

# Botón para añadir tarea
btn_añadir = tk.Button(ventana, text="Añadir Tarea", command=añadir_tarea)
btn_añadir.pack(pady=5)

# Botón para marcar como completada
btn_completar = tk.Button(
    ventana,
    text="Marcar como Completada",
    command=marcar_completada
)
btn_completar.pack(pady=5)

# Botón para eliminar tarea
btn_eliminar = tk.Button(
    ventana,
    text="Eliminar Tarea",
    command=eliminar_tarea
)
btn_eliminar.pack(pady=5)

# Lista donde se muestran las tareas
lista = tk.Listbox(ventana, width=40, height=10)
lista.pack(pady=10)

# Evento opcional: doble clic marca como completada
lista.bind("<Double-Button-1>", lambda event: marcar_completada())

# Iniciar la aplicación
ventana.mainloop()