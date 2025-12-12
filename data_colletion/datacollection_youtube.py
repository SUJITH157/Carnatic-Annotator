# download_youtube_audio.py
import os
import requests
import yt_dlp

API_KEY = "YOUR_API_KEY"  # replace with your key or env var
SEARCH_QUERY = "Carnatic vocal solo"
MAX_RESULTS = 20
OUTPUT_PATH = r"C:\Users\nandh\Downloads\Carnatic Music"

def search_youtube_videos(query, max_results=5):
    base_url = "https://www.googleapis.com/youtube/v3/search"
    params = {"part": "snippet", "q": query, "type": "video", "maxResults": max_results, "key": API_KEY}
    r = requests.get(base_url, params=params)
    r.raise_for_status()
    items = r.json().get("items", [])
    return [f"https://www.youtube.com/watch?v={it['id']['videoId']}" for it in items]

def download_audio_with_ytdlp(video_url, output_path=OUTPUT_PATH):
    os.makedirs(output_path, exist_ok=True)
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}],
        # 'ffmpeg_location': r'C:\ffmpeg\bin',  # optional
        'quiet': True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])

if __name__ == "__main__":
    urls = search_youtube_videos(SEARCH_QUERY, MAX_RESULTS)
    for u in urls:
        print("Downloading:", u)
        download_audio_with_ytdlp(u)
    print("Done.")
