html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Vishal Aidasani — Python Developer</title>
<meta name="description" content="Python Developer based in Ahmedabad, building clean production-ready web apps."/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=Epilogue:wght@300;400;500&display=swap" rel="stylesheet"/>
<link rel="stylesheet" type='text/css' href="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/devicon.min.css" />
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

<style>
  :root {
    --bg: #060606;
    --surface: #0e0e0e;
    --border: rgba(255,255,255,0.07);
    --accent: #e87040;
    --accent-dim: rgba(232,112,64,0.12);
    --text: #a0a0a0;
    --text-bright: #f0f0f0;
    --text-muted: #484848;
  }

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  html { font-size: 16px; scroll-behavior: smooth; }

  body {
    background: var(--bg);
    color: var(--text);
    font-family: 'Epilogue', sans-serif;
    font-weight: 400;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
    cursor: none;
  }

  /* ── NOISE OVERLAY ── */
  body::before {
    content: '';
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 9999;
    opacity: 0.03;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)'/%3E%3C/svg%3E");
    background-size: 200px 200px;
  }

  /* ── CUSTOM CURSOR ── */
  #cursor-dot {
    position: fixed;
    width: 8px; height: 8px;
    background: var(--accent);
    border-radius: 50%;
    pointer-events: none;
    z-index: 10000;
    transform: translate(-50%, -50%);
    transition: transform 0.1s ease, width 0.2s ease, height 0.2s ease;
  }
  #cursor-ring {
    position: fixed;
    width: 36px; height: 36px;
    border: 1.5px solid rgba(232,112,64,0.5);
    border-radius: 50%;
    pointer-events: none;
    z-index: 9998;
    transform: translate(-50%, -50%);
    transition: transform 0.15s ease, width 0.25s ease, height 0.25s ease, opacity 0.25s ease;
    mix-blend-mode: difference;
  }

  @media (pointer: coarse) {
    body { cursor: auto; }
    #cursor-dot, #cursor-ring { display: none !important; }
  }

  /* ── SCROLLBAR ── */
  ::-webkit-scrollbar { width: 5px; }
  ::-webkit-scrollbar-track { background: var(--bg); }
  ::-webkit-scrollbar-thumb { background: #1e1e1e; border-radius: 4px; }

  /* ── NAV ── */
  nav {
    position: fixed; top: 0; left: 0; right: 0; z-index: 100;
    padding: 0 clamp(1.5rem, 5vw, 4rem);
    height: 64px;
    display: flex; align-items: center; justify-content: space-between;
    background: rgba(6,6,6,0.8);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
  }
  .nav-logo {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1rem;
    color: var(--text-bright);
    text-decoration: none;
    letter-spacing: -0.02em;
    z-index: 1001;
  }
  .nav-links { display: flex; gap: 2rem; list-style: none; }
  .nav-links a {
    font-size: 0.8rem;
    font-family: 'Syne', sans-serif;
    font-weight: 500;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--text-muted);
    text-decoration: none;
    transition: color 0.2s;
  }
  .nav-links a:hover { color: var(--text-bright); }
  .nav-right { display: flex; align-items: center; gap: 1rem; }
  .nav-badge {
    display: flex; align-items: center; gap: 6px;
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    font-weight: 500;
    color: var(--text-muted);
    background: var(--surface);
    border: 1px solid var(--border);
    padding: 5px 10px;
    border-radius: 100px;
    letter-spacing: 0.04em;
  }
  .nav-badge .dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #4ade80;
    animation: pulse 2s infinite;
  }

  .mobile-menu-btn {
    display: none;
    flex-direction: column;
    gap: 5px;
    cursor: pointer;
    z-index: 1001;
    padding: 10px;
  }
  .mobile-menu-btn span {
    width: 24px; height: 2px;
    background: var(--text-bright);
    transition: 0.3s;
  }
  .mobile-menu-btn.open span:nth-child(1) { transform: translateY(7px) rotate(45deg); }
  .mobile-menu-btn.open span:nth-child(2) { opacity: 0; }
  .mobile-menu-btn.open span:nth-child(3) { transform: translateY(-7px) rotate(-45deg); }

  .mobile-nav {
    position: fixed; inset: 0;
    background: rgba(6,6,6,0.98);
    backdrop-filter: blur(15px);
    z-index: 1000;
    display: flex; align-items: center; justify-content: center;
    opacity: 0; pointer-events: none;
    transition: opacity 0.3s ease;
  }
  .mobile-nav.open { opacity: 1; pointer-events: all; }
  .mobile-nav-links {
    list-style: none; display: flex; flex-direction: column; gap: 2.5rem;
    text-align: center;
  }
  .mobile-nav-links a {
    font-family: 'Syne', sans-serif;
    font-size: 1.8rem; font-weight: 700; color: var(--text-bright);
    text-decoration: none; letter-spacing: 0.05em; text-transform: uppercase;
    transition: color 0.2s;
  }
  .mobile-nav-links a:hover { color: var(--accent); }

  /* ── AMBIENT GLOW ── */
  .ambient {
    position: absolute;
    border-radius: 50%;
    filter: blur(120px);
    pointer-events: none;
    z-index: 0;
  }

  /* ── SECTION LAYOUT ── */
  .container {
    max-width: 1100px;
    margin: 0 auto;
    padding: 0 clamp(1.5rem, 5vw, 4rem);
  }

  section { position: relative; }

  /* ── SECTION HEADER ── */
  .section-header {
    display: flex; align-items: center; gap: 1.5rem;
    margin-bottom: 4rem;
  }
  .section-num {
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    font-weight: 700;
    color: var(--accent);
    letter-spacing: 0.1em;
    text-transform: uppercase;
    white-space: nowrap;
  }
  .section-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(1.1rem, 2vw, 1.3rem);
    font-weight: 700;
    color: var(--text-bright);
    letter-spacing: -0.02em;
  }
  .section-line {
    flex: 1;
    height: 1px;
    background: var(--border);
  }

  /* ── HERO ── */
  #hero {
    min-height: 100vh;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0;
    overflow: hidden;
  }

  .hero-left {
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: clamp(1.5rem, 5vw, 4rem);
    padding-top: 100px;
    position: relative;
    z-index: 2;
  }

  .hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-family: 'Syne', sans-serif;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 2rem;
    opacity: 0;
    animation: fadeUp 0.8s 0.2s forwards;
  }

  .hero-name {
    font-family: 'Syne', sans-serif;
    font-size: clamp(3.5rem, 7vw, 5.5rem);
    font-weight: 800;
    color: var(--text-bright);
    line-height: 1.0;
    letter-spacing: -0.04em;
    margin-bottom: 1.5rem;
    opacity: 0;
    animation: fadeUp 0.8s 0.35s forwards;
  }
  .hero-name .accent { color: var(--accent); }

  .hero-desc {
    font-size: clamp(0.95rem, 1.5vw, 1.05rem);
    font-weight: 300;
    line-height: 1.8;
    color: var(--text);
    max-width: 420px;
    margin-bottom: 3rem;
    opacity: 0;
    animation: fadeUp 0.8s 0.5s forwards;
  }

  .hero-photo {
    display: flex;
    align-items: center;
    gap: 1.2rem;
    margin-bottom: 2.5rem;
    opacity: 0;
    animation: fadeUp 0.8s 0.45s forwards;
  }
  .hero-photo img {
    width: 60px; height: 80px;
    object-fit: cover;
    border-radius: 12px;
    border: 1px solid var(--border);
    filter: grayscale(20%);
  }
  .hero-photo-meta { display: flex; flex-direction: column; gap: 3px; }
  .hero-photo-name {
    font-family: 'Syne', sans-serif;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--text-bright);
  }
  .hero-photo-loc {
    font-size: 0.78rem;
    color: var(--text-muted);
  }

  .hero-ctas {
    display: flex;
    gap: 1rem;
    flex-wrap: wrap;
    opacity: 0;
    animation: fadeUp 0.8s 0.65s forwards;
  }
  .btn-primary {
    font-family: 'Syne', sans-serif;
    font-size: 0.82rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    background: var(--accent);
    color: #fff;
    border: none;
    padding: 12px 28px;
    border-radius: 8px;
    text-decoration: none;
    transition: background 0.2s, transform 0.2s, box-shadow 0.2s;
    box-shadow: 0 4px 24px rgba(232,112,64,0.3);
  }
  .btn-primary:hover {
    background: #d4603a;
    transform: translateY(-2px);
    box-shadow: 0 8px 32px rgba(232,112,64,0.4);
  }
  .btn-ghost {
    font-family: 'Syne', sans-serif;
    font-size: 0.82rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    background: transparent;
    color: var(--text-bright);
    border: 1px solid var(--border);
    padding: 12px 28px;
    border-radius: 8px;
    text-decoration: none;
    transition: border-color 0.2s, background 0.2s, transform 0.2s;
  }
  .btn-ghost:hover {
    border-color: rgba(255,255,255,0.25);
    background: rgba(255,255,255,0.04);
    transform: translateY(-2px);
  }

  .hero-right {
    position: relative;
    overflow: hidden;
  }
  .hero-right canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
  }
  .hero-right::after {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(to right, var(--bg) 0%, transparent 40%);
    pointer-events: none;
    z-index: 1;
  }

  .hero-vertical-text {
    position: absolute;
    left: -2.5rem;
    top: 50%;
    transform: translateY(-50%) rotate(-90deg);
    font-family: 'Syne', sans-serif;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: var(--text-muted);
    white-space: nowrap;
    z-index: 3;
  }

  /* ── STATS BAR ── */
  .stats-bar {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    border: 1px solid var(--border);
    border-radius: 16px;
    overflow: hidden;
    background: var(--surface);
    margin-bottom: 6rem;
    opacity: 0;
    animation: fadeUp 0.8s 0.8s forwards;
  }
  .stat-item {
    padding: 2rem 2rem;
    display: flex;
    flex-direction: column;
    gap: 4px;
    border-right: 1px solid var(--border);
    position: relative;
    overflow: hidden;
    transition: background 0.3s;
  }
  .stat-item:last-child { border-right: none; }
  .stat-item:hover { background: rgba(232,112,64,0.04); }
  .stat-num {
    font-family: 'Syne', sans-serif;
    font-size: clamp(1.8rem, 3vw, 2.4rem);
    font-weight: 800;
    color: var(--text-bright);
    letter-spacing: -0.03em;
    line-height: 1;
  }
  .stat-num span { color: var(--accent); }
  .stat-label {
    font-size: 0.78rem;
    color: var(--text-muted);
    font-weight: 400;
  }

  /* ── ABOUT ── */
  #about { padding: 4rem 0 6rem; }
  .about-headline {
    font-family: 'Syne', sans-serif;
    font-size: clamp(1.8rem, 4vw, 3rem);
    font-weight: 700;
    color: var(--text-bright);
    line-height: 1.25;
    letter-spacing: -0.03em;
    max-width: 720px;
  }
  .about-headline .dim { color: var(--text-muted); }
  .about-headline .hl {
    position: relative;
    display: inline-block;
    color: var(--text-bright);
  }
  .about-headline .hl::after {
    content: '';
    position: absolute;
    bottom: 2px;
    left: 0; right: 0;
    height: 2px;
    background: var(--accent);
    border-radius: 2px;
  }

  /* ── PROJECTS ── */
  #projects { padding: 2rem 0 6rem; }
  .projects-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.5px;
    background: var(--border);
    border: 1px solid var(--border);
    border-radius: 20px;
    overflow: hidden;
  }
  .project-card {
    background: var(--surface);
    display: flex;
    flex-direction: column;
    text-decoration: none;
    overflow: hidden;
    position: relative;
    transition: background 0.3s;
  }
  .project-card:hover { background: #111; }
  .project-img-wrap {
    width: 100%;
    aspect-ratio: 16/9;
    overflow: hidden;
    position: relative;
    background: #111;
  }
  .project-img-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.6s ease, filter 0.4s;
    filter: grayscale(25%) brightness(0.9);
  }
  .project-card:hover .project-img-wrap img {
    transform: scale(1.06);
    filter: grayscale(0%) brightness(1);
  }
  .project-tag {
    position: absolute;
    top: 1rem; left: 1rem;
    background: rgba(6,6,6,0.85);
    border: 1px solid var(--border);
    backdrop-filter: blur(10px);
    font-family: 'Syne', sans-serif;
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--accent);
    padding: 4px 10px;
    border-radius: 100px;
  }
  .project-body {
    padding: 1.75rem 2rem 2rem;
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
  }
  .project-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: var(--text-bright);
    letter-spacing: -0.02em;
  }
  .project-desc {
    font-size: 0.86rem;
    line-height: 1.7;
    color: var(--text);
    flex: 1;
  }
  .project-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-top: 1rem;
    border-top: 1px solid var(--border);
  }
  .project-chips { display: flex; gap: 6px; flex-wrap: wrap; }
  .chip {
    font-family: 'Syne', sans-serif;
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    color: var(--text-muted);
    background: rgba(255,255,255,0.04);
    border: 1px solid var(--border);
    padding: 3px 8px;
    border-radius: 4px;
  }
  .project-link-arrow {
    font-size: 0.8rem;
    color: var(--text-muted);
    transition: color 0.2s, transform 0.2s;
    font-family: 'Syne', sans-serif;
  }
  .project-card:hover .project-link-arrow {
    color: var(--accent);
    transform: translate(3px, -3px);
  }

  /* ── EXPERIENCE ── */
  #experience { padding: 2rem 0 6rem; }
  .exp-list { display: flex; flex-direction: column; }
  .exp-item {
    display: grid;
    grid-template-columns: 180px 1fr;
    gap: 3rem;
    padding: 2.5rem 0;
    border-bottom: 1px solid var(--border);
    position: relative;
    opacity: 0;
    transform: translateY(20px);
    transition: opacity 0.5s, transform 0.5s, background 0.3s;
  }
  .exp-item:hover { background: rgba(255,255,255,0.01); }
  .exp-item.visible { opacity: 1; transform: translateY(0); }
  .exp-item:first-child { border-top: 1px solid var(--border); }
  .exp-item::before {
    content: '';
    position: absolute;
    left: 0; top: 50%;
    width: 0;
    height: 1px;
    background: var(--accent);
    transition: width 0.4s 0.1s;
  }
  .exp-item.visible::before { width: 3rem; }
  .exp-date {
    font-family: 'Syne', sans-serif;
    font-size: 0.75rem;
    font-weight: 500;
    color: var(--text-muted);
    padding-top: 3px;
    line-height: 1.5;
    white-space: nowrap;
  }
  .exp-right { display: flex; flex-direction: column; gap: 0.4rem; }
  .exp-role {
    font-family: 'Syne', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: var(--text-bright);
    letter-spacing: -0.01em;
  }
  .exp-company {
    font-size: 0.82rem;
    color: var(--accent);
    font-weight: 400;
    margin-bottom: 0.6rem;
  }
  .exp-bullets {
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .exp-bullets li {
    font-size: 0.86rem;
    line-height: 1.65;
    color: var(--text);
    padding-left: 1.2rem;
    position: relative;
  }
  .exp-bullets li::before {
    content: '—';
    position: absolute;
    left: 0;
    color: var(--text-muted);
    font-size: 0.75rem;
  }

  /* ── STACK ── */
  #stack { padding: 2rem 0 6rem; }
  .stack-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 3rem;
  }
  .stack-group { display: flex; flex-direction: column; gap: 1rem; }
  .stack-group-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-muted);
    padding-bottom: 0.75rem;
    border-bottom: 1px solid var(--border);
  }
  .stack-tags { display: flex; flex-wrap: wrap; gap: 8px; }
  .stack-tag {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-family: 'Syne', sans-serif;
    font-size: 0.8rem;
    font-weight: 500;
    color: var(--text);
    background: var(--surface);
    border: 1px solid var(--border);
    padding: 7px 13px;
    border-radius: 8px;
    transition: border-color 0.2s, color 0.2s, background 0.2s, transform 0.2s;
  }
  .stack-tag:hover {
    border-color: rgba(232,112,64,0.4);
    color: var(--text-bright);
    background: var(--accent-dim);
    transform: translateY(-2px);
  }
  .stack-tag i { font-size: 1rem; }

  /* ── CONTACT ── */
  #contact { background: var(--surface); border-top: 1px solid var(--border); }
  .contact-inner {
    padding: 6rem 0;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5rem;
    align-items: start;
  }
  .contact-heading {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.5rem, 5vw, 4rem);
    font-weight: 800;
    color: var(--text-bright);
    letter-spacing: -0.04em;
    line-height: 1.0;
    margin-bottom: 1.5rem;
  }
  .contact-heading .accent { color: var(--accent); }
  .contact-sub {
    font-size: 0.9rem;
    line-height: 1.8;
    color: var(--text);
    margin-bottom: 2.5rem;
    max-width: 380px;
  }
  .contact-cards {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1px;
    background: var(--border);
    border: 1px solid var(--border);
    border-radius: 14px;
    overflow: hidden;
  }
  .contact-card {
    background: #0d0d0d;
    padding: 1.4rem 1.5rem;
    display: flex;
    flex-direction: column;
    gap: 4px;
    text-decoration: none;
    transition: background 0.25s;
  }
  .contact-card:hover { background: #111; }
  .contact-card-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--text-muted);
  }
  .contact-card-value {
    font-family: 'Syne', sans-serif;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--text-bright);
    transition: color 0.2s;
    word-break: break-all;
  }
  .contact-card:hover .contact-card-value { color: var(--accent); }

  .contact-canvas-wrap {
    width: 100%;
    aspect-ratio: 1;
    border-radius: 20px;
    overflow: hidden;
    border: 1px solid var(--border);
    background: var(--bg);
    position: relative;
  }
  .contact-canvas-wrap canvas {
    width: 100%; height: 100%;
    display: block;
  }

  /* ── FOOTER ── */
  footer {
    border-top: 1px solid var(--border);
    background: var(--surface);
  }
  .footer-inner {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1.5rem 0;
    font-family: 'Syne', sans-serif;
    font-size: 0.75rem;
    color: var(--text-muted);
    letter-spacing: 0.02em;
  }
  .footer-inner a { color: var(--text-muted); text-decoration: none; transition: color 0.2s; }
  .footer-inner a:hover { color: var(--accent); }

  /* ── ANIMATIONS ── */
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(28px); }
    to { opacity: 1; transform: translateY(0); }
  }
  @keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
  }

  /* ── SCROLL REVEAL ── */
  .reveal {
    opacity: 0;
    transform: translateY(30px);
    transition: opacity 0.6s ease, transform 0.6s ease;
  }
  .reveal.visible {
    opacity: 1;
    transform: translateY(0);
  }
  .reveal-delay-1 { transition-delay: 0.1s; }
  .reveal-delay-2 { transition-delay: 0.2s; }
  .reveal-delay-3 { transition-delay: 0.3s; }

  /* ── RESPONSIVE ── */
  @media (max-width: 860px) {
    #hero { grid-template-columns: 1fr; }
    .hero-right { height: 300px; }
    .hero-right::after { background: linear-gradient(to top, var(--bg) 0%, transparent 60%); }
    .hero-vertical-text { display: none; }
    .projects-grid { grid-template-columns: 1fr; }
    .exp-item { grid-template-columns: 1fr; gap: 0.5rem; }
    .exp-item::before { display: none; }
    .stack-grid { grid-template-columns: 1fr; }
    .contact-inner { grid-template-columns: 1fr; gap: 3rem; }
    .contact-canvas-wrap { display: none; }
    .nav-links { display: none; }
    .stats-bar { grid-template-columns: 1fr; }
    .stat-item { border-right: none; border-bottom: 1px solid var(--border); }
    .stat-item:last-child { border-bottom: none; }
    .mobile-menu-btn { display: flex; }
  }
