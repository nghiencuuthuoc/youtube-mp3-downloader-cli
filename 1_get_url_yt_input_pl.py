import yt_dlp
import argparse
import os

DEFAULT_PL = "https://www.youtube.com/playlist?list=PLTUVTlI0NHrnNI0tvdzAlbYpHC4o5vxOM"

def main():
    parser = argparse.ArgumentParser(description="Extract YouTube video URLs from a playlist")
    parser.add_argument("-p", "--playlist", help="YouTube playlist URL", default=None)
    parser.add_argument("-i", "--output", required=True, help="Output folder to save url_yt.txt")
    args = parser.parse_args()

    output_folder = os.path.abspath(args.output)
    os.makedirs(output_folder, exist_ok=True)
    output_file = os.path.join(output_folder, "url_yt.txt")

    playlist_url = args.playlist
    if not playlist_url:
        # fallback tương thích với phiên bản cũ: cho phép nhập nếu không truyền -p
        playlist_url = input(f"Enter YouTube playlist URL (or press Enter for default): ").strip()
        if not playlist_url:
            playlist_url = DEFAULT_PL

    ydl_opts = {
        "quiet": True,
        "extract_flat": True,
        "skip_download": True,
        "dump_single_json": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(playlist_url, download=False)
        entries = info.get("entries", []) or []
        urls = [f"https://www.youtube.com/watch?v={e['id']}" for e in entries if e and e.get("id")]

    with open(output_file, "w", encoding="utf-8") as f:
        for url in urls:
            f.write(url + "\n")

    print(f"✅ Saved {len(urls)} video URLs to {output_file}")

if __name__ == "__main__":
    main()
