import tkinter as tk 
from tkinter import Menu, messagebox
import cam_Inter, login_Inter, manejarBD
import threading
from PIL import Image, ImageTk
textBienvenida = "Bienvenido/a "
cam_disp = []


def menuInterfaz(ventana, user, nivel, grado):
    global cam_disp
    limpiar_ventana(ventana)

    frameTop = tk.Frame(ventana)
    frameTop.place(relx=0, rely=0, relwidth=1, relheight=0.1)
    frameTop.config(bg='#B89FFF')

    labelInicio = tk.Label(frameTop, text=("BIENVENIDO"), font=("Hobo Std", 30), bg='#B89FFF', fg='#7F52FF')
    labelInicio.place(relx=0.5, rely= 0.5, anchor='center')
        
    btnLogout = tk.Button(frameTop, text="CERRAR SESION", command=lambda: logOut(ventana), font=("Hobo Std", 17), fg='#FFFFFF', bg='#7F52FF', relief='solid', bd=5)
    btnLogout.place(relx=0.82, rely= 0.16)
    add_hover(btnLogout)

    frameInfo = tk.Frame(ventana)
    frameInfo.place(relx=0, rely=0.1, relwidth=0.2, relheight=0.9)
    frameInfo.config(bg='#AFF4B9')

    # Información del usuario
    # Cargar la imagen del USUARIO
    userImage = Image.open("recursos/UserImgSF.png")
    userImage = userImage.resize((280, 280))  # Ajustar tamaño si es necesario
    userImage = ImageTk.PhotoImage(userImage)

    lblUserImg = tk.Label(frameInfo, image=userImage, bg='#AFF4B9')
    lblUserImg.image = userImage
    lblUserImg.place(relx=0.5, rely=0.2, anchor='center')

    lblUser = tk.Label(frameInfo, text=f"Usuario: {user}", font=("Hobo Std", 18), fg='#7F52FF', bg='#AFF4B9')
    lblUser.place(relx=0.5, rely=0.4, anchor='center')

    lblNivel = tk.Label(frameInfo, text=f"Nivel: {nivel}", font=("Hobo Std", 18), fg='#7F52FF', bg='#AFF4B9')
    lblNivel.place(relx=0.5, rely=0.6, anchor='center')

    lblGrado = tk.Label(frameInfo, text=f"Grado: {grado}", font=("Hobo Std", 18), fg='#7F52FF', bg='#AFF4B9')
    lblGrado.place(relx=0.5, rely=0.7, anchor='center')

    frameInterac = tk.Frame(ventana)
    frameInterac.place(relx=0.2, rely=0.1, relwidth=0.55, relheight=0.9)
    frameInterac.config(bg='#FFFFFF')

    logoImg = Image.open("recursos/appSF.png")
    logoImg = logoImg.resize((600, 600))
    logoImg = ImageTk.PhotoImage(logoImg)

    lblImage = tk.Label(frameInterac, image=logoImg, bg='#FFFFFF')
    lblImage.image = logoImg
    lblImage.place(relx=0.5, rely=0.3, anchor='center')    

    btnLogin = tk.Button(frameInterac, text="Abrir vocales", command=lambda: iniciarInterfaz(ventana, user), font=("Hobo Std", 22), fg='#FFFFFF', bg='#7F52FF')
    btnLogin.place(relx=0.5, rely= 0.7, anchor='center')  
    add_hover(btnLogin)

    frameBD = tk.Frame(ventana)
    frameBD.place(relx=0.75, rely=0.1, relwidth=0.25, relheight=0.9)
    frameBD.config(bg='#38B6FF')   

    labelAdvertencia = tk.Label(frameBD, text=("ADMINISTRADORES"), font=("Hobo Std", 20), bg='#38B6FF', fg='#000000')
    labelAdvertencia.place(relx=0.5, rely= 0.05, anchor='center')

    btnAddUser = tk.Button(frameBD, text="AGREGAR", command=lambda: addUser(ventana, user), font=("Hobo Std", 27), bg='#4C91ED', fg="#FFFFFF", relief='flat')
    btnAddUser.place(relx=0.5, rely= 0.3, anchor='center')  
    add_hover(btnAddUser) 

    btnDelUser = tk.Button(frameBD, text="ELIMINAR", command=lambda: deleteUser(ventana, user), font=("Hobo Std", 27), bg='#4C91ED', fg="#FFFFFF", relief='flat')
    btnDelUser.place(relx=0.5, rely= 0.45, anchor='center')  
    add_hover(btnDelUser) 

    btnShowUser = tk.Button(frameBD, text="BUSCAR", command=lambda: showUser(ventana, user), font=("Hobo Std", 27), bg='#4C91ED', fg="#FFFFFF", relief='flat')
    btnShowUser.place(relx=0.5, rely= 0.6, anchor='center')  
    add_hover(btnShowUser) 

    btnShowALLUser = tk.Button(frameBD, text="ALUMNOS", command=lambda: manejarBD.mostrarUsuarios(ventana, user), font=("Hobo Std", 27), bg='#4C91ED', fg="#FFFFFF", relief='flat')
    btnShowALLUser.place(relx=0.5, rely= 0.75, anchor='center')  
    add_hover(btnShowALLUser) 

