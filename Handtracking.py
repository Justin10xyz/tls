import math
import cv2
import mediapipe as mp
import time

class detectormanos():
    def __init__(self, mode=False, maxManos=2, modelComplexity=1, Confdeteccion=0.5, Confsegui=0.5):
        self.mode = mode
        self.maxManos = maxManos
        self.modelComplex = modelComplexity
        self.Confdeteccion = Confdeteccion
        self.Confsegui = Confsegui

        self.mpManos = mp.solutions.hands
        self.manos = self.mpManos.Hands(self.mode, self.maxManos, self.modelComplex, self.Confdeteccion, self.Confsegui)
        self.dibujo = mp.solutions.drawing_utils
        self.tip = [4, 8, 12, 16, 20]

    def encontrarmanos(self, frame, dibujar=True):
        imgcolor = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.resultados = self.manos.process(imgcolor)

        if self.resultados.multi_hand_landmarks:
            for mano in self.resultados.multi_hand_landmarks:
                if dibujar:
                    self.dibujo.draw_landmarks(frame, mano, self.mpManos.HAND_CONNECTIONS,
                                               self.dibujo.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=4),
                                               self.dibujo.DrawingSpec(color=(0, 0, 255), thickness=2))
        return frame

    def encontrarposicion(self, frame, ManoNum=0, dibujarPuntos=True,dibujarBox=True):
        xlista = []
        ylista = []
        bbox = []
        self.lista = []

        
        numero_de_manos = 0
        if self.resultados.multi_hand_landmarks:
            numero_de_manos = len(self.resultados.multi_hand_landmarks)
            miMano = self.resultados.multi_hand_landmarks[ManoNum]
            for id, lm in enumerate(miMano.landmark):
                alto, ancho, c = frame.shape
                cx, cy = int(lm.x * ancho), int(lm.y * alto)
                xlista.append(cx)
                ylista.append(cy)
                self.lista.append([id, cx, cy])

                if dibujarPuntos:
                    cv2.circle(frame, (cx, cy), 5, (0, 0, 0), cv2.FILLED)

            xmin, xmax = min(xlista), max(xlista)
            ymin, ymax = min(ylista), max(ylista)
            bbox = xmin, ymin, xmax, ymax

            if dibujarBox:
                cv2.rectangle(frame, (xmin - 20, ymin - 20), (xmax + 20, ymax + 20), (0, 255, 0), 2)
        return self.lista, bbox,numero_de_manos

    def dedosarriba(self):
        dedos = []
        if len(self.lista) == 0:
            return dedos
        if self.lista[self.tip[0]][1] > self.lista[self.tip[0] - 1][1]:
            dedos.append(1)
        else:
            dedos.append(0)
        for id in range(1, 5):
            if self.lista[self.tip[id]][2] < self.lista[self.tip[id] - 2][2]:
                dedos.append(1)
            else:
                dedos.append(0)
        return dedos

    def distancia(self, p1, p2, frame, dibujar=True, r=15, t=3):
        x1, y1 = self.lista[p1][1:]
        x2, y2 = self.lista[p2][1:]
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

        if dibujar:
            cv2.line(frame, (x1, y1), (x2, y2), (0, 0, 255), t)
            cv2.circle(frame, (x1, y1), r, (0, 0, 255), cv2.FILLED)
            cv2.circle(frame, (x2, y2), r, (0, 0, 255), cv2.FILLED)
            cv2.circle(frame, (cx, cy), r, (0, 0, 255), cv2.FILLED)
        length = math.hypot(x2 - x1, y2 - y1)

        return length, frame, [x1, y1, x2, y2, cx, cy]

    

#Funcion principal 
def main():
    ptiempo = 0
    ctiempo = 0

    #Leemos la camara web
    cap=cv2.VideoCapture(0)
    #Crear objeto
    detector = detectormanos()
    #Detección de manos
    while True:
        ret, frame = cap.read()
        #Una vez obtegamos la imagen la enviaremos
        frame=detector.encontrarmanos(frame)
        lista,bbox = detector.encontarposicion(frame)

        #Mostramos los fps
        ctiempo = time.time()
        fps = 1 / (ctiempo-ptiempo)
        ptiempo = ctiempo

        cv2.putText(frame,str(int(fps)),(10,70),cv2.FONT_HERSHEY_PLAIN,3,(255,0,255),3)

        cv2.imshow("Manos",frame)
        k = cv2.waitKey(1)

        if k == 27:
            break
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "main":
    main()



      
                 
        
