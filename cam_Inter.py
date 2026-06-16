import tkinter as tk
from tkinter import Menu, messagebox
import cv2
from PIL import Image, ImageTk
import login_Inter

from ultralytics import YOLO
import Handtracking as sm

# Variables globales
cap = None
running = False
label = None
camera_frame = None
cameras_disponibles = []
ultimo_bbox = None
indice_a_letra = 'AEIOU'
imgLetras = {}

def cargar_imagen_fondo():
    global background_img, background_img_tk
    # Cargar la imagen de fondo
    background_img = Image.open("recursos/appSF.png")
    background_img = background_img.resize((450, 450))  # Ajustar tamaño según tus necesidades
    background_img_tk = ImageTk.PhotoImage(background_img)

def cargarImgs():
    global imgLetras
    letras = ['A','E','I','O','U']
    for letra in letras:
        imgLetras[letra] = []
        for i in range(1, 6):
            img = Image.open(f"recursos/{letra}{i}.png")
            img = img.resize((150, 150))  # Ajustar el tamaño según sea necesario
            imgLetras[letra].append(ImageTk.PhotoImage(img))

def interfaz(ventana, cameras_disponibles, user):
    limpiar_ventana(ventana)

    # Frame del titulo
    top_frame = tk.Frame(ventana)
    top_frame.place(relx=0, rely=0, relwidth=1, relheight=0.1)
    top_frame.config(bg='#B89FFF', relief='solid', bd=1)
    #Titulo
    title_label = tk.Label(top_frame, text="JUEGO: APRENDIENDO VOCALES", font=("Hobo Std", 30), bg='#B89FFF', fg='#7F52FF')
    title_label.place(relx=0.5, rely=0.5, anchor='center')
    #title_label.config(bg='#7F52FF') 

    #Frame del menu
    menuFrame = tk.Frame(ventana)
    menuFrame.place(relx=0, rely=0.1, relheight=0.15, relwidth=0.7)
    menuFrame.config(bg="#FFBD59", relief='solid', bd=2)

    #Seleccionar Camara
    selectCam = tk.StringVar()
    selectCam.set(next(iter(cameras_disponibles)))

    global camera_frame, label
    camera_frame = tk.Frame(ventana)
    camera_frame.place(relx=0.025, rely=0.32, relwidth=0.65, relheight=0.62)
    camera_frame.config(bg='#FFFFFF')
    
    #Seleccionar camara 
    optionCam = tk.OptionMenu(menuFrame, selectCam, *cameras_disponibles.keys(), command=lambda cam: seleccionar_camara(cam, ventana, cameras_disponibles))
    optionCam.place(relx=0.05, rely=0.15, relheight=0.35, relwidth=0.2)

    # Botones para controlar la cámara
    start_button = tk.Button(menuFrame, text="INICIAR", command=lambda: startCam(selectCam, cameras_disponibles, ventana, infoFrame), font=('Hobo Std', 15), bg='#65BF73', fg='#000000')
    start_button.place(relx=0.04, rely=0.65, relheight=0.3, relwidth=0.1)

    stop_button = tk.Button(menuFrame, text="DETENER", command=stopCam, font=('Hobo Std', 15), bg='#FF3131', fg='#000000')
    stop_button.place(relx=0.155, rely=0.65, relheight=0.3, relwidth=0.1)

    #Frame de la informacion
    infoFrame = tk.Frame(ventana)
    infoFrame.place(relx=0.7, rely=0.1, relwidth=0.3, relheight=1)
    infoFrame.config(bg='#65BF73', relief='solid', bd=1)

    #Nombre Usuario
    userLabel = tk.Label(infoFrame, text=f"JUGADOR: {user}", font=('Hobo Std', 23), relief='flat', bd=2, padx=10, pady=10)
    userLabel.place(relx=0.5, rely=0.1, anchor='center')
    userLabel.config(bg="#AFF4B9", fg="#896C56")

    #Boton de salir de la app
    exit_button = tk.Button(infoFrame, text="Salir", command=lambda: exitApp(ventana), font=("Hobo Std",20), relief='flat', fg='red2', border='1')
    exit_button.place(relx=0.5, rely=0.85, relheight=0.05, relwidth=0.3, anchor='center')

    #Cerrar sesion
    btnLogout = tk.Button(top_frame, text="Cerrar sesion", command=lambda: logOut(ventana), font=("Hobo Std", 17), fg='#FFFFFF', bg='#7F52FF', relief='solid', bd=5)
    btnLogout.place(relx=0.86, rely= 0.1)


    # Barra de estado
    global status_label
    status_label = tk.Label(ventana, text="Estado: Listo", bd=1, relief='sunken', anchor='w')
    status_label.place(relx=0, rely=0.95, relwidth=0.7, relheight=0.05)

    #Cargar imagen de fondo
    ventana.update_idletasks()
    # frame_width = camera_frame.winfo_width()
    # frame_height = camera_frame.winfo_height()

    cargar_imagen_fondo()

    label = tk.Label(camera_frame)
    label.pack()
    label.config(image=background_img_tk, bg='#FFFFFF')
    label.image = background_img_tk


    #errors.restore_cv_errors()