</style>
</head>
<body>

<!-- Cursor -->
<div id="cursor-dot"></div>
<div id="cursor-ring"></div>

<!-- Mobile Nav Overlay -->
<div class="mobile-nav" id="mobile-nav">
  <ul class="mobile-nav-links">
    <li><a href="#about">About</a></li>
    <li><a href="#projects">Projects</a></li>
    <li><a href="#experience">Experience</a></li>
    <li><a href="#stack">Stack</a></li>
    <li><a href="#contact">Contact</a></li>
  </ul>
</div>

<!-- NAV -->
<nav>
  <a href="#" class="nav-logo">VA.</a>
  <div class="nav-right">
    <ul class="nav-links">
      <li><a href="#about">About</a></li>
      <li><a href="#projects">Projects</a></li>
      <li><a href="#experience">Experience</a></li>
      <li><a href="#stack">Stack</a></li>
      <li><a href="#contact">Contact</a></li>
    </ul>
    <div class="nav-badge"><span class="dot"></span> Open to Roles</div>
    <div class="mobile-menu-btn" id="mobile-btn">
      <span></span><span></span><span></span>
    </div>
  </div>
</nav>

<!-- HERO -->
<section id="hero">
  <div class="hero-left container" style="max-width:none;">
    <span class="hero-eyebrow">Python &amp; Full-Stack Developer</span>
    <div class="hero-photo">
      <img src="./image.png" alt="Vishal Aidasani" onerror="this.style.display='none'"/>
      <div class="hero-photo-meta">
        <span class="hero-photo-name">Vishal Aidasani</span>
        <span class="hero-photo-loc">📍 Ahmedabad, India</span>
      </div>
    </div>
    <h1 class="hero-name">Building<br/>things that<br/><span class="accent">work.</span></h1>
    <p class="hero-desc">I design and build production-ready web applications — from concept to deployment — using Python, Django, and React.</p>
    <div class="hero-ctas">
      <a href="#projects" class="btn-primary">View Work</a>
      <a href="#contact" class="btn-ghost">Get in Touch</a>
    </div>
  </div>

  <div class="hero-right">
    <canvas id="hero-canvas"></canvas>
    <div class="hero-vertical-text">Python · Django · React · Full-Stack</div>
  </div>