def deleteUser(ventana, user):
    if checkAdmin(user) == 1:    
        floatWin = tk.Toplevel(ventana, bg='dim gray')
        floatWin.title("Eliminar usuario")
        floatWin.state('zoomed')

        frameTop = tk.Frame(floatWin)
        frameTop.place(relx=0, rely=0, relwidth=1, relheight=0.1)
        frameTop.config(bg='#B89FFF')

        labelInicio = tk.Label(frameTop, text=("ELIMINAR ALUMNO"), font=("Hobo Std", 30), bg='#B89FFF', fg='#7F52FF')
        labelInicio.place(relx=0.5, rely= 0.5, anchor='center')
            
        btnLogout = tk.Button(frameTop, text="ATRAS", command=lambda: back(floatWin), font=("Hobo Std", 17), fg='#FFFFFF', bg='#7F52FF', relief='solid', bd=5)
        btnLogout.place(relx=0.10, rely= 0.16)
        add_hover(btnLogout)

        # Labels y Entrys para los datos del usuario

        frameFondo = tk.Frame(floatWin)
        frameFondo.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)
        frameFondo.config(bg="#FFFFFF")

        logoImg = Image.open("recursos/appSF.png")
        logoImg = logoImg.resize((500, 500))
        image = ImageTk.PhotoImage(logoImg)

        labelImage = tk.Label(frameFondo, image=image, bg='#FFFFFF')
        labelImage.image = image
        labelImage.place(relx=0.5, rely=0.3, anchor='center')


        lblNombre = tk.Label(frameFondo, text="NOMBRE:", font=('Hobo Std',28), fg='#4C91ED', bg='#FFFFFF')
        lblNombre.place(relx=0.5, rely=0.6, anchor='center')
        entNombre = tk.Entry(frameFondo, font=('Hbo Std',22), bg='#4C91ED', fg="#000000", relief='flat')
        entNombre.place(relx=0.3, rely=0.68, relheight=0.065, relwidth=0.4)

        # Cargar la imagen del botón
        btn_image = Image.open("recursos/btnDelUser.png")
        btn_image = btn_image.resize((280, 83))  # Ajustar tamaño si es necesario
        btn_image = ImageTk.PhotoImage(btn_image)

        btnDelUser = tk.Button(frameFondo, image=btn_image, command=lambda: manejarBD.eliminarUser(entNombre.get(), floatWin), bg='#FFFFFF', relief='flat')
        btnDelUser.image = btn_image
        btnDelUser.place(relx=0.5, rely= 0.82, anchor='center')   

        def on_closing():
            #stopCam()
            floatWin.destroy()

        floatWin.protocol("WM_DELETE_WINDOW", on_closing)          
    else: 
        messagebox.showwarning("Acceso denegado", "Solo el administrador puede acceder a esta función.")    