def startCam(selectCam, cameras_disponibles, ventana, infoFrame):
    cam_key = selectCam.get()
    cam_index = cameras_disponibles[cam_key]
    set_status(f"Iniciando cámara: {cam_key}")
    showCam(camera_frame, cam_index, ventana, infoFrame)
    set_status(f"{cam_key} iniciada")

def stopCam():
    global cap, running, label, bgImgL
    running = False
    if cap:
        #running = False
        cap.release()
        cap = None
    if label:
        label.config(image=background_img_tk)
        label.image = background_img_tk
        
    set_status("Camara detenida")    

def exitApp(ventana):
    ventana.destroy()

def testCameras():
    cameras = {}
    max_tested = 5
    for i in range(max_tested):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            cameras[f"Camara {i+1}"] = i
            cap.release()
        else: 
            cap.release()
    if not cameras:
        cameras["No hay camaras disponibles"]="No hay cámaras disponibles"     
        pass
    return cameras

def seleccionar_camara(cam_key, ventana, cameras_disponibles):
    try:
        #cam_index = int(cam)
        cam_index = cameras_disponibles[cam_key]
        #print(f"Camara: {cam_key}")
        showCam(camera_frame, cam_index, ventana)
    except ValueError:
        messagebox.showerror("Error", "Seleccion de camara invalida")
    except Exception as e:
        messagebox.showerror("Error", f"Error al seleccionar la camara: {e}")    


