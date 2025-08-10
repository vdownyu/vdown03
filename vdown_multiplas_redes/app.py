from flask import Flask, request, jsonify, render_template
import yt_dlp
import os, uuid

app = Flask(__name__)

DOWNLOAD_DIR = os.path.join(app.static_folder, "downloads")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/download', methods=['POST'])
def download_video():
    data = request.get_json()
    url = data.get("url")
    if not url:
        return jsonify({"error": "URL não fornecida"}), 400

    video_id = str(uuid.uuid4())
    output_path = os.path.join(DOWNLOAD_DIR, f"{video_id}.%(ext)s")

    ydl_opts = {
        'outtmpl': output_path,
        'format': 'best[ext=mp4]/best',
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            result = ydl.extract_info(url, download=True)
            ext = result.get('ext', 'mp4')
            filename = f"{video_id}.{ext}"
            return jsonify({"download_url": f"/static/downloads/{filename}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # porta 10000 por padrão (compatível com seu exemplo)
    app.run(host='0.0.0.0', port=10000, debug=True)
