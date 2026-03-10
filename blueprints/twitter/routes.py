from flask import Blueprint, render_template, request, jsonify
from yt_dlp import YoutubeDL
import os
import threading
import time

twitter_bp = Blueprint(
    'twitter_bp', __name__,
    template_folder='../../templates',
    static_folder='../../static'
)

@twitter_bp.route('/')
def index():
    return render_template('twitter.html')

def delete_file_after_delay(path, delay):
    """Deletes a file after a specified delay."""
    time.sleep(delay)
    try:
        os.remove(path)
        print(f"Successfully deleted {path}")
    except OSError as e:
        print(f"Error deleting file {path}: {e.strerror}")

@twitter_bp.route('/download', methods=['POST'])
def download():
    data = request.get_json()
    url = data.get('url')

    if not url:
        return jsonify({'error': 'URL is required'}), 400

    # Replace x.com with twitter.com for yt-dlp compatibility
    if 'x.com' in url:
        url = url.replace('x.com', 'twitter.com')

    video_path = f'static/videos/{time.time()}.mp4'

    ydl_opts = {
        'outtmpl': video_path,
        'format': 'mp4',
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
        }
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        return jsonify({'error': f'Failed to download video: {str(e)}'}), 500

    # Schedule the file for deletion after 10 minutes (600 seconds)
    threading.Thread(target=delete_file_after_delay, args=(video_path, 600)).start()

    stream_url = f'/{video_path}'
    download_url = f'/{video_path}'

    return jsonify({'stream_url': stream_url, 'download_url': download_url})
