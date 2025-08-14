Mình sẽ viết hướng dẫn sử dụng đầy đủ để bạn hoặc người khác chỉ cần làm theo là chạy được cả 3 file (1_get_yt_urls_input_channel.py, 1_get_url_yt_input_pl.py, 2_down_mp3_url_yt.py) với tùy chọn -i để chỉ định thư mục lưu MP3 và file .txt.
________________________________________
📄 HƯỚNG DẪN SỬ DỤNG – TẢI MP3 YOUTUBE VỀ THƯ MỤC CHỈ ĐỊNH
1. 📦 Chuẩn bị môi trường
1.	Cài Python 3.8+ (khuyến nghị 3.10+).
2.	Mở Command Prompt hoặc PowerShell.
3.	Cài thư viện cần thiết:
4.	pip install yt-dlp
________________________________________
2. 📂 Thư mục làm việc
Bạn cần có 3 file Python:
•	1_get_yt_urls_input_channel.py → Lấy URL video từ kênh YouTube.
•	1_get_url_yt_input_pl.py → Lấy URL video từ playlist YouTube.
•	2_down_mp3_url_yt.py → Tải MP3 từ danh sách URL trong file url_yt.txt.
Tất cả file .txt và .mp3 sẽ được lưu trong thư mục bạn chỉ định qua tham số -i.
________________________________________
3. 🔍 Lấy danh sách video
Cách 1 – Lấy từ kênh YouTube
python 1_get_yt_urls_input_channel.py -u "https://www.youtube.com/@TenKenh" -i "E:\PhatHoc\TTQ"
•	-u : URL kênh YouTube.
•	-i : Thư mục để lưu url_yt.txt. Nếu chưa tồn tại sẽ được tạo mới.
Cách 2 – Lấy từ playlist YouTube
python 1_get_url_yt_input_pl.py -p "https://www.youtube.com/playlist?list=XXXX" -i "E:\PhatHoc\TTQ"
•	-p : URL playlist YouTube.
•	-i : Thư mục để lưu url_yt.txt.
Nếu không nhập -p, chương trình sẽ hỏi. Nhấn Enter để dùng playlist mặc định.
________________________________________
4. ⏬ Tải MP3
Sau khi đã có file url_yt.txt trong thư mục -i, chạy:
python 2_down_mp3_url_yt.py -i "E:\PhatHoc\TTQ"
•	Chương trình sẽ đọc url_yt.txt và tải từng video về MP3.
•	File MP3 lưu vào thư mục -i.
•	url_yt_done.txt chứa danh sách đã tải thành công.
•	url_yt_error.txt chứa danh sách tải lỗi (có thể chạy lại để thử).
________________________________________
5. 🔄 Quy trình gợi ý
1.	Bước 1: Lấy danh sách video từ kênh hoặc playlist.
Ví dụ:
2.	python 1_get_yt_urls_input_channel.py -u "https://www.youtube.com/@PhatHoc" -i "E:\PhatHoc\TTQ"
3.	Bước 2: Tải MP3.
4.	python 2_down_mp3_url_yt.py -i "E:\PhatHoc\TTQ"
________________________________________
6. 📌 Mẹo sử dụng
•	Có thể tạo nhiều thư mục -i khác nhau để lưu từng kênh hoặc playlist riêng.
•	Nếu bị lỗi kết nối, chỉ cần chạy lại 2_down_mp3_url_yt.py, script sẽ bỏ qua file đã tải và chỉ tải file chưa thành công.
•	Bạn có thể chỉnh chất lượng MP3 bằng tham số preferredquality trong code (192 → 320).
________________________________________
Nếu bạn muốn, mình có thể gộp 3 file thành 1 file duy nhất, chỉ cần chạy 1 lệnh là:
python yt_mp3_tool.py --channel "https://www.youtube.com/@PhatHoc" -i "E:\PhatHoc\TTQ"
hoặc
python yt_mp3_tool.py --playlist "https://www.youtube.com/playlist?list=XXXX" -i "E:\PhatHoc\TTQ"
→ Lấy URL và tải MP3 luôn, không cần chạy 2 bước.
Bạn có muốn mình viết luôn bản gộp này không? Như vậy sẽ tiện hơn nhiều.

