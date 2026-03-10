import os
import yt_dlp
import threading
import time
from flask import (
    Blueprint, request, jsonify, render_template, send_from_directory, current_app
)

# Define the Blueprint
tiktok_bp = Blueprint(
    'tiktok_bp', __name__,
    template_folder='../../templates',
    static_folder='../../static'
)

VIDEO_DIR = os.path.join(os.getcwd(), 'static', 'videos')

def delete_file_after_delay(path, delay):
    """Deletes a file after a specified delay in seconds in a background thread."""
    time.sleep(delay)
    try:
        os.remove(path)
        print(f"Successfully deleted {path} after {delay} seconds.")
    except OSError as e:
        print(f"Error deleting file {path}: {e}")

@tiktok_bp.route('/')
def index():
    return render_template('tiktok.html')

@tiktok_bp.route('/download', methods=['POST'])
def download():
    print(f"--- New Download Request ---")
    print(f"Request Headers:\n{request.headers}")
    print(f"Request Raw Body:\n{request.get_data(as_text=True)}")
    
    data = request.get_json()
    if not data:
        print("!!! Error: Failed to parse JSON from request.")
        return jsonify({'error': 'Invalid request: Could not parse JSON.'}), 400

    print(f"Parsed JSON Data: {data}")
    url = data.get('url')
    quality = data.get('quality', '720p')

    if not url:
        print("!!! Error: URL is missing from JSON.")
        return jsonify({'error': 'URL is required'}), 400

    try:
        if quality == 'hd':
            format_string = 'bestvideo[height>=1080][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
        elif quality == '720p':
            format_string = 'bestvideo[height=720][ext=mp4]+bestaudio[ext=m4a]/best[height=720][ext=mp4]/best'
        else: # sd
            format_string = 'bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480][ext=mp4]/best'

        ydl_opts = {
            'format': format_string,
            'outtmpl': os.path.join(VIDEO_DIR, '%(id)s.%(ext)s'),
            'cookies': 'cookies.txt',
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
            }
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("Starting video download with yt-dlp...")
            info = ydl.extract_info(url, download=True)
            if not info.get('requested_downloads'):
                print("Initial format failed, retrying with fallback...")
                ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
                with yt_dlp.YoutubeDL(ydl_opts) as ydl_retry:
                    info = ydl_retry.extract_info(url, download=True)
                    if not info.get('requested_downloads'):
                        print("!!! Error: Fallback format also failed.")
                        return jsonify({'error': 'Could not find a downloadable format for this video.'}), 500

            downloaded_file = info['requested_downloads'][0]['filepath']
            video_filename = os.path.basename(downloaded_file)

            deletion_delay = 300  # 5 minutes
            thread = threading.Thread(target=delete_file_after_delay, args=(downloaded_file, deletion_delay))
            thread.start()
            
            print(f"Download successful. Video file: {video_filename}")
            return jsonify({
                'stream_url': f"/stream/{video_filename}",
                'download_url': f"/get_video/{video_filename}"
            })

    except yt_dlp.utils.DownloadError as e:
        error_message = str(e)
        print(f"!!! yt-dlp DownloadError: {error_message}")
        if 'Private video' in error_message:
            error_message = 'This video is private and cannot be downloaded.'
        elif 'HTTP Error 404' in error_message:
            error_message = 'Video not found. Please check the URL.'
        elif 'format' in error_message:
             error_message = 'The requested video quality is not available. Please try another option.'
        else:
            error_message = 'Failed to download video. The link might be invalid or there was a network issue.'
        return jsonify({'error': error_message}), 500
    except Exception as e:
        print(f"!!! An unexpected error occurred: {str(e)}")
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

@tiktok_bp.route('/stream/<path:filename>')
def stream_video(filename):
    """Streams the video for the player."""
    return send_from_directory(VIDEO_DIR, filename)

@tiktok_bp.route('/get_video/<path:filename>')
def get_video(filename):
    """Sends the video for download."""
    video_path = os.path.join(VIDEO_DIR, filename)
    if not os.path.exists(video_path):
        return "File not found. It may have been deleted after the 5-minute window.", 404
    return send_from_directory(VIDEO_DIR, filename, as_attachment=True)
