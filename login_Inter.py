import tkinter as tk 
from datetime import datetime 
import menu, sqlite3
from PIL import Image, ImageTk
banderaLogin = False

def login(ventana):
    
    frameFondo = tk.Frame(ventana)
    frameFondo.place(relx=0, rely=0, relwidth=1, relheight=1)
    frameFondo.config(bg='#FFFFFF')

    labelTop = tk.Label(frameFondo, text="INICIAR SESION: ", font=("Hobo Std", 30), fg='#7F52FF', bg="#FFFFFF")
    labelTop.place(relx=0.5, rely= 0.04, anchor='center')
    
    frameLoginBotton = tk.Frame(ventana)
    frameLoginBotton.place(relx=0.2, rely=0.1, relwidth=0.6, relheight=1)
    frameLoginBotton.config(bg='#38B6FF')

    frameLogin = tk.Frame(ventana)
    frameLogin.place(relx=0.205, rely=0.11, relwidth=0.588, relheight=1)
    frameLogin.config(bg='#B89FFF')


    label_usuario = tk.Label(frameLogin, text="Usuario: ", font=("Hobo Std", 30), fg='#7F52FF', bg='#B89FFF')
    label_usuario.place(relx=0.1, rely= 0.1)
    entry_usuario = tk.Entry(frameLogin, font=("Hobo Std", 25))
    entry_usuario.place(relx=0.5, rely= 0.1)

    labelPass = tk.Label(frameLogin, text="Contraseña: ", font=("Hobo Std", 30), fg='#7F52FF', bg='#B89FFF')
    labelPass.place(relx=0.1, rely= 0.3)
    entryPass = tk.Entry(frameLogin, font=("Hobo Std", 25), show='*')
    entryPass.place(relx=0.5, rely= 0.3)

    # Label para mostrar el mensaje de error
    mensaje_error = tk.Label(frameLogin, text="", font=("Hobo Std", 30), fg='#7F52FF', bg='#B89FFF')
    mensaje_error.place(relx=0.5, rely=0.82, anchor='center')

    # Cargar la imagen del botón
    btn_image = Image.open("recursos/botLogin.png")
    btn_image = btn_image.resize((300, 90))  # Ajustar tamaño si es necesario
    btn_image = ImageTk.PhotoImage(btn_image)

    btnLogin = tk.Button(frameLogin, image=btn_image, command=lambda: valLogin(ventana, entry_usuario.get(), entryPass.get(), mensaje_error), bg='#B89FFF', relief='flat')
    btnLogin.image = btn_image
    btnLogin.place(relx=0.5, rely= 0.7, anchor='center')   
            
def valLogin(ventana, user, password, error):
    #intentar conectar con la base de datos 
    conn = sqlite3.connect('Accesos.db')
    cursor = conn.cursor()

    cursor.execute('''SELECT * FROM usuarios WHERE nombre=? AND password=? ''',(user, password))
    res = cursor.fetchone()
    
    if res:
        print(f"Usuario: {user}")
        menu.menuInterfaz(ventana, user, res[3], res[4])
    elif user == "" and password == "":
        user = 'admin'
        print(f"Usuario: {user}")
        menu.menuInterfaz(ventana, user, 0, 'Maestro')
    else:
        error.config(text="Usuario o contraseña incorrectos")


