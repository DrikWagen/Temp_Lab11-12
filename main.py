import datetime
import yt_dlp
import os

type_download = input("Download video or music? (1 - Video, 2 - Music):")
date = str(datetime.datetime.now().date()) + "_" + str(datetime.datetime.now().strftime("%H-%M"))
print(date)
URLS = list(map(str, input("Enter download link(s):").split()))

if type_download == "1":

    path_folder = os.path.join(os.path.expanduser("~"), "Videos", "PythonTube" , date)  # create folder for download
    os.makedirs(path_folder, exist_ok=True)
    outtmpl = os.path.join(path_folder, "%(title)s.%(ext)s")  # make outtmpl path
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[vcodec!=av01]',
        'ffmpeg_location': r'C:\ffmpeg\bin',
        'outtmpl': outtmpl,
        'retries': 10,
        'fragment_retries': 10
    }
else:
    path_folder = os.path.join(os.path.expanduser("~"), "Music", "PythonTubeAudio",date)  # create folder for download
    os.makedirs(path_folder, exist_ok=True)
    outtmpl = os.path.join(path_folder, "%(title)s.%(ext)s")  # make outtmpl path
    
    ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': outtmpl,
    'ffmpeg_location': r'C:\ffmpeg\bin',
    'retries': 10,
    'fragment_retries': 10,

    'dump_intermediate_pages': False,

    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '320',
    }]
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    error_code = ydl.download(URLS)
