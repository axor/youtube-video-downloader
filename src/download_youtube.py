
"""
download_youtube.py
-------------------
Script para descargar videos de YouTube usando yt-dlp.

Uso:
    python download_youtube.py <URL de YouTube>

Requisitos:
    - yt-dlp
    - ffmpeg (para la conversión de video)

"""

import os
from pathlib import Path
from yt_dlp import YoutubeDL
import sys

# Carpeta de descargas
DOWNLOADS_DIR = "downloads"

# Crear carpeta si no existe
Path(DOWNLOADS_DIR).mkdir(parents=True, exist_ok=True)

def download_video(url: str) -> None:
    """
    Descarga un video de YouTube en la mejor calidad disponible.

    Args:
        url (str): URL del video de YouTube.
    """
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": os.path.join(DOWNLOADS_DIR, "%(title)s.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegVideoConvertor",
                "preferedformat": "mp4",
            }
        ],
        "quiet": False,
    }
    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            print(f"Descargado: {info.get('title', 'video')} en {DOWNLOADS_DIR}")
    except Exception as e:
        print(f"Error al descargar el video: {e}")

def main():
    """
    Función principal. Procesa los argumentos y ejecuta la descarga.
    """
    if len(sys.argv) < 2:
        print("Uso: python download_youtube.py <URL de YouTube>")
        sys.exit(1)
    url = sys.argv[1]
    download_video(url)

if __name__ == "__main__":
    main()
