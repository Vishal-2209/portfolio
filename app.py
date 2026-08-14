import os
import time
import requests
from flask import Flask, render_template, send_from_directory, redirect, jsonify, request

app = Flask(__name__)

# --- Google Drive API Config ---
DRIVE_API_KEY = os.environ.get("GOOGLE_DRIVE_API_KEY", "")
DRIVE_FOLDER_ID = os.environ.get("NEXUS_DRIVE_FOLDER_ID", "")
DRIVE_API_URL = "https://www.googleapis.com/drive/v3/files"

# --- Cache ---
_cache = {"data": None, "timestamp": 0}
CACHE_TTL = 300  # 5 minutes


def fetch_drive_files(folder_id, api_key):
    """Fetch file metadata from a public Google Drive folder."""
    params = {
        "q": f"'{folder_id}' in parents and trashed = false",
        "key": api_key,
        "fields": "files(id, name, mimeType, size, thumbnailLink, webContentLink, modifiedTime, iconLink)",
        "orderBy": "name",
        "pageSize": "1000",
    }
    resp = requests.get(DRIVE_API_URL, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json().get("files", [])


def get_cached_files():
    """Return cached Drive files, refreshing if stale."""
    now = time.time()
    if _cache["data"] is not None and (now - _cache["timestamp"]) < CACHE_TTL:
        return _cache["data"]

    if not DRIVE_API_KEY or not DRIVE_FOLDER_ID:
        return []

    try:
        files = fetch_drive_files(DRIVE_FOLDER_ID, DRIVE_API_KEY)
        _cache["data"] = files
        _cache["timestamp"] = now
        return files
    except Exception:
        # Serve stale cache on failure
        if _cache["data"] is not None:
            return _cache["data"]
        return []

@app.route('/')
@app.route('/home')
def homepage():
    return render_template('index.html')

@app.route('/socials')
@app.route('/links')
def links():
    return render_template('links.html')

@app.route('/projects/lawprix')
def lawprix():
    return render_template('projects/lawprix.html')

@app.route('/projects/nexus')
def nexus():
    return render_template('projects/nexus.html')


@app.route('/api/nexus/files')
def nexus_files():
    search = request.args.get("q", "").lower()
    files = get_cached_files()
    if search:
        files = [f for f in files if search in f.get("name", "").lower()]
    return jsonify({"files": files, "cached": (time.time() - _cache["timestamp"]) < CACHE_TTL})

@app.route('/projects/pgpulse')
def pgpulse():
    return render_template('projects/pgpulse.html')

@app.route('/articles')
def articles():
    return render_template('articles.html')

@app.route('/articles/1')
@app.route('/articles/spotify-from-piracy-to-platform')
def article_spotify():
    return render_template('articles/spotify.html')

@app.route('/manifest.json')
def manifest():
    return send_from_directory('static', 'manifest.json')

@app.route('/sw.js')
def sw():
    return send_from_directory('static', 'sw.js')

@app.route('/robots.txt')
def robots():
    return send_from_directory('static', 'robots.txt')

@app.route('/sitemap.xml')
def sitemap():
    return send_from_directory('static', 'sitemap.xml')

# Social redirects
@app.route('/ln')
@app.route('/linkedin')
def redirect_linkedin():
    return redirect("https://linkedin.com/in/vishal-aidasani")

@app.route('/gh')
@app.route('/github')
def redirect_github():
    return redirect("https://github.com/vishal-2209")

@app.route('/lc')
@app.route('/leetcode')
def redirect_leetcode():
    return redirect("https://leetcode.com/u/vishal_aidasani/")

@app.route('/insta')
@app.route('/ig')
def redirect_instagram():
    return redirect("https://instagram.com/vishal.aidasani_")

@app.route('/x')
@app.route('/twitter')
def redirect_x():
    return redirect("https://x.com/Vi27888Vishal")

@app.route('/medium')
def redirect_medium():
    return redirect("https://vishalaidasani.medium.com/")

@app.route('/wa')
@app.route('/whatsapp')
def redirect_whatsapp():
    return redirect("https://wa.me/918000516769")

@app.route('/cv')
@app.route('/resume')
def redirect_resume():
    return redirect("/static/Vishal_Aidasani_Resume.pdf")

@app.route('/success')
def success():
    return render_template('success.html')

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html')


if __name__ == "__main__":
    app.run(debug=True)
