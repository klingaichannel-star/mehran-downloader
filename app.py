from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route('/')
def home():
    return "Mehran Server is Active!"

@app.route('/download', methods=['GET'])
def download():
    video_url = request.args.get('url')
    if not video_url:
        return jsonify({"status": "error", "message": "No URL provided"}), 400
    
    try:
        # Optimized for free servers
        ydl_opts = {
            'format': 'best',
            'quiet': True,
            'no_warnings': True,
            'noplaylist': True,
            'nocheckcertificate': True,
            'geo_bypass': True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # First try to extract info
            try:
                info = ydl.extract_info(video_url, download=False)
                return jsonify({
                    "status": "success",
                    "title": info.get('title', 'Video Found'),
                    "url": info.get('url'),
                    "thumbnail": info.get('thumbnail', '')
                })
            except Exception as inner_e:
                # Agar ye error 'Forbidden' ya 'Proxy' ka hai
                return jsonify({"status": "error", "message": "Server limit: Free account cannot access this site directly."}), 403
                
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
