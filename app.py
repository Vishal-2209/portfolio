from flask import Flask, render_template, send_from_directory, redirect, Response
from datetime import datetime

app = Flask(__name__)


@app.route('/')
@app.route('/home')
def homepage():
    return render_template('index.html')

@app.route('/socials')
@app.route('/links')
def links():
    return render_template('links.html')

@app.route('/projects')
def projects_index():
    return render_template('projects.html')

@app.route('/projects/lawprix')
def lawprix():
    return render_template('projects/lawprix.html')

@app.route('/projects/nexus')
def nexus():
    return render_template('projects/nexus.html')

@app.route('/projects/stayora')
def stayora():
    return render_template('projects/stayora.html')

@app.route('/projects/pgpulse')
def pgpulse():
    """Legacy URL — PGPulse was rebranded to Stayora."""
    return redirect('/projects/stayora', code=301)


@app.route('/articles')
def articles():
    return render_template('articles.html')

@app.route('/articles/1')
@app.route('/articles/spotify-from-piracy-to-platform')
def article_spotify():
    return render_template('articles/spotify.html')

@app.route('/articles/2')
@app.route('/articles/agentix-in-the-real-world')
def article_agentix():
    return render_template('articles/agentix.html')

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

@app.route('/feed.xml')
def rss_feed():
    xml = render_template('feed.xml', build_date=datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S +0000'))
    return Response(xml, mimetype='application/rss+xml')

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
@app.route('/in')
def redirect_instagram():
    return redirect("https://instagram.com/vishal.aidasani_")

@app.route('/x')
@app.route('/twitter')
def redirect_x():
    return redirect("https://x.com/Vi27888Vishal")

@app.route('/medium')
@app.route('/med')
def redirect_medium():
    return redirect("https://vishalaidasani.medium.com/")

@app.route('/wa')
@app.route('/wh')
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
