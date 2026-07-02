import yt_dlp
import sys
import os

DOWNLOAD_DIR = os.path.join(os.path.expanduser("~"), "Music", "Downloads")

def download(query: str):
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    if not query.startswith("http"):
        query = f"ytsearch1:{query}"

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s"),
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
        "quiet": False,
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([query])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python music.py <URL or search term>")
        print('Example: python music.py "Bohemian Rhapsody Queen"')
        sys.exit(1)

    query = " ".join(sys.argv[1:])
    print(f"Downloading: {query}")
    print(f"Saving to: {DOWNLOAD_DIR}")
    download(query)
    print("Done!")
