# TLS

Aplicacion educativa de escritorio (Python + Tkinter) para enseñar a niños las vocales en lenguaje de señas. Detecta la mano con MediaPipe y clasifica la seña con un modelo YOLOv8 de segmentación entrenado para las letras A, E, I, O, U.

## Componentes

- **Interfaz (Tkinter)**: `main.py`, `login_Inter.py`, `menu.py`, `cam_Inter.py` — splash, login, menú y vista de cámara/juego.
- **Base de datos (SQLite)**: `manejarBD.py` — administra usuarios/alumnos. Se crea automáticamente en `Accesos.db` al iniciar la app (usuario admin: `admin` / `root`).
- **Detección de manos**: `Handtracking.py` (MediaPipe).
- **Clasificación de señas**: `Inferencia.py` / `cam_Inter.py` usan el modelo `last.pt` (YOLOv8 segmentación) sobre el recorte de la mano detectada.
- **Dataset**: `Dataset/` y `data/` contienen las imágenes usadas para entrenar el modelo.

## Requisitos

```
pip install -r requirements.txt
```

## Ejecutar

```
python main.py
```

## Notas

- Los pesos pre-entrenados `yolov8n-seg.pt`, `yolov8m-seg.pt` y `yolov8s-seg.pt` no se incluyen en el repo (no se usan en el código, solo `last.pt`). Se pueden descargar desde [Ultralytics](https://github.com/ultralytics/ultralytics) si se necesitan para reentrenar.
- `Accesos.db` no se versiona; se genera automáticamente la primera vez que se ejecuta la app.
