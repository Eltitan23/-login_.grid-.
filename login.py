import tkinter as tk

# Crear ventana
ventana = tk.Tk()
ventana.title("Login")
ventana.geometry("300x200")

# Titulo
titulo = tk.Label(ventana, text="Inicio de Sesión", font=("Arial", 14))
titulo.grid(row=0, column=0, columnspan=2, pady=10)

# Usuario
label_usuario = tk.Label(ventana, text="Usuario:")
label_usuario.grid(row=1, column=0, padx=10, pady=5)

entry_usuario = tk.Entry(ventana)
entry_usuario.grid(row=1, column=1, padx=10, pady=5)

# Contraseña
label_password = tk.Label(ventana, text="Contraseña:")
label_password.grid(row=2, column=0, padx=10, pady=5)

entry_password = tk.Entry(ventana, show="*")
entry_password.grid(row=2, column=1, padx=10, pady=5)

# Botón
boton = tk.Button(ventana, text="Ingresar")
boton.grid(row=3, column=0, columnspan=2, pady=15)

ventana.mainloop()