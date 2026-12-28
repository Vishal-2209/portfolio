from flask import Flask, render_template, send_from_directory, redirect, Response, abort, url_for
from datetime import datetime

from certifications import BADGES, BADGES_BY_ID, BADGES_BY_SLUG

app = Flask(__name__)


@app.route('/')
@app.route('/home')
def homepage():
    return render_template('index.html', badges=BADGES)


@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/socials')
@app.route('/links')
def links():
    return render_template('links.html')

@app.route('/projects')
def projects_index():
    return render_template('projects.html')

@app.route('/projects/orb')
def orb():
    return render_template('projects/orb.html')

@app.route('/projects/orb-suite')
@app.route('/projects/orbsuite')
@app.route('/projects/mailorb')
def orb_alias():
    """Redirect Orb Suite slug aliases to the canonical /projects/orb URL."""
    return redirect(url_for('orb'), code=301)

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


# Numbered project aliases (canonical URLs are the named routes above).
@app.route('/projects/1')
def project_1():
    return redirect(url_for('lawprix'), code=301)

@app.route('/projects/2')
def project_2():
    return redirect(url_for('stayora'), code=301)

@app.route('/projects/3')
def project_3():
    return redirect(url_for('nexus'), code=301)

@app.route('/projects/4')
def project_4():
    return redirect(url_for('orb'), code=301)


# Certifications / badges
@app.route('/badges')
def badges():
    return render_template('badges.html', badges=BADGES)

@app.route('/badges/<int:badge_id>')
def badge(badge_id):
    badge = BADGES_BY_ID.get(badge_id)
    if not badge:
        abort(404)
    index = BADGES.index(badge)
    prev_badge = BADGES[index - 1]
    next_badge = BADGES[(index + 1) % len(BADGES)]
    return render_template('badge.html', badge=badge, prev_badge=prev_badge, next_badge=next_badge, badges=BADGES)

@app.route('/badges/<slug>')
def badge_slug(slug):
    badge = BADGES_BY_SLUG.get(slug)
    if not badge:
        abort(404)
    return redirect(url_for('badge', badge_id=badge['id']), code=301)

@app.route('/certifications')
@app.route('/certificates')
def badges_alias():
    return redirect(url_for('badges'), code=301)

@app.route('/certificate/<int:badge_id>')
def certificate_alias(badge_id):
    return redirect(url_for('badge', badge_id=badge_id), code=301)


@app.route('/articles')
def articles():
    return render_template('articles.html')

@app.route('/articles/spotify-from-piracy-to-platform')
@app.route('/articles/spotify')
@app.route('/articles/1')
def article_spotify():
    return render_template('articles/spotify.html')

@app.route('/articles/agentix-in-the-real-world')
@app.route('/articles/agentix')
@app.route('/articles/2')
def article_agentix():
    return render_template('articles/agentix.html')

@app.route('/articles/beyond-the-llm')
@app.route('/articles/beyond-the-llm-what-actually-separates-agents-harnesses-and-bots')
@app.route('/articles/3')
def article_beyond_llm():
    return render_template('articles/beyond-llm.html')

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
    return redirect("https://x.com/vishal_va7")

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
    return render_template('404.html'), 404


if __name__ == "__main__":
    app.run(debug=True)