</section>

<!-- STATS -->
<div class="container">
  <div class="stats-bar" style="margin-top: 4rem;">
    <div class="stat-item">
      <div class="stat-num">3<span>+</span></div>
      <div class="stat-label">Client products deployed</div>
    </div>
    <div class="stat-item">
      <div class="stat-num">1.2<span>k</span></div>
      <div class="stat-label">Users on Nexus at launch</div>
    </div>
    <div class="stat-item">
      <div class="stat-num">4</div>
      <div class="stat-label">Internships &amp; roles</div>
    </div>
  </div>
</div>

<!-- ABOUT -->
<section id="about">
  <div class="container">
    <div class="section-header reveal">
      <span class="section-num">01 / About</span>
      <div class="section-line"></div>
    </div>
    <h2 class="about-headline reveal">
      Building <span class="hl">robust backend systems</span><br/>
      <span class="dim">and scaling digital platforms</span><br/>
      from concept to launch.
    </h2>
  </div>
</section>

<!-- PROJECTS -->
<section id="projects">
  <div class="container">
    <div class="section-header reveal">
      <span class="section-num">02 / Selected Work</span>
      <div class="section-line"></div>
    </div>

    <div class="projects-grid reveal">

      <a href="projects/law-connect.html" class="project-card">
        <div class="project-img-wrap">
          <img src="./law_connect_mockup.png" alt="Law Connect" loading="lazy"/>
          <span class="project-tag">SaaS Platform</span>
        </div>
        <div class="project-body">
          <h3 class="project-title">Law Connect</h3>
          <p class="project-desc">SaaS platform bridging the gap between clients and verified lawyers using ML for intelligent case routing.</p>
          <div class="project-footer">
            <div class="project-chips">
              <span class="chip">Django</span>
              <span class="chip">React</span>
              <span class="chip">ML</span>
              <span class="chip">PostgreSQL</span>
            </div>
            <span class="project-link-arrow">↗</span>
          </div>
        </div>
      </a>

      <a href="projects/nexus.html" class="project-card">
        <div class="project-img-wrap">
          <img src="./nexus_mockup.png" alt="Nexus" loading="lazy"/>
          <span class="project-tag">Academic Hub</span>
        </div>
        <div class="project-body">
          <h3 class="project-title">Nexus</h3>
          <p class="project-desc">Academic hub that organically grew to 1,200+ active users in its first semester via pure word-of-mouth.</p>
          <div class="project-footer">
            <div class="project-chips">
              <span class="chip">Django</span>
              <span class="chip">React</span>
              <span class="chip">Firebase</span>
            </div>
            <span class="project-link-arrow">↗</span>
          </div>
        </div>
      </a>

    </div>
  </div>
