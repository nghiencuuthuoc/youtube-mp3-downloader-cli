# 🎵 YouTube MP3 Downloader CLI

A lightweight Python CLI tool to **extract video URLs from YouTube channels or playlists** and **download them as MP3 files** with folder-based organization.

## ✨ Features
- Extract video URLs from:
  - 📺 A YouTube **channel**
  - 📋 A YouTube **playlist**
- Download videos as **high-quality MP3 (192 kbps)**.
- Organize `.mp3` and `.txt` logs in a **custom output folder**.
- Automatic skip for already-downloaded files.
- Separate logs for success (`url_yt_done.txt`) and errors (`url_yt_error.txt`).

---

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/youtube-mp3-downloader-cli.git
   cd youtube-mp3-downloader-cli
   ```

2. **Install dependencies**:
   ```bash
   pip install yt-dlp
   ```

3. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

---

## 🚀 Usage

### 1. Extract video URLs

#### From a **YouTube channel**:
```bash
python 1_get_yt_urls_input_channel.py -u "https://www.youtube.com/@ChannelName" -i "E:\MyMP3s\ChannelFolder"
```

#### From a **YouTube playlist**:
```bash
python 1_get_url_yt_input_pl.py -p "https://www.youtube.com/playlist?list=PLAYLIST_ID" -i "E:\MyMP3s\PlaylistFolder"
```

- `-u` : Channel URL  
- `-p` : Playlist URL  
- `-i` : Output folder for `.mp3` and `.txt` files (will be created if not exists)

---

### 2. Download MP3s
Once you have the `url_yt.txt` in your output folder:
```bash
python 2_down_mp3_url_yt.py -i "E:\MyMP3s\ChannelFolder"
```

This will:
- Download MP3 files into the same folder.
- Update:
  - `url_yt_done.txt` → URLs downloaded successfully
  - `url_yt_error.txt` → URLs that failed (can retry later)

---

## 📂 Output Folder Structure
Example (`E:\MyMP3s\ChannelFolder`):
```
E:\MyMP3s\ChannelFolder\
│
├── url_yt.txt
├── url_yt_done.txt
├── url_yt_error.txt
├── video1.mp3
├── video2.mp3
└── ...
```

---

## 🔄 Suggested Workflow
1. Extract video URLs:
   ```bash
   python 1_get_yt_urls_input_channel.py -u "https://www.youtube.com/@PhatHoc" -i "E:\PhatHoc\TTQ"
   ```
2. Download MP3s:
   ```bash
   python 2_down_mp3_url_yt.py -i "E:\PhatHoc\TTQ"
   ```

---

## 💡 Tips
- You can have different `-i` folders for different channels or playlists.
- If some files fail, just rerun step 2 — it will skip downloaded files and retry the failed ones.
- To increase MP3 quality, change `preferredquality` in the code (`192` → `320`).

---

## 📜 License
MIT License. See [LICENSE](LICENSE) for details.
