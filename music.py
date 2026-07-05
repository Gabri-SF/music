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

def download_many(queries: list[str]):
    total = len(queries)
    failed = []
    for i, query in enumerate(queries, start=1):
        print(f"\n[{i}/{total}] Downloading: {query}")
        try:
            download(query)
        except Exception as e:
            print(f"FAILED: {query} ({e})")
            failed.append(query)

    print(f"\nDone! {total - len(failed)}/{total} succeeded.")
    if failed:
        print("Failed:")
        for query in failed:
            print(f"  - {query}")

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] in ("-f", "--file"):
        with open(sys.argv[2], encoding="utf-8") as f:
            queries = [line.strip() for line in f if line.strip()]
        print(f"Saving to: {DOWNLOAD_DIR}")
        download_many(queries)
    elif len(sys.argv) < 2:
        if not sys.stdin.isatty():
            queries = [line.strip() for line in sys.stdin if line.strip()]
            if not queries:
                print("No songs provided on stdin.")
                sys.exit(1)
            print(f"Saving to: {DOWNLOAD_DIR}")
            download_many(queries)
        else:
            print("Usage:")
            print('  python music.py <URL or search term>')
            print('  python music.py -f songs.txt          # one song per line')
            print('  python music.py < songs.txt            # pipe list via stdin')
            sys.exit(1)
    else:
        query = " ".join(sys.argv[1:])
        print(f"Saving to: {DOWNLOAD_DIR}")
        download_many([query])