</section>

<!-- EXPERIENCE -->
<section id="experience">
  <div class="container">
    <div class="section-header reveal">
      <span class="section-num">03 / Experience</span>
      <div class="section-line"></div>
    </div>

    <div class="exp-list">
      <div class="exp-item">
        <div class="exp-date">Nov 2025 — Mar 2026</div>
        <div class="exp-right">
          <div class="exp-role">Full Stack Python Developer</div>
          <div class="exp-company">Freelance (Remote)</div>
          <ul class="exp-bullets">
            <li>3+ client products taken from concept to live deployment using Django + React.js — complete with auth, APIs, and hosting.</li>
            <li>Client onboarding time cut down after introducing reusable Django app structures and shared component libraries.</li>
          </ul>
        </div>
      </div>

      <div class="exp-item">
        <div class="exp-date">Jan 2026 — Feb 2026</div>
        <div class="exp-right">
          <div class="exp-role">Data Science Intern</div>
          <div class="exp-company">Sysslan IT Solutions</div>
          <ul class="exp-bullets">
            <li>Built ML pipeline infrastructure — preprocessing, feature engineering, and model evaluation using scikit-learn on real-world datasets.</li>
          </ul>
        </div>
      </div>

      <div class="exp-item">
        <div class="exp-date">May 2023 — Jul 2025</div>
        <div class="exp-right">
          <div class="exp-role">UI/UX Designer &amp; Developer</div>
          <div class="exp-company">Meru Technosoft Pvt Ltd</div>
          <ul class="exp-bullets">
            <li>Reduced UI development time across 2+ products by introducing a shared React.js component library.</li>
            <li>Converted Figma designs into pixel-accurate responsive enterprise dashboards, cutting developer handoff friction significantly.</li>
          </ul>
        </div>
      </div>

      <div class="exp-item">
        <div class="exp-date">Jan 2025 — May 2025</div>
        <div class="exp-right">
          <div class="exp-role">Front-End Developer Intern</div>
          <div class="exp-company">Cargar Pvt Ltd</div>
          <ul class="exp-bullets">
            <li>Shipped production landing pages with improved performance via lazy loading, code splitting, and React.js + Tailwind CSS.</li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- STACK -->
