import tkinter as tk
import cv2
import time
import login_Inter, manejarBD
from PIL import Image, ImageTk

sizeVentana = "1200x720"
textInicio = "PRESIONA CUALQUIER TECLA PARA CONTINUAR"


class CameraApp:
    def __init__(self, ventana):
        manejarBD.crearBase()
        
        self.ventana = ventana
        self.ventana.title("TLS")
        self.ventana.state('zoomed')

        self.transicion() 
        

    def transicion(self):

        self.frameInicio = tk.Frame(self.ventana, bg="#FFFFFF")
        self.frameInicio.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.logoImg = Image.open("recursos/appSF.png")
        self.logoImg = self.logoImg.resize((600, 600))
        self.image = ImageTk.PhotoImage(self.logoImg)

        self.labelImage = tk.Label(self.frameInicio, image=self.image, bg='#FFFFFF')
        self.labelImage.place(relx=0.5, rely=0.3, anchor='center')

        self.labelInicio = tk.Label(self.frameInicio, text=textInicio, font=("Hobo Std", 30), bg='#FFFFFF')
        self.labelInicio.place(relx=0.5, rely= 0.8, anchor='center')
        self.labelInicio.config(fg='#38B6FF')
        
        # Vincular el evento de tecla presionada para destruir el frame
        self.ventana.bind_all('<KeyPress>', self.cerrar_frame)

        #self.animateText(self.labelInicio, 0)

    def animateText(self, widget, count):
        if count < 20:
            widget.config(fg='white' if count % 2 == 0 else 'black')
            self.ventana.after(100, self.animateText, widget, count + 1)
    
    def cerrar_frame(self, event=None):
        self.frameInicio.destroy()
        
        # Desvincular el evento de tecla presionada para evitar errores después de destruir el frame
        self.ventana.unbind_all('<KeyPress>')
        login_Inter.login(ventana) 

  

ventana = tk.Tk()
app = CameraApp(ventana)
ventana.mainloop() 