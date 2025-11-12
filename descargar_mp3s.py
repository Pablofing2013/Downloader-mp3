import subprocess
import sys
import os

def descargar_mp3(link):
    comando = ["yt-dlp", "-x", "--audio-format", "mp3", link]
    subprocess.run(comando)

def main():
    if len(sys.argv) < 2:
        print("Uso: python descargar_mp3.py links.txt")
        print("O: python descargar_mp3.py https://youtu.be/abc123 https://youtu.be/xyz456")
        return

    entrada = sys.argv[1]

    if os.path.isfile(entrada):
        with open(entrada, "r", encoding="utf-8") as f:
            links = [line.strip() for line in f if line.strip()]
    else:
        links = sys.argv[1:]

    for link in links:
        print(f"Descargando: {link}")
        descargar_mp3(link)

if __name__ == "__main__":
    main()