<section id="stack">
  <div class="container">
    <div class="section-header reveal">
      <span class="section-num">04 / Stack &amp; Skills</span>
      <div class="section-line"></div>
    </div>

    <div class="stack-grid">
      <div class="stack-group reveal">
        <div class="stack-group-label">Languages</div>
        <div class="stack-tags">
          <span class="stack-tag"><i class="devicon-python-plain colored"></i> Python</span>
          <span class="stack-tag"><i class="devicon-javascript-plain colored"></i> JavaScript</span>
          <span class="stack-tag"><i class="devicon-azuresqldatabase-plain"></i> SQL</span>
          <span class="stack-tag"><i class="devicon-html5-plain colored"></i> HTML5</span>
          <span class="stack-tag"><i class="devicon-css3-plain colored"></i> CSS3</span>
        </div>
      </div>

      <div class="stack-group reveal reveal-delay-1">
        <div class="stack-group-label">Frameworks &amp; Backend</div>
        <div class="stack-tags">
          <span class="stack-tag"><i class="devicon-django-plain colored"></i> Django</span>
          <span class="stack-tag"><i class="devicon-flask-original"></i> Flask</span>
          <span class="stack-tag"><i class="devicon-react-original colored"></i> React.js</span>
          <span class="stack-tag"><i class="devicon-tailwindcss-original colored"></i> Tailwind</span>
          <span class="stack-tag">REST APIs</span>
        </div>
      </div>

      <div class="stack-group reveal reveal-delay-2">
        <div class="stack-group-label">Databases &amp; Cloud</div>
        <div class="stack-tags">
          <span class="stack-tag"><i class="devicon-postgresql-plain colored"></i> PostgreSQL</span>
          <span class="stack-tag"><i class="devicon-mysql-plain colored"></i> MySQL</span>
          <span class="stack-tag"><i class="devicon-supabase-plain colored"></i> Supabase</span>
          <span class="stack-tag"><i class="devicon-firebase-plain colored"></i> Firebase</span>
          <span class="stack-tag"><i class="devicon-sqlite-plain colored"></i> SQLite</span>
        </div>
      </div>

      <div class="stack-group reveal reveal-delay-3">
        <div class="stack-group-label">Tools &amp; Deployment</div>
        <div class="stack-tags">
          <span class="stack-tag"><i class="devicon-git-plain colored"></i> Git</span>
          <span class="stack-tag"><i class="devicon-github-original"></i> GitHub</span>
          <span class="stack-tag"><i class="devicon-postman-plain colored"></i> Postman</span>
          <span class="stack-tag"><i class="devicon-figma-plain colored"></i> Figma</span>
          <span class="stack-tag"><i class="devicon-vercel-original" style="color:#fff"></i> Vercel</span>
          <span class="stack-tag"><i class="devicon-netlify-plain colored"></i> Netlify</span>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- CONTACT -->
