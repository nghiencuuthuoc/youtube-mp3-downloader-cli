import os
import yt_dlp
import argparse

def read_lines(filepath):
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    return []

def write_lines(filepath, lines):
    with open(filepath, "w", encoding="utf-8") as f:
        f.write('\n'.join(lines) + '\n')

def append_line(filepath, line):
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(line + '\n')

def get_expected_mp3_filename(url, output_folder):
    ydl_opts = {
        'quiet': True,
        'skip_download': True,
        'outtmpl': os.path.join(output_folder, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
        }]
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            title = info.get('title', '').strip()
            for ch in '\\/:*?"<>|':
                title = title.replace(ch, '_')
            filename = os.path.join(output_folder, f"{title}.mp3")
            return filename
    except Exception as e:
        print(f"⚠️  Could not get info for: {url} ({e})")
        return None

def mp3_exists(url, output_folder):
    filename = get_expected_mp3_filename(url, output_folder)
    if filename:
        return os.path.exists(filename)
    return False

def main():
    parser = argparse.ArgumentParser(description="Download YouTube MP3 list with output folder option")
    parser.add_argument("-i", "--output", required=True, help="Output folder for MP3 and log files")
    args = parser.parse_args()

    output_folder = os.path.abspath(args.output)
    os.makedirs(output_folder, exist_ok=True)

    input_file = os.path.join(output_folder, "url_yt.txt")
    done_file = os.path.join(output_folder, "url_yt_done.txt")
    error_file = os.path.join(output_folder, "url_yt_error.txt")

    urls = read_lines(input_file)
    done_urls = set(read_lines(done_file))
    error_urls = set(read_lines(error_file))

    urls = [url for url in urls if url not in done_urls and url not in error_urls]

    for url in urls:
        print(f"\n==> Check: {url}")
        if mp3_exists(url, output_folder):
            print("⚡ MP3 file already exists, skipping.")
            append_line(done_file, url)
            remain_urls = read_lines(input_file)
            if url in remain_urls:
                remain_urls.remove(url)
                write_lines(input_file, remain_urls)
            continue

        print("⏬ Downloading MP3...")
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': os.path.join(output_folder, '%(title)s.%(ext)s'),
            'quiet': False,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'noplaylist': True,
        }
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            append_line(done_file, url)
            print(f"✅ Success: {url}")
        except Exception as e:
            print(f"❌ Error: {url} ({e})")
            append_line(error_file, url)

        remain_urls = read_lines(input_file)
        if url in remain_urls:
            remain_urls.remove(url)
            write_lines(input_file, remain_urls)

if __name__ == "__main__":
    main()
    print("==> Done! Check your output folder for MP3 and log files.")