def addUser(ventana, user):
    if checkAdmin(user) == 1:
        floatWin = tk.Toplevel(ventana, bg='dim gray')
        floatWin.title("Agregar usuario")
        floatWin.state("zoomed")

        frameTop = tk.Frame(floatWin)
        frameTop.place(relx=0, rely=0, relwidth=1, relheight=0.1)
        frameTop.config(bg='#B89FFF')

        labelInicio = tk.Label(frameTop, text=("AGREGAR ALUMNO"), font=("Hobo Std", 30), bg='#B89FFF', fg='#7F52FF')
        labelInicio.place(relx=0.5, rely= 0.5, anchor='center')

        btnBack = tk.Button(frameTop, text="ATRAS", command=lambda: back(floatWin), font=("Hobo Std", 17), fg='#FFFFFF', bg='#7F52FF', relief='solid', bd=5)
        btnBack.place(relx=0.10, rely= 0.16)
        add_hover(btnBack)

        frameFondo = tk.Frame(floatWin)
        frameFondo.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)
        frameFondo.config(bg='#38B6FF')

        # Labels y Entrys para los datos del usuario
        lblNombre = tk.Label(frameFondo, text="NOMBRE:", font=('Hobo Std',20), fg='white', bg='#38B6FF')
        lblNombre.place(relx=0.1, rely=0.521, anchor='center')
        entNombre = tk.Entry(frameFondo, font=('Hobo Std',20))
        entNombre.place(relx=0.18, rely=0.5, relheight=0.05, relwidth=0.3)

        # Labels y Entrys para los datos del usuario
        lblPass = tk.Label(frameFondo, text="CONTRASEÑA:", font=('Hobo Std',20), fg='white', bg='#38B6FF')
        lblPass.place(relx=0.1, rely=0.621, anchor='center')
        entPass = tk.Entry(frameFondo, font=('Bahnschrift',20))
        entPass.place(relx=0.18, rely=0.6,  relheight=0.05, relwidth=0.3)

        # Labels y Entrys para los datos del usuario
        lblNivel = tk.Label(frameFondo, text="NIVEL:", font=('Hobo Std',20), fg='white', bg='#38B6FF')
        lblNivel.place(relx=0.1, rely=0.721, anchor='center')
        entNivel = tk.Entry(frameFondo, font=('Bahnschrift',20))
        entNivel.place(relx=0.18, rely=0.7,  relheight=0.05, relwidth=0.3)

        # Labels y Entrys para los datos del usuario
        lblGrado = tk.Label(frameFondo, text="GRADO:", font=('Hobo Std',20), fg='white', bg='#38B6FF')
        lblGrado.place(relx=0.1, rely=0.821, anchor='center')
        entGrado = tk.Entry(frameFondo, font=('Bahnschrift',20))
        entGrado.place(relx=0.18, rely=0.8, relheight=0.05, relwidth=0.3)

        logoImg = Image.open("recursos/appSF.png")
        logoImg = logoImg.resize((500, 500))
        image = ImageTk.PhotoImage(logoImg)

        labelImage = tk.Label(frameFondo, image=image, bg='#38B6FF')
        labelImage.image = image
        labelImage.place(relx=0.8, rely=0.4, anchor='center')

         # Cargar la imagen del botón
        btn_image = Image.open("recursos/btnAddUser.png")
        btn_image = btn_image.resize((280, 83))  # Ajustar tamaño si es necesario
        btn_image = ImageTk.PhotoImage(btn_image)

        btnAddUser = tk.Button(frameFondo, image=btn_image, command=lambda: manejarBD.agregarUser(entNombre.get(), entPass.get(), entNivel.get(), entGrado.get(), floatWin), font=("Hobo Std", 18), relief='flat', bg='#38B6FF')
        btnAddUser.image = btn_image
        btnAddUser.place(relx=0.8, rely=0.85, anchor='center')
        #add_hover(btnAddUser)

        def on_closing():
            #stopCam()
            floatWin.destroy()

        floatWin.protocol("WM_DELETE_WINDOW", on_closing)    
    else: 
        messagebox.showwarning("Acceso denegado", "Solo el administrador puede acceder a esta función.")    

def showUser(ventana, user):
    if checkAdmin(user) == 1:
        floatWin = tk.Toplevel(ventana, bg='#B89FFF')
        floatWin.title("Buscar usuario")
        floatWin.state('zoomed')

        frameTop = tk.Frame(floatWin)
        frameTop.place(relx=0, rely=0, relwidth=1, relheight=0.1)
        frameTop.config(bg='#B89FFF')

        labelInicio = tk.Label(frameTop, text=("BUSCAR/MOD ALUMNO"), font=("Hobo Std", 30), bg='#B89FFF', fg='#7F52FF')
        labelInicio.place(relx=0.5, rely= 0.5, anchor='center')

        btnBack = tk.Button(frameTop, text="ATRAS", command=lambda: back(floatWin), font=("Hobo Std", 17), fg='#FFFFFF', bg='#7F52FF', relief='solid', bd=5)
        btnBack.place(relx=0.10, rely= 0.16)
        add_hover(btnBack)

        frameFondoIzq = tk.Frame(floatWin)
        frameFondoIzq.place(relx=0, rely=0.1, relwidth=0.5, relheight=0.9)
        frameFondoIzq.config(bg='#B89FFF')

        frameFondoDer = tk.Frame(floatWin)
        frameFondoDer.place(relx=0.5, rely=0.1, relwidth=0.5, relheight=0.9)
        frameFondoDer.config(bg='#FFFFFF')

        # Labels y Entrys para los datos del usuario
        lblNombreSearch = tk.Label(frameFondoDer, text="NOMBRE:", font=('Hobo Std',22), fg='#4C91ED', bg='#FFFFFF')
        lblNombreSearch.place(relx=0.5, rely=0.64, anchor='center' )
        entNombreSearch = tk.Entry(frameFondoDer, font=('Hobo Std',18), bg='#4C91ED', fg="#000000", relief='flat')
        entNombreSearch.place(relx=0.25, rely=0.7, relwidth=0.5, relheight=0.05)

        logoImg = Image.open("recursos/appSF.png")
        logoImg = logoImg.resize((450, 450))
        image = ImageTk.PhotoImage(logoImg)

        labelImage = tk.Label(frameFondoDer, image=image, bg='#FFFFFF')
        labelImage.image = image
        labelImage.place(relx=0.5, rely=0.3, anchor='center')

