# YouTube Video Downloader

Este proyecto permite descargar videos de YouTube usando Python y la librería yt-dlp.

## Requisitos
- Python 3.7+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [ffmpeg](https://ffmpeg.org/) (para la conversión de video)

## Instalación

Instala las dependencias ejecutando:

```
pip install yt-dlp
```

Asegúrate de tener ffmpeg instalado y accesible desde tu PATH.

## Uso

Ejecuta el script desde la terminal:

```
python src/download_youtube.py "<URL del video de YouTube>"
```

Los videos se guardarán en la carpeta `downloads/`.

## Buenas prácticas
- Documenta tu código y funciones.
- Maneja errores y excepciones.
- Usa variables descriptivas y tipado.
- Mantén el código limpio y modular.
- Incluye instrucciones de uso y dependencias.

## Licencia
MIT
