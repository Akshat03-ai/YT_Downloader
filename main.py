global video_save_path  # inserted
global thumbnail_save_path  # inserted
global current_y_position  # inserted
import os
import threading
from tkinter import *
from tkinter import ttk, messagebox, filedialog
from yt_dlp import YoutubeDL
import ttkbootstrap as tb
from ttkbootstrap.constants import *
import requests
from PIL import Image, ImageTk
from io import BytesIO
import random
import string
app = tb.Window(themename='flatly')
app.title('YT Downloader')
app.geometry('1920x1080')
video_save_path = ''
thumbnail_save_path = ''
current_y_position = 0

def select_video_path():
    global video_save_path  # inserted
    path = filedialog.askdirectory()
    if path:
        video_save_path = path
        video_path_label.config(text=f'Video Save Path: {path}')

def select_thumbnail_path():
    global thumbnail_save_path  # inserted
    path = filedialog.askdirectory()
    if path:
        thumbnail_save_path = path
        thumbnail_path_label.config(text=f'Thumbnail Save Path: {path}')

def fetch_video_info():
    urls = url_entry.get('1.0', 'end-1c').splitlines()
    if not urls:
        messagebox.showerror('Error', 'Please enter at least one YouTube URL.')
        return
    for url in urls:
        if url.strip():
            create_video_info_row(url.strip())

def create_video_info_row(url):
    global current_y_position  # inserted
    frame = ttk.Frame(canvas)
    canvas.create_window((0, current_y_position), window=frame, anchor=NW)
    video_label = ttk.Label(frame, text='Fetching info...', width=50, anchor='w')
    video_label.pack(side=LEFT, padx=(5, 10))
    quality_combobox = ttk.Combobox(frame, values=[], state='readonly', width=10)
    quality_combobox.pack(side=LEFT, padx=5)
    download_button = ttk.Button(frame, text='Download', bootstyle=SUCCESS, state=DISABLED)
    download_button.pack(side=LEFT, padx=5)
    progress_bar = ttk.Progressbar(frame, orient=HORIZONTAL, length=300, mode='determinate')
    progress_bar.pack(side=LEFT, padx=5)
    progress_label = ttk.Label(frame, text='0% | Speed: 0 MB/s | ETA: 0s', width=30)
    progress_label.pack(side=LEFT)
    current_y_position = current_y_position + 170
    threading.Thread(target=fetch_video_metadata, args=(url, video_label, quality_combobox, download_button, progress_bar, progress_label, frame), daemon=True).start()

def fetch_video_metadata(url, video_label, quality_combobox, download_button, progress_bar, progress_label, frame):
    try:
        original_url = url  # Store the original URL
        options = {'quiet': True, 'no_warnings': True}
        with YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Unknown Title')  # Get the title properly
            formats = info.get('formats', [])
            thumbnail_url = info.get('thumbnail', '')
            resolution_options = []
            for f in formats:
                if 'format_note' in f:
                    if 'audio' in f['ext'] and 'audio' not in resolution_options:
                        resolution_options.append('Audio Only')
                    else:
                        if '1080' in f['format_note']:
                            resolution_options.append('1080p')
                        else:
                            if '720' in f['format_note']:
                                resolution_options.append('720p')
                            else:
                                if '480' in f['format_note']:
                                    resolution_options.append('480p')
            quality_combobox['values'] = list(set(resolution_options))
            if resolution_options:
                quality_combobox.set(resolution_options[0])
            else:
                quality_combobox.set('Best Available')
            video_label.config(text=title)
            display_thumbnail(thumbnail_url, frame, video_label, download_button, progress_bar, progress_label)
            download_button.config(state=NORMAL, command=lambda: start_download(original_url, title, quality_combobox, progress_bar, progress_label))
    except Exception as e:
        video_label.config(text='Error fetching info')
        print(e)

def display_thumbnail(thumbnail_url, frame, video_label, download_button, progress_bar, progress_label):
    global current_y_position
    if thumbnail_url:
        try:
            response = requests.get(thumbnail_url)
            image_data = response.content
            image = Image.open(BytesIO(image_data))
            image = image.resize((350, 200))
            thumbnail_image = ImageTk.PhotoImage(image)
            thumbnail_label = ttk.Label(frame, image=thumbnail_image)
            thumbnail_label.image = thumbnail_image
            thumbnail_label.pack(side=LEFT, padx=(5, 10), pady=(10, 10))
            
            random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
            thumbnail_filename = f'thumbnail_{random_string}.jpg'  # Define the filename here
            
            thumbnail_download_button = ttk.Button(frame, text='Download Thumbnail', bootstyle=INFO, command=lambda: download_thumbnail(thumbnail_url, thumbnail_filename))
            thumbnail_download_button.pack(side=LEFT, padx=5)
            
            current_y_position = current_y_position + 220
            canvas.config(scrollregion=canvas.bbox('all'))
        except Exception as e:
            print(f'Failed to load thumbnail: {e}')

