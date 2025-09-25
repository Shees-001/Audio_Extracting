import yt_dlp
import moviepy

def download_video(url, output_path = "video.mp4"):
    ydl_opts = {
        "format" :"bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]",
        "outtmpl" : output_path,
        "merge_output_format" : "mp4"
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return output_path    

video_url = "https://www.youtube.com/watch?v=xS5Jg1O35Rs&t=155s"
file_path = download_video(video_url, "practice_video.mp4")
print("Video Saved at file path", file_path)