import yt_dlp
from moviepy import VideoFileClip

def download_video(url, output_path="video.mp4"):
    ydl_opts = {
        "format": "mp4[height<=720]/best",  
        "outtmpl": output_path,
        "merge_output_format": "mp4",                  
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return output_path

video_url = "https://www.youtube.com/shorts/NDIq_6ix8eY"
file_path = download_video(video_url)
print("Video saved at:", file_path)


def extract_audio(video_path, audio_path="audio.mp3"):
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_path)
    return audio_path

file_path = extract_audio("video.mp4")
print("Audio Extracted at: ", file_path)