#/////////////////////////////////////////////////////////////////////


        lblNombre = tk.Label(frameFondoIzq, text="NOMBRE:", font=('Hobo Std',20), fg='#7F52FF', bg='#B89FFF')
        lblNombre.place(relx=0.2, rely=0.1, anchor='center')
        entNombre = tk.Entry(frameFondoIzq, font=('Hobo Std',20))
        entNombre.place(relx=0.3, rely=0.2, anchor='center')

        # Labels y Entrys para los datos del usuario
        lblPass = tk.Label(frameFondoIzq, text="CONTRASEÑA:", font=('Hobo Std',20), fg='#7F52FF', bg='#B89FFF')
        lblPass.place(relx=0.2, rely=0.3, anchor='center')
        entPass = tk.Entry(frameFondoIzq, font=('Hobo Std',20))
        entPass.place(relx=0.3, rely=0.4, anchor='center')

        # Labels y Entrys para los datos del usuario
        lblNivel = tk.Label(frameFondoIzq, text="NIVEL:", font=('Hobo Std',20), fg='#7F52FF', bg='#B89FFF')
        lblNivel.place(relx=0.2, rely=0.5, anchor='center')
        entNivel = tk.Entry(frameFondoIzq, font=('Hobo Std',20))
        entNivel.place(relx=0.3, rely=0.6, anchor='center')

        # Labels y Entrys para los datos del usuario
        lblGrado = tk.Label(frameFondoIzq, text="Grado:", font=('Hobo Std',20), fg='#7F52FF', bg='#B89FFF')
        lblGrado.place(relx=0.2, rely=0.7, anchor='center')
        entGrado = tk.Entry(frameFondoIzq, font=('Hobo Std',20))
        entGrado.place(relx=0.3, rely=0.8, anchor='center')

         # Cargar la imagen del botón
        btn_image = Image.open("recursos/btnSearchUser.png")
        btn_image = btn_image.resize((280, 83))  # Ajustar tamaño si es necesario
        btn_image = ImageTk.PhotoImage(btn_image)

        btnSearchUser = tk.Button(frameFondoDer, image=btn_image, command=lambda: manejarBD.mostrarUser(entNombreSearch.get(),entNombre, entPass, entNivel, entGrado, frameFondoIzq), font=("Bahnschrift", 18), relief='flat', bg="#FFFFFF")
        btnSearchUser.image = btn_image
        btnSearchUser.place(relx=0.5, rely=0.85, anchor='center')

        def on_closing():
            #stopCam()
            floatWin.destroy()

        floatWin.protocol("WM_DELETE_WINDOW", on_closing)  
    else: 
        messagebox.showwarning("Acceso denegado", "Solo el administrador puede acceder a esta función.")    

def add_hover(widget):

    original_bg = widget.cget("bg")
    hover_bg = 'gray'

    def enter(event):
        widget.config(bg=hover_bg)

    def leave(event):    
        widget.config(bg=original_bg)

    widget.bind("<Enter>",enter)
    widget.bind("<Leave>", leave)

def iniciarInterfaz(ventana, user):
    global cameras_disponibles
    # Mostrar indicador de carga
    indicador_carga = tk.Label(ventana, text="CARGANDO...", font=("Hobo Std", 18), bg='#FFFFFF', fg="#000000")
    indicador_carga.place(relx=0.5, rely=0.85)

    def cargar_interfaz():
        global cameras_disponibles
        cameras_disponibles = cam_Inter.testCameras()
        ventana.after(0, lambda: cam_Inter.interfaz(ventana, cameras_disponibles, user))

    # Ejecutar detección de cámaras en un hilo separado para no bloquear la interfaz
    #cargar_interfaz()
    threading.Thread(target=cargar_interfaz).start()

def logOut(ventana):
    option = messagebox.askyesno("Cerrar Sesión", "¿Estás seguro de que quieres cerrar sesión?")
    if option:
        limpiar_ventana(ventana)
        login_Inter.login(ventana) 

def checkAdmin(user):
    if user == 'admin':
        return 1
    else:
        return 0
    
def back(ventana):
    ventana.destroy()

def limpiar_ventana(ventana):
    # Destruir todos los widgets hijos de la ventana
    for widget in ventana.winfo_children():
        widget.destroy() 


