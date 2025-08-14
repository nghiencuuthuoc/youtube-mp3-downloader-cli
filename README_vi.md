# 🎵 Trình tải MP3 YouTube qua dòng lệnh

Công cụ Python nhẹ giúp **trích xuất URL video từ kênh hoặc playlist YouTube** và **tải về dưới dạng file MP3** với khả năng quản lý thư mục gọn gàng.

## ✨ Tính năng
- Trích xuất URL video từ:
  - 📺 **Kênh** YouTube
  - 📋 **Playlist** YouTube
- Tải video dưới dạng **MP3 chất lượng cao (192 kbps)**.
- Lưu file `.mp3` và `.txt` log trong **thư mục đầu ra do người dùng chỉ định**.
- Tự động bỏ qua các file đã tải.
- Tách riêng log cho các link thành công (`url_yt_done.txt`) và link lỗi (`url_yt_error.txt`).

---

## 📦 Cài đặt

1. **Tải repo về**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/youtube-mp3-downloader-cli.git
   cd youtube-mp3-downloader-cli
   ```

2. **Cài thư viện cần thiết**:
   ```bash
   pip install yt-dlp
   ```

3. (Tuỳ chọn) Tạo môi trường ảo:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate   # Windows
   ```

---

## 🚀 Cách sử dụng

### 1. Lấy danh sách URL video

#### Từ **kênh** YouTube:
```bash
python 1_get_yt_urls_input_channel.py -u "https://www.youtube.com/@TenKenh" -i "E:\ThuMucMP3\Kenh"
```

#### Từ **playlist** YouTube:
```bash
python 1_get_url_yt_input_pl.py -p "https://www.youtube.com/playlist?list=PLAYLIST_ID" -i "E:\ThuMucMP3\Playlist"
```

- `-u` : URL kênh YouTube  
- `-p` : URL playlist YouTube  
- `-i` : Thư mục lưu file `.mp3` và `.txt` (sẽ tự tạo nếu chưa có)

---

### 2. Tải MP3
Sau khi có file `url_yt.txt` trong thư mục đầu ra, chạy:
```bash
python 2_down_mp3_url_yt.py -i "E:\ThuMucMP3\Kenh"
```

Chương trình sẽ:
- Tải file MP3 vào thư mục đã chọn.
- Cập nhật:
  - `url_yt_done.txt` → Link tải thành công
  - `url_yt_error.txt` → Link tải lỗi (có thể chạy lại sau)

---

## 📂 Cấu trúc thư mục đầu ra
Ví dụ (`E:\ThuMucMP3\Kenh`):
```
E:\ThuMucMP3\Kenh\
│
├── url_yt.txt
├── url_yt_done.txt
├── url_yt_error.txt
├── video1.mp3
├── video2.mp3
└── ...
```

---

## 🔄 Quy trình gợi ý
1. Lấy danh sách video:
   ```bash
   python 1_get_yt_urls_input_channel.py -u "https://www.youtube.com/@PhatHoc" -i "E:\PhatHoc\TTQ"
   ```
2. Tải MP3:
   ```bash
   python 2_down_mp3_url_yt.py -i "E:\PhatHoc\TTQ"
   ```

---

## 💡 Mẹo sử dụng
- Có thể dùng nhiều thư mục `-i` cho các kênh hoặc playlist khác nhau.
- Nếu một số file bị lỗi, chỉ cần chạy lại bước 2 — chương trình sẽ bỏ qua file đã tải và thử lại file lỗi.
- Muốn tăng chất lượng MP3, chỉnh `preferredquality` trong code (`192` → `320`).

---

## 📜 Giấy phép
MIT License. Xem [LICENSE](LICENSE) để biết chi tiết.
