import yt_dlp
from moviepy import VideoFileClip
import os
import platform

def get_download_path():
    system = platform.system()

    if system == "Windows":
        return os.path.join(os.environ["USERPROFILE"], "Downloads")
    elif system == "Darwin":
        return os.path.join(os.path.expanduser("~"), "Downloads")
    elif system == "Linux":
        return os.path.join(os.path.expanduser("~"), "Downloads")
    else:
        return os.getcwd() 


def download_video(url):
    download_folder = get_download_path()
    output_path = os.path.join(download_folder, "%(title)s.%(ext)s")
    ydl_opts = {
        "format": "mp4[height<=720]/best",  
        "outtmpl": output_path,
        "merge_output_format": "mp4",                  
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print("Video saved at:", download_folder)


video_url = "https://www.instagram.com/reel/DWstJXuiIty/?utm_source=ig_web_copy_link&igsh=NTc4MTIwNjQ2YQ=="
download_video(video_url)


# def extract_audio(video_path, audio_path="audio.mp3"):
#     video = VideoFileClip(video_path)
#     video.audio.write_audiofile(audio_path)
#     return audio_path

# file_path = extract_audio("video.mp4")
# print("Audio Extracted at: ", file_path)