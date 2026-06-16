# Importar librería
import cv2
from ultralytics import YOLO

# Importar la clase
import Handtracking as sm

# Lectura 
cap = cv2.VideoCapture(0)
# Cambiar resolución 
cap.set(3, 1280)
cap.set(4, 720)

#Leer modelo
model=YOLO('last.pt')

# Declarar detector
detector = sm.detectormanos(Confdeteccion=0.9)

while True:
    # Realizar la lectura de la cap
    ret, frame = cap.read()
    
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
        
        #Extarer resultados
        resultados = model.predict(recorte,conf=0.55)
        
        # Si hay resultados
        if len(resultados) !=0:
            #Iteramos
            for results in resultados:
                masks = results.masks
                coordenadas = masks
                
                anotaciones = resultados[0].plot()
        
        # Guardar imagen si el recorte no está vacío
        
        #cv2.imshow("RECORTE", recorte)

    # Muestra la pantalla
    cv2.imshow("LENGUAJE DE SEÑAS", frame)

    # Mostrar FPS
    t = cv2.waitKey(1)
    if t == 27 :
        break

cap.release()
cv2.destroyAllWindows()

