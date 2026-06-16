import cv2

# # Intenta abrir diferentes índices de cámara
# for i in range(5):
#     cap = cv2.VideoCapture(i)
#     if cap.isOpened():
#         print(f'Camera index {i} is available.')
#         cap.release()
#     else:
#         print(f'Camera index {i} is not available.')

# Intenta abrir diferentes índices de cámara
for i in range(5):
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        print(f'Camera index {i} is available.')
        
        # Intenta obtener el nombre o la descripción del dispositivo
        device_name = cap.get(cv2.CAP_PROP_POS_MSEC)  # Cambia CAP_PROP_POS_MSEC por el código correspondiente para obtener el nombre o la descripción
        if device_name:
            print(f'Device name: {device_name}')
        else:
            print(f'Device name or description not available.')
        
        cap.release()
    else:
        print(f'Camera index {i} is not available.')

