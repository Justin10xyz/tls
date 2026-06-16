import sqlite3
import tkinter as tk
from tkinter import messagebox
import menu
from PIL import Image, ImageTk

#Crear la base de datos
def crearBase():
    try: 
        #intentar conectar con la base de datos o crearla si no existe
        conn = sqlite3.connect('Accesos.db')
        cursor = conn.cursor()

        #Crear tabla de usuarios
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS usuarios (
                       id INTEGER PRIMARY KEY AUTOINCREMENT, 
                       nombre TEXT NOT NULL,
                       password TEXT NOT NULL, 
                       nivel INTEGER, 
                       grado TEXT
                       )
                       ''')

        # Crear tabla de registros de acceso (si no existe)
        cursor.execute('''CREATE TABLE IF NOT EXISTS registros_acceso (
                        id INTEGER PRIMARY KEY AUTOINCREMENT, 
                        nombre TEXT NOT NULL,
                        fecha_hora TEXT NOT NULL
                       )''')
        
        cursor.execute("SELECT * FROM usuarios WHERE nombre = 'admin'")
        user_main = cursor.fetchone()

        if not user_main:
            cursor.execute('''
                        INSERT INTO usuarios (nombre, password, nivel, grado) VALUES('admin','root',0,'Maestro')
                        ''')
            conn.commit()
            print("Usuario Admin creado correctamente")
        else:
            #print("Ya existe el usuario")
            pass
        
    except sqlite3.Error as error:
        print("Error al trabajar conm la base de datos: ", error)

    finally:
        #cerrar la conexion con la base de datos
        
        if conn:
            conn.close()    

def agregarUser(nombre, password, nivel, grado, floatWin):
    #print("Agregando datos")
    conn = sqlite3.connect('Accesos.db')
    cursor = conn.cursor()

    # Validar que los campos no estén vacíos
    if nombre and password and nivel and grado:
        # Verificar si el usuario ya existe en la base de datos
        cursor.execute("SELECT * FROM usuarios WHERE nombre=?", (nombre,))
        user_exists = cursor.fetchone()
            
        if user_exists:
            #print("El usuario ya esta registrado.")
            messagebox.showerror("Error","El usuario ya esta registrado.", parent=floatWin)
        else:
            cursor.execute("INSERT INTO usuarios (nombre, password, nivel, grado) VALUES (?, ?, ?, ?)",
                            (nombre, password, nivel, grado))
                
            conn.commit()
            messagebox.showinfo("Éxito","Usuario registrado correctamente.", parent=floatWin)  
            #print("Usuario registrado correctamente.")
    else:
        messagebox.showerror("Error","Por favor complete todos los datos.", parent=floatWin)
        #print("Por favor, complete todos los campos.")
    conn.close()

def mostrarUser(nombre, entNombre, entPass, entNivel, entGrado, frameFondoIzq):
    conn = sqlite3.connect('Accesos.db')
    cursor = conn.cursor()
    

    # Validar que los campos no estén vacíos
    if nombre:
        # Verificar si el usuario ya existe en la base de datos
        cursor.execute("SELECT * FROM usuarios WHERE nombre=?", (nombre,))
        user_exists = cursor.fetchone()
            
        if user_exists:
            #print("El usuario ya esta registrado.")
            # Labels y Entrys para los datos del usuario


            cursor.execute("SELECT * FROM usuarios WHERE nombre = ?",(nombre,))

            entNombre.delete(0, tk.END)
            entNombre.insert(0, user_exists[1])

            entPass.delete(0, tk.END)
            entPass.insert(0, user_exists[2])

            entGrado.delete(0, tk.END)
            entGrado.insert(0, user_exists[3])

            entNivel.delete(0, tk.END)
            entNivel.insert(0, user_exists[4])

             # Cargar la imagen del botón
            btn_image = Image.open("recursos/btnUpdateUser.png")
            btn_image = btn_image.resize((280, 83))  # Ajustar tamaño si es necesario
            btn_image = ImageTk.PhotoImage(btn_image)

            btnUpdUser = tk.Button(frameFondoIzq, image=btn_image, command=lambda: updateUser(entNombre.get(), entPass.get(), entNivel.get(), entGrado.get(), nombre, frameFondoIzq), font=("Bahnschrift", 18), bg="#B89FFF", relief='flat')
            btnUpdUser.image = btn_image
            btnUpdUser.place(relx=0.7, rely=0.9, anchor='center')
            #menu.add_hover(btnUpdUser)


            messagebox.showinfo("Éxito",f"El usuario {nombre} fue encontrado.", parent=frameFondoIzq)
            conn.commit()
        else:
            messagebox.showerror("Error",f"Usuario {nombre} no existente.", parent=frameFondoIzq)  
            #print("Usuario registrado correctamente.")
    else:
        messagebox.showerror("Error","Por favor coloque el nombre.", parent=frameFondoIzq)
    conn.close()

def updateUser(nombre, password, nivel, grado, user, floatWin):
    conn = sqlite3.connect('Accesos.db')
    cursor = conn.cursor()

    if cursor.execute("UPDATE usuarios SET nombre=?, password = ?, grado=?, nivel=? WHERE nombre=?", (nombre, password, grado, nivel, user)):
        conn.commit()
        messagebox.showinfo("Éxito",f"Usuario {nombre} modificado correctamente.")

    conn.close()    

def eliminarUser(nombre, floatWin):
    #print("Agregando datos")
    conn = sqlite3.connect('Accesos.db')
    cursor = conn.cursor()

    # Validar que los campos no estén vacíos
    if nombre:
        # Verificar si el usuario ya existe en la base de datos
        cursor.execute("SELECT * FROM usuarios WHERE nombre=?", (nombre,))
        user_exists = cursor.fetchone()
            
        if user_exists:
            #print("El usuario ya esta registrado.")
            cursor.execute("DELETE FROM usuarios WHERE nombre = ?",(nombre,))
            messagebox.showinfo("Éxito",f"El usuario {nombre} ha sido eliminado.", parent=floatWin)
            conn.commit()
        else:
            messagebox.showerror("Error",f"Usuario {nombre} no existente.", parent=floatWin)  
            #print("Usuario registrado correctamente.")
    else:
        messagebox.showerror("Error","Por favor coloque el nombre.", parent=floatWin)
    conn.close()

def mostrarUsuarios(ventana, user):
    if menu.checkAdmin(user) == 1:
        floatWin = tk.Toplevel(ventana, bg='dim gray')
        floatWin.title("Lista de los Alumnos")
        floatWin.state('zoomed')

        frameTop = tk.Frame(floatWin)
        frameTop.place(relx=0, rely=0, relwidth=1, relheight=0.1)
        frameTop.config(bg='#B89FFF')

        labelInicio = tk.Label(frameTop, text=("ALUMNOS"), font=("Hobo Std", 30), bg='#B89FFF', fg='#7F52FF')
        labelInicio.place(relx=0.5, rely= 0.5, anchor='center')
            
        btnBack = tk.Button(frameTop, text="ATRAS", command=lambda: menu.back(floatWin), font=("Hobo Std", 17), fg='#FFFFFF', bg='#7F52FF', relief='solid', bd=5)
        btnBack.place(relx=0.10, rely= 0.16)
        menu.add_hover(btnBack)

        frameFondo = tk.Frame(floatWin)
        frameFondo.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)
        frameFondo.config(bg='#FFFFFF')

        # canvas = tk.Canvas(frameFondo, bg='#000000', highlightthickness=0)
        # canvas.place(relx=0.05, rely=0.05, relwidth=0.9, relheight=0.9)
        # #canvas.config(bg='#4C91ED')
        # #canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # scroll = tk.Scrollbar(frameFondo, orient=tk.VERTICAL, command=canvas.yview)
        # scroll.pack(side=tk.LEFT, fill=tk.Y)
        # canvas.configure(yscrollcommand=scroll.set)

        frameUsersFondo = tk.Frame(frameFondo, bg='#000000', borderwidth=10)
        frameUsersFondo.place(relx=0.05, rely=0.05, relheight=0.85, relwidth=0.9)

        frameUsers = tk.Frame(frameUsersFondo, bg='#4C91ED', borderwidth=10)
        frameUsers.place(relx=0.004, rely=0.01, relheight=0.988, relwidth=0.988)
        #frameUsers.place(relx=0, rely=0, relwidth=1, relheight=1)
        #canvas.create_window((0,0), window=frameUsers, anchor='nw')

        #Conexion con la base de datos
        conn = sqlite3.connect("Accesos.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()
        conn.close()

        # Mostrar los registros
        for i, usuario in enumerate(usuarios):
            lblUsuario = tk.Label(frameUsers, text=f"- Usuario {i+1}:", font=('Hobo Std',20), fg='#FFFFFF', bg='#4C91ED')
            lblUsuario.grid(row=i, column=0, sticky='w', padx=10)
            
            lblNombre = tk.Label(frameUsers, text=f"Nombre: {usuario[1]}", font=('Hobo Std',20), fg='#FFFFFF', bg='#4C91ED')
            lblNombre.grid(row=i, column=1, sticky='w', padx=10)
            
            lblPassword = tk.Label(frameUsers, text=f"Password: {usuario[2]}", font=('Hobo Std',20), fg='#FFFFFF', bg='#4C91ED')
            lblPassword.grid(row=i, column=2, sticky='w', padx=10)
            
            lblNivel = tk.Label(frameUsers, text=f"Nivel: {usuario[3]}", font=('Hobo Std',20), fg='#FFFFFF', bg='#4C91ED')
            lblNivel.grid(row=i, column=3, sticky='w', padx=10)
            
            lblGrado = tk.Label(frameUsers, text=f"Grado: {usuario[4]}", font=('Hobo Std',20), fg='#FFFFFF', bg='#4C91ED')
            lblGrado.grid(row=i, column=4, sticky='w', padx=10)

        # frameUsers.update_idletasks()
        # canvas.config(scrollregion=canvas.bbox("all"))


        def on_closing():
            #stopCam()
            ventana.destroy()

        ventana.protocol("WM_DELETE_WINDOW", on_closing)          
    else: 
        messagebox.showwarning("Acceso denegado", "Solo el administrador puede acceder a esta función.")    
        