<section id="contact">
  <div class="container">
    <div class="contact-inner">
      <div>
        <div class="section-header reveal" style="margin-bottom:2rem;">
          <span class="section-num">05 / Contact</span>
          <div class="section-line"></div>
        </div>
        <h2 class="contact-heading reveal">Let's<br/>build<br/><span class="accent">together.</span></h2>
        <p class="contact-sub reveal">Open to internships, freelance projects, and full-time engineering roles. Drop me a message.</p>

        <div class="contact-cards reveal">
          <a href="mailto:hello@vishal-aidasani.in" class="contact-card">
            <span class="contact-card-label">Email</span>
            <span class="contact-card-value">hello@vishal-aidasani.in</span>
          </a>
          <div class="contact-card">
            <span class="contact-card-label">Phone</span>
            <span class="contact-card-value">+91 80005 16769</span>
          </div>
          <a href="https://linkedin.com/in/vishal-aidasani" target="_blank" class="contact-card">
            <span class="contact-card-label">LinkedIn</span>
            <span class="contact-card-value">@vishal-aidasani</span>
          </a>
          <a href="https://github.com/vishal-2209" target="_blank" class="contact-card">
            <span class="contact-card-label">GitHub</span>
            <span class="contact-card-value">@vishal-2209</span>
          </a>
        </div>
      </div>

      <div class="contact-canvas-wrap reveal">
        <canvas id="footer-canvas"></canvas>
      </div>
    </div>
  </div>
