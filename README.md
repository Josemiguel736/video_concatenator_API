Aquí tienes un archivo `README.md` profesional, estructurado y claro para tu proyecto. Está diseñado para que cualquier persona (o tú mismo en el futuro) pueda entender cómo instalarlo y usarlo.

---

# 🎬 Video Concatenator API

Este proyecto es una herramienta de procesamiento de video automatizada que expone una **API Flask** para concatenar clips de video localizados en subcarpetas, basándose en criterios de duración máxima.

Utiliza **MoviePy** con optimización de CPU (multithreading) para un renderizado eficiente.

## 🚀 Características

* **Procesamiento por Carpetas:** Escanea un directorio principal y concatena los videos dentro de cada subcarpeta de forma independiente.
* **Filtro de Duración:** Solo incluye videos que no superen el tiempo máximo especificado.
* **Optimización de Recursos:** * Uso de `os.cpu_count()` para aprovechar todos los núcleos del procesador.
    * Gestión estricta de memoria cerrando los clips tras su uso.
* **API REST:** Interfaz sencilla para disparar el proceso mediante peticiones HTTP.

## 🛠️ Requisitos previos

Antes de comenzar, asegúrate de tener instalado:
* **Python 3.8+**
* **FFmpeg** (requerido por MoviePy para el renderizado de video).

## 📦 Instalación

1.  **Clona este repositorio o descarga los archivos:**
    ```bash
    git clone <url-del-repositorio>
    cd video_concatenator_portal
    ```

2.  **Crea un entorno virtual (Recomendado):**
    ```bash
    python -m venv venv
    # En Windows:
    .\venv\Scripts\activate
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install flask moviepy proglog
    ```

## ⚙️ Uso

### 1. Iniciar el servidor
Ejecuta el archivo principal de la API:
```bash
python main.py
```
El servidor se iniciará por defecto en `http://127.0.0.1:5000`.

### 2. Realizar una petición
Para iniciar la concatenación, envía una petición **GET** o **POST** al endpoint `/concatenator/` con los siguientes parámetros:

* `input_dir`: La ruta absoluta de la carpeta que contiene las subcarpetas con videos.
* `max_duration`: Duración máxima permitida por clip (en segundos).

**Ejemplo de URL:**
```text
http://127.0.0.1:5000/concatenator/?input_dir=C:/Videos/Proyectos&max_duration=15
```

## 📂 Estructura de Archivos

```text
.
├── main.py              # Servidor Flask y Endpoints
├── concatenator.py     # Lógica de procesamiento de video (MoviePy)
└── README.md           # Documentación del proyecto
```

## ⚠️ Notas de importancia

* **Rutas en Windows:** Si envías rutas mediante la URL, asegúrate de usar barras diagonales `/` o escapar las barras invertidas `\\` para evitar errores de caracteres.
* **Formatos admitidos:** Actualmente filtra archivos con extensión `.mp4`, `.avi` y `.mov`.
* **Salida:** Los archivos resultantes se guardarán en el `input_dir` con el nombre `{nombre_carpeta}_completed.mp4`.

## 🛠️ Tecnologías utilizadas

* [Flask](https://flask.palletsprojects.com/) - Framework web.
* [MoviePy](https://zulko.github.io/moviepy/) - Edición de video por software.
* [Pathlib](https://docs.python.org/3/library/pathlib.html) - Gestión de rutas de sistema.

---
**Desarrollado como parte del proyecto Video Concatenator Portal.**

## Próximos pasos

* Añadir posibilidad de recortar parte de un video.
* Añadir opcion de pausa en el clip.
* Instalador.
