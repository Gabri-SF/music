# Music Downloader

Downloads music as MP3 from YouTube. Files are saved to `~/Music/Downloads/`.

## Requirements

- Python 3.x
- yt-dlp: `python -m pip install yt-dlp`
- FFmpeg: `winget install ffmpeg`

## Usage

```bash
# Search by name
python music.py Bohemian Rhapsody Queen

# Use a direct URL
python music.py https://www.youtube.com/watch?v=...
```

## Notes

- No quotes needed for search terms
- Playlists are ignored — downloads one song at a time
- Audio quality: 192kbps MP3