</section>

<!-- FOOTER -->
<footer>
  <div class="container">
    <div class="footer-inner">
      <span>© 2026 Vishal Aidasani</span>
      <span>Ahmedabad, Gujarat, India</span>
    </div>
  </div>
</footer>

<script>
/* ── MOBILE NAV ── */
const mBtn = document.getElementById('mobile-btn');
const mNav = document.getElementById('mobile-nav');

if(mBtn && mNav) {
  mBtn.addEventListener('click', () => {
    mBtn.classList.toggle('open');
    mNav.classList.toggle('open');
    if(mNav.classList.contains('open')) {
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = 'auto';
    }
  });

  document.querySelectorAll('.mobile-nav-links a').forEach(link => {
    link.addEventListener('click', () => {
      mBtn.classList.remove('open');
      mNav.classList.remove('open');
      document.body.style.overflow = 'auto';
    });
  });
}

/* ── CURSOR ── */
const dot = document.getElementById('cursor-dot');
const ring = document.getElementById('cursor-ring');
let mx = window.innerWidth/2, my = window.innerHeight/2;
let rx = window.innerWidth/2, ry = window.innerHeight/2;

// Check if touch device
const isTouchDevice = () => {
  return (('ontouchstart' in window) ||
     (navigator.maxTouchPoints > 0) ||
     (navigator.msMaxTouchPoints > 0));
}

if (!isTouchDevice()) {
  document.addEventListener('mousemove', e => {
    mx = e.clientX; my = e.clientY;
    dot.style.left = mx + 'px'; dot.style.top = my + 'px';
  });

  function animRing() {
    rx += (mx - rx) * 0.12;
    ry += (my - ry) * 0.12;
    ring.style.left = rx + 'px'; ring.style.top = ry + 'px';
    requestAnimationFrame(animRing);
  }
  animRing();

  document.querySelectorAll('a, button, .stack-tag, .contact-card').forEach(el => {
    el.addEventListener('mouseenter', () => {
      dot.style.width = '14px'; dot.style.height = '14px';
      ring.style.width = '52px'; ring.style.height = '52px';
      ring.style.opacity = '0.6';
    });
    el.addEventListener('mouseleave', () => {
      dot.style.width = '8px'; dot.style.height = '8px';
      ring.style.width = '36px'; ring.style.height = '36px';
      ring.style.opacity = '1';
    });
  });
}