def showCam(frame, cam_index, ventana, infoFrame):
    global cap, running, label

    try:
        cap = cv2.VideoCapture(cam_index)
        if not cap.isOpened():
            raise Exception(f"No se puede abrir la camara {cam_index}")

        if not label:
            label = tk.Label(frame)
            label.pack()

        running = True

        # Lectura del modelo YOLO
        model = YOLO('last.pt')

        # Declaración del detector de manos
        detector = sm.detectormanos(Confdeteccion=0.9)

        def update_frame():
            if not running:
                return

            ret, frame_img = cap.read()
            if not ret:
                return

            # Procesar la imagen para la detección de signos
            
            processed_frame = detectar_vocales_por_señas(frame_img)

            if cap is None or not cap.isOpened():
                stopCam()
                messagebox.showerror("Error", "No se pudo abrir la camara correctamente")
                return

            if label:
                # Convertir el frame a RGB para la visualización en Tkinter
                #frame_img = cv2.flip(frame_img, 1)
                frame_img = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB)
                frame_img = cv2.resize(frame_img, (frame.winfo_width(), frame.winfo_height()))
                imgtk = ImageTk.PhotoImage(image=Image.fromarray(frame_img))
                label.config(image=imgtk)
                label.image = imgtk

            # Llamada recurrente de la función update_frame
            ventana.after(30, update_frame)

        def detectar_vocales_por_señas(frame):
            # Extraer información de la mano
            frame = detector.encontrarmanos(frame, dibujar=False)

            # Posición de una sola mano
            lista1, bbox, mano = detector.encontrarposicion(frame, ManoNum=0, dibujarPuntos=False, dibujarBox=False)

            # Si detecta mano
            if mano == 1 and bbox:
                # Extraer la información del cuadro
                xmin, ymin, xmax, ymax = bbox

                # Asignamos margen y aseguramos que las coordenadas estén dentro de los límites
                margen = 40
                alto, ancho, _ = frame.shape
                xmin = max(0, xmin - margen)
                ymin = max(0, ymin - margen)
                xmax = min(ancho, xmax + margen)
                ymax = min(alto, ymax + margen)

                # Recorte
                recorte = frame[ymin:ymax, xmin:xmax]

                # Extraer resultados del modelo YOLO
                resultados = model.predict(recorte, conf=0.55)

                # Si hay resultados
                if len(resultados) != 0:
                    anotaciones = resultados[0].plot()
                    frame[ymin:ymax, xmin:xmax] = anotaciones
                    if len(resultados[0].boxes) > 0:
                            letra_identificada = resultados[0].boxes[0].cls
                            letra_identificada_str = indice_a_letra[int(letra_identificada)]
                    else:
                        letra_identificada = None
                        letra_identificada_str = None
                else:
                    letra_identificada = None
                    letra_identificada_str = None

                letras(letra_identificada_str, infoFrame)
                #print(f"Letra identificada: {letra_identificada_str}")
            return frame

        def on_closing():
            stopCam()
            ventana.destroy()

        ventana.protocol("WM_DELETE_WINDOW", on_closing)

        # Llamada inicial a la función update_frame
        update_frame()

    except Exception as e:
        messagebox.showerror("Error", f"No se puede mostrar la camara: {e}")

def letras(letra, infoFrame):
    #Nombre Usuario
    frameLetra = tk.Frame(infoFrame)
    frameLetra.place(relx=0.2, rely=0.2, relheight=0.2, relwidth=0.6)
    frameLetra.config(bg='#AFF4B9')

    letraLabel = tk.Label(frameLetra, text="LETRA:", font=('Hobo Std', 29), relief='flat')
    letraLabel.place(relx=0.5, rely=0.2, anchor='center')
    letraLabel.config(bg="#AFF4B9", fg="#7F52FF")

    if letra is not None:
        letraLabel = tk.Label(frameLetra, text=f"{letra}", font=('Hobo Std', 29), relief='flat')
        letraLabel.place(relx=0.5, rely=0.5, anchor='center')
        letraLabel.config(bg="#AFF4B9", fg="#7F52FF")
    else:
        pass

    frameSignal = tk.Frame(infoFrame)
    frameSignal.place(relx=0.2, rely=0.5, relheight=0.3, relwidth=0.6)
    frameSignal.config(bg='#AFF4B9')

    signalLabel = tk.Label(frameSignal, text="SEÑAL:", font=('Hobo Std', 29), relief='flat')
    signalLabel.place(relx=0.5, rely=0.2, anchor='center')
    signalLabel.config(bg="#AFF4B9", fg="#7F52FF")


    if letra is not None:
        letraImg = Image.open(f"imgABC/{letra}.jpeg")
        letraImg = letraImg.resize((150, 150))
        image = ImageTk.PhotoImage(letraImg)

        labelImage = tk.Label(frameSignal, image=image, bg='#AFF4B9')
        labelImage.image = image
        labelImage.place(relx=0.5, rely=0.7, anchor='center')
    else:
        pass    

def logOut(ventana):
    global running, cap
    option = messagebox.askyesno("Cerrar Sesión", "¿Estás seguro de que quieres cerrar sesión?")
    if option:
        stopCam()
        limpiar_ventana(ventana)    
        login_Inter.login(ventana) 
        running = False
        if cap is not None: 
            cap.release()
        

def set_status(message):
    global status_label
    status_label.config(text=f"Estado: {message}")


def limpiar_ventana(ventana):
    # Destruir todos los widgets hijos de la ventana
    for widget in ventana.winfo_children():
        widget.destroy()     
