html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Vishal Aidasani — Software Developer</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet"/>
<link rel="stylesheet" type='text/css' href="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/devicon.min.css" />
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

<style>
  :root {
    --bg: #0a0a0a;
    --surface: #121212;
    --surface-hover: #1a1a1a;
    --border: #262626;
    --accent: #f97316;
    --text-primary: #f5f5f5;
    --text-secondary: #a3a3a3;
  }

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  html { font-size: 16px; scroll-behavior: smooth; }

  body {
    background: var(--bg);
    color: var(--text-secondary);
    font-family: 'Inter', sans-serif;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
  }

  /* ── NAV ── */
  nav {
    position: fixed; top: 0; left: 0; right: 0; z-index: 100;
    padding: 0 clamp(1.5rem, 5vw, 4rem);
    height: 72px;
    display: flex; align-items: center; justify-content: space-between;
    background: rgba(10,10,10,0.8);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border);
  }
  .nav-logo {
    font-weight: 600;
    font-size: 1.1rem;
    color: var(--text-primary);
    text-decoration: none;
    letter-spacing: -0.02em;
  }
  .nav-links { display: flex; gap: 2rem; list-style: none; }
  .nav-links a {
    font-size: 0.85rem;
    font-weight: 500;
    color: var(--text-secondary);
    text-decoration: none;
    transition: color 0.2s;
  }
  .nav-links a:hover { color: var(--text-primary); }
  .nav-right { display: flex; align-items: center; gap: 1.5rem; }
  
  /* Mobile Nav */
  .mobile-menu-btn {
    display: none; flex-direction: column; gap: 5px; cursor: pointer; z-index: 1001;
  }
  .mobile-menu-btn span {
    width: 24px; height: 2px; background: var(--text-primary); transition: 0.3s;
  }
  .mobile-nav {
    position: fixed; inset: 0; background: var(--bg); z-index: 1000;
    display: flex; align-items: center; justify-content: center;
    opacity: 0; pointer-events: none; transition: opacity 0.3s ease;
  }
  .mobile-nav.open { opacity: 1; pointer-events: all; }
  .mobile-nav-links { list-style: none; display: flex; flex-direction: column; gap: 2rem; text-align: center; }
  .mobile-nav-links a { font-size: 1.5rem; font-weight: 600; color: var(--text-primary); text-decoration: none; }

  @media (max-width: 768px) {
    .nav-links { display: none; }
    .mobile-menu-btn { display: flex; }
  }

  /* ── LAYOUT ── */
  .container { max-width: 1100px; margin: 0 auto; padding: 0 clamp(1.5rem, 5vw, 4rem); }
  section { padding: 6rem 0; }

  /* ── SECTION HEADER ── */
  .section-header { margin-bottom: 3rem; }
  .section-title {
    font-size: 1.5rem; font-weight: 600; color: var(--text-primary); letter-spacing: -0.02em;
  }

  /* ── HERO ── */
  #hero {
    min-height: 100vh;
    display: grid;
    grid-template-columns: 1fr 1fr;
    align-items: center;
    padding-top: 72px;
    gap: 4rem;
  }
  @media (max-width: 900px) {
    #hero { grid-template-columns: 1fr; gap: 2rem; padding-top: 100px; }
    .hero-right { height: 300px; order: -1; }
  }

  .hero-left { display: flex; flex-direction: column; gap: 1.5rem; }
  
  .hero-profile { display: flex; align-items: center; gap: 1.25rem; }
  .hero-profile img {
    width: 80px; height: 80px; object-fit: cover; border-radius: 16px;
    border: 1px solid var(--border);
  }
  .hero-profile-info h1 {
    font-size: 1.5rem; font-weight: 600; color: var(--text-primary); letter-spacing: -0.02em; line-height: 1.2;
  }
  .hero-profile-info p {
    font-size: 0.95rem; color: var(--accent); font-weight: 500; margin-top: 2px;
  }

  .hero-tagline {
    font-size: clamp(2.5rem, 4.5vw, 4rem); font-weight: 700; color: var(--text-primary);
    line-height: 1.1; letter-spacing: -0.03em; margin-top: 0.5rem;
  }
  .hero-desc {
    font-size: 1.05rem; line-height: 1.6; max-width: 480px;
  }

  .hero-actions { display: flex; gap: 1rem; margin-top: 1rem; flex-wrap: wrap; }
  .btn {
    padding: 0.75rem 1.5rem; border-radius: 8px; font-weight: 500; font-size: 0.9rem;
    text-decoration: none; transition: all 0.2s;
  }
  .btn-primary {
    background: var(--text-primary); color: var(--bg);
  }
  .btn-primary:hover { background: #e5e5e5; }
  .btn-secondary {
    background: transparent; color: var(--text-primary); border: 1px solid var(--border);
  }
  .btn-secondary:hover { background: var(--surface); border-color: #404040; }

  .hero-right { position: relative; width: 100%; height: 100%; min-height: 400px; }
  .hero-right canvas { position: absolute; inset: 0; width: 100%; height: 100%; outline: none; }

  /* ── PROJECTS ── */
  .projects-grid { display: flex; flex-direction: column; gap: 2rem; }
  .project-card {
    display: grid; grid-template-columns: 1.2fr 1fr; gap: 3rem; align-items: center;
    background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
    padding: 2rem; transition: border-color 0.2s; text-decoration: none;
  }
  .project-card:hover { border-color: #404040; }
  @media (max-width: 768px) {
    .project-card { grid-template-columns: 1fr; gap: 1.5rem; padding: 1.5rem; }
  }
  .project-img { width: 100%; aspect-ratio: 16/9; border-radius: 8px; overflow: hidden; background: #000; border: 1px solid var(--border); }
  .project-img img { width: 100%; height: 100%; object-fit: cover; opacity: 0.9; transition: opacity 0.3s, transform 0.5s; }
  .project-card:hover .project-img img { opacity: 1; transform: scale(1.03); }
  
  .project-info { display: flex; flex-direction: column; gap: 1rem; }
  .project-title { font-size: 1.25rem; font-weight: 600; color: var(--text-primary); }
  .project-desc { font-size: 0.9rem; line-height: 1.6; color: var(--text-secondary); }
  .project-tech { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-top: 0.5rem; }
  .tech-pill {
    font-size: 0.75rem; font-weight: 500; color: var(--text-primary);
    background: var(--bg); border: 1px solid var(--border); padding: 0.25rem 0.75rem; border-radius: 100px;
  }

  /* ── EXPERIENCE ── */
  .exp-list { display: flex; flex-direction: column; gap: 1rem; }
  .exp-item {
    display: grid; grid-template-columns: 200px 1fr; gap: 2rem;
    padding: 2rem; background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
  }
  @media (max-width: 768px) {
    .exp-item { grid-template-columns: 1fr; gap: 0.5rem; padding: 1.5rem; }
  }
  .exp-date { font-size: 0.85rem; color: var(--text-secondary); font-weight: 500; }
  .exp-details h3 { font-size: 1.1rem; font-weight: 600; color: var(--text-primary); margin-bottom: 0.25rem; }
  .exp-details h4 { font-size: 0.9rem; font-weight: 500; color: var(--accent); margin-bottom: 1rem; }
  .exp-details ul { list-style: none; display: flex; flex-direction: column; gap: 0.5rem; }
  .exp-details li { font-size: 0.9rem; line-height: 1.5; padding-left: 1.25rem; position: relative; color: var(--text-secondary); }
  .exp-details li::before { content: '→'; position: absolute; left: 0; color: #555; }

  /* ── STACK ── */
  .stack-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 2rem; }
  .stack-group { background: var(--surface); border: 1px solid var(--border); padding: 2rem; border-radius: 16px; }
  .stack-group h3 { font-size: 0.85rem; font-weight: 600; color: var(--text-primary); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 1.5rem; }
  .stack-items { display: flex; flex-wrap: wrap; gap: 0.75rem; }
  .stack-item {
    display: flex; align-items: center; gap: 0.5rem; font-size: 0.85rem; font-weight: 500; color: var(--text-secondary);
    background: var(--bg); border: 1px solid var(--border); padding: 0.4rem 0.8rem; border-radius: 8px;
  }
  .stack-item i { font-size: 1.1rem; }
  
  /* ── FOOTER / CONTACT ── */
  footer { padding: 4rem 0; border-top: 1px solid var(--border); margin-top: 4rem; }
  .footer-content { display: flex; justify-content: space-between; align-items: flex-end; flex-wrap: wrap; gap: 2rem; }
  .contact-info h2 { font-size: 2rem; font-weight: 600; color: var(--text-primary); margin-bottom: 1.5rem; }
  .contact-links { display: flex; gap: 1.5rem; margin-top: 2rem; }
  .contact-links a { color: var(--text-secondary); text-decoration: none; font-weight: 500; transition: color 0.2s; }
  .contact-links a:hover { color: var(--text-primary); }
  .footer-bottom { margin-top: 4rem; font-size: 0.85rem; color: #555; display: flex; justify-content: space-between; }

</style>
</head>
<body>

<!-- Mobile Nav -->
<div class="mobile-nav" id="mobile-nav">
  <ul class="mobile-nav-links">
    <li><a href="#projects">Work</a></li>
    <li><a href="#experience">Experience</a></li>
    <li><a href="#stack">Stack</a></li>
  </ul>
</div>

<nav>
  <a href="#" class="nav-logo">Vishal Aidasani</a>
  <div class="nav-right">
    <ul class="nav-links">
      <li><a href="#projects">Work</a></li>
      <li><a href="#experience">Experience</a></li>
      <li><a href="#stack">Stack</a></li>
    </ul>
    <div class="mobile-menu-btn" id="mobile-btn">
      <span></span><span></span><span></span>
    </div>
  </div>
</nav>

<section id="hero" class="container">
  <div class="hero-left">
    <div class="hero-profile">
      <img src="./image.png" alt="Vishal Aidasani" class="profile-img" onerror="this.style.display='none'" />
      <div class="hero-profile-info">
        <h1>Vishal Aidasani</h1>
        <p>Python & Full-Stack Developer</p>
      </div>
    </div>
    <h2 class="hero-tagline">Building robust backend systems and scaling digital platforms.</h2>
    <p class="hero-desc">I design and build production-ready web applications — from concept to deployment — using Python, Django, and React. Based in Ahmedabad.</p>
    <div class="hero-actions">
      <a href="#projects" class="btn btn-primary">View Work</a>
      <a href="mailto:hello@vishal-aidasani.in" class="btn btn-secondary">Get in touch</a>
    </div>
  </div>
  <div class="hero-right">
    <canvas id="hero-canvas"></canvas>
  </div>
</section>

<section id="projects" class="container">
  <div class="section-header">
    <h2 class="section-title">Selected Work</h2>
  </div>
  <div class="projects-grid">
    <a href="projects/law-connect.html" class="project-card">
      <div class="project-info">
        <h3 class="project-title">Law Connect</h3>
        <p class="project-desc">SaaS platform bridging the gap between clients and verified lawyers using ML for intelligent case routing.</p>
        <div class="project-tech">
          <span class="tech-pill">Django</span>
          <span class="tech-pill">React</span>
          <span class="tech-pill">PostgreSQL</span>
          <span class="tech-pill">ML</span>
        </div>
      </div>
      <div class="project-img">
        <img src="./law_connect_mockup.png" alt="Law Connect" loading="lazy" onerror="this.style.display='none'" />
      </div>
    </a>

    <a href="projects/nexus.html" class="project-card">
      <div class="project-info">
        <h3 class="project-title">Nexus</h3>
        <p class="project-desc">Academic hub that organically grew to 1,200+ active users in its first semester via pure word-of-mouth.</p>
        <div class="project-tech">
          <span class="tech-pill">Django</span>
          <span class="tech-pill">React</span>
          <span class="tech-pill">Firebase</span>
        </div>
      </div>
      <div class="project-img">
        <img src="./nexus_mockup.png" alt="Nexus" loading="lazy" onerror="this.style.display='none'" />
      </div>
    </a>
  </div>
</section>

<section id="experience" class="container">
  <div class="section-header">
    <h2 class="section-title">Experience</h2>
  </div>
  <div class="exp-list">
    <div class="exp-item">
      <div class="exp-date">Nov 2025 — Mar 2026</div>
      <div class="exp-details">
        <h3>Full Stack Python Developer</h3>
        <h4>Freelance (Remote)</h4>
        <ul>
          <li>3+ client products taken from concept to live deployment using Django + React.js — complete with auth, APIs, and hosting.</li>
          <li>Client onboarding time cut down after introducing reusable Django app structures and shared component libraries.</li>
        </ul>
      </div>
    </div>
    <div class="exp-item">
      <div class="exp-date">Jan 2026 — Feb 2026</div>
      <div class="exp-details">
        <h3>Data Science Intern</h3>
        <h4>Sysslan IT Solutions</h4>
        <ul>
          <li>Built ML pipeline infrastructure — preprocessing, feature engineering, and model evaluation using scikit-learn on real-world datasets.</li>
        </ul>
      </div>
    </div>
    <div class="exp-item">
      <div class="exp-date">May 2023 — Jul 2025</div>
      <div class="exp-details">
        <h3>UI/UX Designer & Developer</h3>
        <h4>Meru Technosoft Pvt Ltd</h4>
        <ul>
          <li>Reduced UI development time across 2+ products by introducing a shared React.js component library.</li>
          <li>Converted Figma designs into pixel-accurate responsive enterprise dashboards, cutting developer handoff friction significantly.</li>
        </ul>
      </div>
    </div>
    <div class="exp-item">
      <div class="exp-date">Jan 2025 — May 2025</div>
      <div class="exp-details">
        <h3>Front-End Developer Intern</h3>
        <h4>Cargar Pvt Ltd</h4>
        <ul>
          <li>Shipped production landing pages with improved performance via lazy loading, code splitting, and React.js + Tailwind CSS.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section id="stack" class="container">
  <div class="section-header">
    <h2 class="section-title">Stack & Skills</h2>
  </div>
  <div class="stack-grid">
    <div class="stack-group">
      <h3>Languages</h3>
      <div class="stack-items">
        <span class="stack-item"><i class="devicon-python-plain colored"></i> Python</span>
        <span class="stack-item"><i class="devicon-javascript-plain colored"></i> JavaScript</span>
        <span class="stack-item"><i class="devicon-azuresqldatabase-plain"></i> SQL</span>
        <span class="stack-item"><i class="devicon-html5-plain colored"></i> HTML5</span>
        <span class="stack-item"><i class="devicon-css3-plain colored"></i> CSS3</span>
      </div>
    </div>
    <div class="stack-group">
      <h3>Frameworks & Backend</h3>
      <div class="stack-items">
        <span class="stack-item"><i class="devicon-django-plain colored"></i> Django</span>
        <span class="stack-item"><i class="devicon-flask-original"></i> Flask</span>
        <span class="stack-item"><i class="devicon-react-original colored"></i> React.js</span>
        <span class="stack-item"><i class="devicon-tailwindcss-original colored"></i> Tailwind</span>
        <span class="stack-item">REST APIs</span>
      </div>
    </div>
    <div class="stack-group">
      <h3>Databases & Cloud</h3>
      <div class="stack-items">
        <span class="stack-item"><i class="devicon-postgresql-plain colored"></i> PostgreSQL</span>
        <span class="stack-item"><i class="devicon-mysql-plain colored"></i> MySQL</span>
        <span class="stack-item"><i class="devicon-supabase-plain colored"></i> Supabase</span>
        <span class="stack-item"><i class="devicon-firebase-plain colored"></i> Firebase</span>
      </div>
    </div>
    <div class="stack-group">
      <h3>Tools</h3>
      <div class="stack-items">
        <span class="stack-item"><i class="devicon-git-plain colored"></i> Git</span>
        <span class="stack-item"><i class="devicon-github-original"></i> GitHub</span>
        <span class="stack-item"><i class="devicon-postman-plain colored"></i> Postman</span>
        <span class="stack-item"><i class="devicon-figma-plain colored"></i> Figma</span>
      </div>
    </div>
  </div>
</section>

<footer id="contact" class="container">
  <div class="footer-content">
    <div class="contact-info">
      <h2>Let's build together.</h2>
      <a href="mailto:hello@vishal-aidasani.in" class="btn btn-primary" style="display:inline-block; margin-bottom: 1rem;">hello@vishal-aidasani.in</a>
      <div class="contact-links">
        <a href="https://linkedin.com/in/vishal-aidasani" target="_blank">LinkedIn</a>
        <a href="https://github.com/vishal-2209" target="_blank">GitHub</a>
      </div>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 Vishal Aidasani</span>
    <span>Ahmedabad, India</span>
  </div>
</footer>

<script>
// Mobile Nav Toggle
const mBtn = document.getElementById('mobile-btn');
const mNav = document.getElementById('mobile-nav');

if(mBtn && mNav) {
  mBtn.addEventListener('click', () => {
    mNav.classList.toggle('open');
    if(mNav.classList.contains('open')) {
      document.body.style.overflow = 'hidden';
      mBtn.children[0].style.transform = 'translateY(7px) rotate(45deg)';
      mBtn.children[1].style.opacity = '0';
      mBtn.children[2].style.transform = 'translateY(-7px) rotate(-45deg)';
    } else {
      document.body.style.overflow = 'auto';
      mBtn.children[0].style.transform = 'none';
      mBtn.children[1].style.opacity = '1';
      mBtn.children[2].style.transform = 'none';
    }
  });

  document.querySelectorAll('.mobile-nav-links a').forEach(link => {
    link.addEventListener('click', () => {
      mNav.classList.remove('open');
      document.body.style.overflow = 'auto';
      mBtn.children[0].style.transform = 'none';
      mBtn.children[1].style.opacity = '1';
      mBtn.children[2].style.transform = 'none';
    });
  });
}

// Three.js Hero
function initThree() {
  const hc = document.getElementById('hero-canvas');
  if (!hc) return;
  const p = hc.parentElement;
  const s = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(70, p.clientWidth / p.clientHeight, 0.1, 1000);
  const r = new THREE.WebGLRenderer({ canvas: hc, alpha: true, antialias: true });
  r.setSize(p.clientWidth, p.clientHeight);
  r.setPixelRatio(Math.min(window.devicePixelRatio, 2));

  const ambientLight = new THREE.AmbientLight(0xffffff, 0.5);
  s.add(ambientLight);

  const pointLight = new THREE.PointLight(0xf97316, 4, 100);
  pointLight.position.set(0, 0, 10);
  s.add(pointLight);

  const geo = new THREE.TorusKnotGeometry(9, 2.5, 120, 16);
  const mat = new THREE.MeshStandardMaterial({ 
    color: 0x222222, 
    roughness: 0.3,
    metalness: 0.7,
    wireframe: true, 
    transparent: true, 
    opacity: 0.6 
  });
  const mesh = new THREE.Mesh(geo, mat);
  s.add(mesh);

  cam.position.z = 25;

  let tx = 0, ty = 0;
  document.addEventListener('mousemove', e => {
    tx = (e.clientX / window.innerWidth - 0.5) * 1.5;
    ty = (e.clientY / window.innerHeight - 0.5) * 1.5;
    pointLight.position.x = tx * 30;
    pointLight.position.y = -ty * 30;
  });

  (function loop() {
    requestAnimationFrame(loop);
    mesh.rotation.x += 0.003;
    mesh.rotation.y += 0.004;
    mesh.rotation.x += (ty - mesh.rotation.x) * 0.02;
    mesh.rotation.y += (tx - mesh.rotation.y) * 0.02;
    r.render(s, cam);
  })();

  window.addEventListener('resize', () => {
    cam.aspect = p.clientWidth / p.clientHeight;
    cam.updateProjectionMatrix();
    r.setSize(p.clientWidth, p.clientHeight);
  });
}

document.addEventListener('DOMContentLoaded', initThree);
</script>
</body>
</html>
"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Clean UI improvements executed successfully")