/* ── SCROLL REVEAL ── */
const observer = new IntersectionObserver(entries => {
  entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); });
}, { threshold: 0.12 });

document.querySelectorAll('.reveal, .exp-item').forEach(el => observer.observe(el));

/* ── THREE.JS ── */
function initThree() {
  // HERO
  const hc = document.getElementById('hero-canvas');
  if (hc) {
    const p = hc.parentElement;
    const s = new THREE.Scene();
    const cam = new THREE.PerspectiveCamera(70, p.clientWidth / p.clientHeight, 0.1, 1000);
    const r = new THREE.WebGLRenderer({ canvas: hc, alpha: true, antialias: true });
    r.setSize(p.clientWidth, p.clientHeight);
    r.setPixelRatio(Math.min(window.devicePixelRatio, 2));

    // Improved Materials & Lights
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.4);
    s.add(ambientLight);

    const pointLight = new THREE.PointLight(0xe87040, 5, 100);
    pointLight.position.set(0, 0, 15);
    s.add(pointLight);

    const geo = new THREE.TorusKnotGeometry(12, 3.5, 140, 18);
    const mat = new THREE.MeshStandardMaterial({ 
      color: 0x333333, 
      roughness: 0.2,
      metalness: 0.8,
      wireframe: true, 
      transparent: true, 
      opacity: 0.5 
    });
    const mesh = new THREE.Mesh(geo, mat);
    s.add(mesh);

    // accent ring
    const rGeo = new THREE.TorusGeometry(18, 0.1, 8, 80);
    const rMat = new THREE.MeshStandardMaterial({ 
      color: 0xe87040, 
      roughness: 0.1,
      metalness: 0.9,
      transparent: true, 
      opacity: 0.4 
    });
    const ring2 = new THREE.Mesh(rGeo, rMat);
    ring2.rotation.x = Math.PI / 2;
    s.add(ring2);

    cam.position.z = 38;

    let tx = 0, ty = 0;
    document.addEventListener('mousemove', e => {
      tx = (e.clientX / window.innerWidth - 0.5) * 1.5;
      ty = (e.clientY / window.innerHeight - 0.5) * 1.5;
      
      // Move light with mouse
      pointLight.position.x = tx * 40;
      pointLight.position.y = -ty * 40;
    });

    (function loop() {
      requestAnimationFrame(loop);
      mesh.rotation.x += 0.004;
      mesh.rotation.y += 0.006;
      mesh.rotation.x += (ty - mesh.rotation.x) * 0.03;
      mesh.rotation.y += (tx - mesh.rotation.y) * 0.03;
      ring2.rotation.z += 0.003;
      r.render(s, cam);
    })();

    window.addEventListener('resize', () => {
      cam.aspect = p.clientWidth / p.clientHeight;
      cam.updateProjectionMatrix();
      r.setSize(p.clientWidth, p.clientHeight);
    });
  }

  // FOOTER
  const fc = document.getElementById('footer-canvas');
  if (fc) {
    const p2 = fc.parentElement;
    const s2 = new THREE.Scene();
    const cam2 = new THREE.PerspectiveCamera(70, p2.clientWidth / p2.clientHeight, 0.1, 1000);
    const r2 = new THREE.WebGLRenderer({ canvas: fc, alpha: true, antialias: true });
    r2.setSize(p2.clientWidth, p2.clientHeight);
    r2.setPixelRatio(Math.min(window.devicePixelRatio, 2));

    const geo2 = new THREE.IcosahedronGeometry(12, 2);
    const mat2 = new THREE.MeshBasicMaterial({ color: 0x2a2a2a, wireframe: true, transparent: true, opacity: 0.7 });
    const ico = new THREE.Mesh(geo2, mat2);
    s2.add(ico);

    // inner icosahedron
    const geo3 = new THREE.IcosahedronGeometry(7, 1);
    const mat3 = new THREE.MeshBasicMaterial({ color: 0xe87040, wireframe: true, transparent: true, opacity: 0.2 });
    const ico2 = new THREE.Mesh(geo3, mat3);
    s2.add(ico2);

    cam2.position.z = 28;

    (function loop2() {
      requestAnimationFrame(loop2);
      ico.rotation.x += 0.003;
      ico.rotation.y -= 0.002;
      ico2.rotation.x -= 0.004;
      ico2.rotation.z += 0.003;
      r2.render(s2, cam2);
    })();

    window.addEventListener('resize', () => {
      cam2.aspect = p2.clientWidth / p2.clientHeight;
      cam2.updateProjectionMatrix();
      r2.setSize(p2.clientWidth, p2.clientHeight);
    });
  }
}

document.addEventListener('DOMContentLoaded', initThree);
</script>
</body>
</html>
"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("UI improvements executed successfully")
