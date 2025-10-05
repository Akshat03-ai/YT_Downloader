# YouTube Downloader

A modern, feature-rich YouTube video downloader built with Python and ttkbootstrap for a sleek GUI interface.

![YouTube Downloader](https://img.shields.io/badge/YouTube-Downloader-red?style=for-the-badge&logo=youtube)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue?style=for-the-badge&logo=python)

## 📸 Screenshots

### Main Interface
![UI](screenshots/ui.png)

### Download in Progress  
![Downloading](screenshots/downloading.png)

## ✨ Features

- 🎥 **Download YouTube videos** in multiple qualities (1080p, 720p, 480p)
- 🔊 **Audio-only download** option
- 🖼️ **Thumbnail download** capability
- 🎨 **Modern GUI** with ttkbootstrap styling
- 📊 **Real-time progress** with speed and ETA
- 🔄 **Batch processing** - download multiple videos at once
- 📁 **Custom save paths** for videos and thumbnails

## 🚀 Installation

### Method 1: Using Pre-built Executable 
1. Go to the Release Section
2. Download `YT_Downloader.exe`
3. Run it directly - no installation required!

### Method 2: From Source
#### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- yt-dlp
- ttkbootstrap
- Pillow
- requests

#### Step 1: Clone the repository

git clone https://github.com/Akshat03-ai/YT_Downloader.git

cd YT_Downloader

#### Step 2: Install dependencies

pip install -r requirements.txt

#### Step 3: Run the application

python main.py

### 🎮 Usage

1. Run the application (either using the executable or Python)

2. Using the interface:

 - Paste YouTube URLs (one per line)
 - Click "Fetch Video Info" to load video details and thumbnails
 - Select download quality from dropdown
 - Choose save paths for videos and thumbnails
 - Click "Download" to start downloading
 - Monitor progress with real-time speed and ETA

### 🎯 Supported Qualities

- 1080p (Full HD)
- 720p (HD)
- 480p (SD)

### ⚠️ Important Notes

This tool is for personal use only

Respect YouTube's Terms of Service

Download only content you have permission to access

Some videos may be restricted by the uploader

## 🐛 Troubleshooting

### Common Issues:

1. **403 Forbidden Error**: 
   - The application uses special headers to bypass restrictions
   - Ensure you have the latest version

2. **Download Fails**:
   - Check your internet connection
   - Verify the YouTube URL is valid
   - Try a different video quality

3. **Thumbnail Not Loading**:
   - Check thumbnail save path is selected
   - Ensure stable internet connection

4. **App Won't Start**:
   - If using executable, try running as Administrator
   - If using source, ensure all dependencies are installed

5. **No Videos Found**:
   - Make sure YouTube URLs are properly formatted
   - Check if the video is available in your region
   - Try a different video to test

6. **Slow Downloads**:
   - This depends on your internet speed and YouTube's servers
   - Try downloading during off-peak hours
   - Check if other downloads are using your bandwidth

## ⚖️ Disclaimer

This software is intended for educational purposes only. Users are responsible for complying with YouTube's Terms of Service and applicable laws in their country.