def download_thumbnail(thumbnail_url, filename):
    if not thumbnail_save_path:
        messagebox.showerror('Error', 'Please select a thumbnail save path first.')
        return
    try:
        thumbnail_path = os.path.join(thumbnail_save_path, filename)
        with open(thumbnail_path, 'wb') as f:
            response = requests.get(thumbnail_url)
            f.write(response.content)
            messagebox.showinfo('Success', f'Thumbnail saved at {thumbnail_path}')
    except Exception as e:
            messagebox.showerror('Error', f'Failed to download thumbnail: {e}')

def start_download(url, title, quality_combobox, progress_bar, progress_label):
    if not video_save_path:
        messagebox.showerror('Error', 'Please select a video save path first.')
        return
    selected_quality = quality_combobox.get()
    threading.Thread(target=download_video, args=(url, title, selected_quality, progress_bar, progress_label), daemon=True).start()

def download_video(url, title, quality, progress_bar, progress_label):
    try:
        import re
        clean_title = re.sub(r'[<>:"/\\|?*]', '', title)
        clean_title = clean_title.strip()
        clean_title = clean_title[:100]
        
        options = {
            'format': get_format_code(quality), 
            'outtmpl': os.path.join(video_save_path, f'{clean_title}.%(ext)s'), 
            'progress_hooks': [lambda d: progress_hook(d, progress_bar, progress_label)], 
            'quiet': True,
            # More aggressive bypass
            'extractor_args': {
                'youtube': {
                    'player_client': ['android', 'web'],
                    'player_skip': ['configs', 'webpage']
                }
            },
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36',
                'X-YouTube-Client-Name': '1',
                'X-YouTube-Client-Version': '2.20211217.00.00',
            },
        }
        with YoutubeDL(options) as ydl:
            ydl.download([url])
            app.after(0, lambda: progress_label.config(text='Download Complete'))
    except Exception as e:
        messagebox.showerror('Error', f'Failed to download video: {str(e)}')

def get_format_code(quality):
    if quality == '1080p':
        return 'bestvideo[height<=1080]+bestaudio/best'
    if quality == '720p':
        return 'bestvideo[height<=720]+bestaudio/best'
    if quality == '480p':
        return 'bestvideo[height<=480]+bestaudio/best'
    if quality == 'Audio Only':
        return 'bestaudio'
    return 'best'

def progress_hook(d, progress_bar, progress_label):
    if d['status'] == 'downloading':
        total_bytes = d.get('total_bytes') or d.get('total_bytes_estimate') or 1
        downloaded_bytes = d.get('downloaded_bytes', 0)
        speed = d.get('speed', 0)
        eta = d.get('eta', 0)
        
        # Make sure we don't divide by zero or None
        if total_bytes and total_bytes > 0:
            percent = int((downloaded_bytes / total_bytes) * 100)
        else:
            percent = 0
            
        speed_mb = speed / 1048576 if speed else 0  # Convert to MB/s
            
        app.after(0, lambda: [
            progress_bar.config(value=percent), 
            progress_label.config(text=f'{percent}% | Speed: {speed_mb:.2f} MB/s | ETA: {eta} seconds')
        ])
            
title_label = ttk.Label(app, text='Akshat YT Downloader', font=('Chiller', 40, 'bold'))
title_label.pack(pady=10)
url_label = ttk.Label(app, text='Enter YouTube URLs (one per line):')
url_label.pack(anchor=W, padx=10)
url_entry = Text(app, height=5, wrap=WORD)
url_entry.pack(fill=X, padx=10, pady=5)
fetch_button = ttk.Button(app, text='Fetch Video Info', bootstyle=SUCCESS, command=fetch_video_info)
fetch_button.pack(pady=5)
options_frame = ttk.LabelFrame(app, text='Download Options')
options_frame.pack(fill=X, padx=10, pady=10)
video_path_button = ttk.Button(options_frame, text='Select Video Save Path', command=select_video_path)
video_path_button.grid(row=0, column=0, padx=5)
thumbnail_path_button = ttk.Button(options_frame, text='Select Thumbnail Save Path', command=select_thumbnail_path)
thumbnail_path_button.grid(row=0, column=1, padx=5)
video_path_label = ttk.Label(options_frame, text='Video Save Path: Not Selected')
video_path_label.grid(row=1, column=0, padx=5)
thumbnail_path_label = ttk.Label(options_frame, text='Thumbnail Save Path: Not Selected')
thumbnail_path_label.grid(row=1, column=1, padx=5)
canvas_frame = ttk.Frame(app)
canvas_frame.pack(fill=BOTH, expand=True)
canvas = Canvas(canvas_frame)
scrollbar = ttk.Scrollbar(canvas_frame, orient=VERTICAL, command=canvas.yview)
canvas.config(yscrollcommand=scrollbar.set)
scrollbar.pack(side=RIGHT, fill=Y)
canvas.pack(fill=BOTH, expand=True)
app.mainloop()