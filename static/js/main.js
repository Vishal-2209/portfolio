(function () {
  'use strict';

  var prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function initScrollReveal() {
    var targets = document.querySelectorAll('.reveal');
    if (!targets.length || prefersReducedMotion) {
      targets.forEach(function (el) { el.style.opacity = '1'; });
      return;
    }

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          var delay = entry.target.getAttribute('data-delay') || 0;
          entry.target.style.transitionDelay = delay + 'ms';
          entry.target.classList.remove('reveal-hidden');
          entry.target.classList.add('reveal-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

    targets.forEach(function (el) {
      el.classList.add('reveal-hidden');
      observer.observe(el);
    });
  }

  function initTypingEffect() {
    var el = document.getElementById('typing-text');
    if (!el || prefersReducedMotion) return;

    var phrases = JSON.parse(el.getAttribute('data-phrases') || '[]');
    if (!phrases.length) return;

    var cursor = el.querySelector('.cursor');
    var textSpan = el.querySelector('.text');
    if (!textSpan) return;

    var phraseIndex = 0;
    var charIndex = 0;
    var isDeleting = false;
    var isPaused = false;

    function type() {
      if (isPaused) {
        setTimeout(type, 2000);
        isPaused = false;
        return;
      }

      var current = phrases[phraseIndex];

      if (!isDeleting) {
        charIndex++;
        textSpan.textContent = current.substring(0, charIndex);
        if (cursor) cursor.style.opacity = '1';

        if (charIndex === current.length) {
          isPaused = true;
          isDeleting = true;
          setTimeout(type, 2500);
          return;
        }
        setTimeout(type, 40 + Math.random() * 60);
      } else {
        charIndex--;
        textSpan.textContent = current.substring(0, charIndex);

        if (charIndex === 0) {
          isDeleting = false;
          phraseIndex = (phraseIndex + 1) % phrases.length;
          setTimeout(type, 400);
          return;
        }
        setTimeout(type, 20 + Math.random() * 30);
      }
    }

    setTimeout(type, 800);
  }

  function initNavHighlight() {
    var navLinks = document.querySelectorAll('nav a[href^="#"]');
    var sections = [];
    navLinks.forEach(function (link) {
      var id = link.getAttribute('href').slice(1);
      var section = document.getElementById(id);
      if (section) sections.push({ id: id, el: section, link: link });
    });

    if (!sections.length) return;

    function update() {
      var scrollY = window.scrollY + 120;
      var current = null;

      for (var i = 0; i < sections.length; i++) {
        var sec = sections[i];
        if (sec.el.offsetTop <= scrollY) {
          current = sec.id;
        }
      }

      navLinks.forEach(function (link) {
        link.classList.remove('text-white', 'nav-active');
        link.classList.add('text-zinc-400');
        if (link.getAttribute('href') === '#' + current) {
          link.classList.remove('text-zinc-400');
          link.classList.add('text-white', 'nav-active');
        }
      });
    }

    window.addEventListener('scroll', update, { passive: true });
    update();
  }

  function initMobileMenu() {
    var menuBtn = document.getElementById('mobile-menu-btn');
    var closeBtn = document.getElementById('mobile-menu-close');
    var mobileMenu = document.getElementById('mobile-menu');
    var mobileLinks = document.querySelectorAll('.mobile-link');

    if (!menuBtn || !mobileMenu) return;

    function openMenu() {
      mobileMenu.classList.remove('hidden');
      mobileMenu.classList.add('flex');
      document.body.style.overflow = 'hidden';
    }

    function closeMenu() {
      mobileMenu.classList.add('hidden');
      mobileMenu.classList.remove('flex');
      document.body.style.overflow = '';
    }

    menuBtn.addEventListener('click', openMenu);

    if (closeBtn) {
      closeBtn.addEventListener('click', closeMenu);
    }

    mobileLinks.forEach(function (link) {
      link.addEventListener('click', closeMenu);
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !mobileMenu.classList.contains('hidden')) {
        closeMenu();
      }
    });
  }

  function initDock() {
    var dock = document.getElementById('dock');
    var hint = document.getElementById('dock-hint');
    if (!dock || prefersReducedMotion) return;

    var showTimeout = null;
    var hideTimeout = null;
    var lastScrollY = window.scrollY;
    var ticking = false;
    var isPinned = false;

    function showDock() {
      clearTimeout(hideTimeout);
      dock.classList.add('dock-visible');
      if (hint) hint.classList.add('active');
    }

    function hideDock() {
      if (isPinned) return;
      clearTimeout(showTimeout);
      hideTimeout = setTimeout(function () {
        dock.classList.remove('dock-visible');
        if (hint) hint.classList.remove('active');
      }, 400);
    }

    document.addEventListener('mousemove', function (e) {
      var vh = window.innerHeight;
      if (e.clientY > vh - 80) {
        showDock();
      } else {
        hideDock();
      }
    });

    document.addEventListener('touchstart', function (e) {
      var touch = e.touches[0];
      var vh = window.innerHeight;
      if (touch.clientY > vh - 80) {
        showDock();
        isPinned = true;
        setTimeout(function () { isPinned = false; }, 3000);
      }
    }, { passive: true });

    dock.addEventListener('mouseenter', function () {
      clearTimeout(hideTimeout);
    });

    dock.addEventListener('mouseleave', function () {
      hideDock();
    });

    function onScroll() {
      var currentScrollY = window.scrollY;
      var scrollUp = currentScrollY < lastScrollY;
      var atBottom = currentScrollY + window.innerHeight > document.body.scrollHeight - 50;

      if (scrollUp || atBottom) {
        showDock();
      } else if (currentScrollY > 150) {
        hideDock();
      }
      lastScrollY = currentScrollY;
      ticking = false;
    }

    window.addEventListener('scroll', function () {
      if (!ticking) {
        requestAnimationFrame(onScroll);
        ticking = true;
      }
    }, { passive: true });

    dock.classList.remove('dock-visible');
  }

  function initAppleHelloIntro() {
    var overlay = document.getElementById('iphone-setup-overlay');
    if (!overlay) return;

    var hasVisited = false;
    try {
      hasVisited = !!localStorage.getItem('va7_has_visited');
    } catch (e) {}

    if (hasVisited || prefersReducedMotion) {
      overlay.style.display = 'none';
      if (overlay.parentNode) overlay.parentNode.removeChild(overlay);
      return;
    }

    var helloSvg = document.getElementById('iphone-hello-svg');
    var langText = document.getElementById('iphone-lang-text');
    var greetings = ['hola', 'bonjour', 'ciao', 'hallo', 'नमस्ते', 'olá'];
    var currentGreet = 0;
    var greetTimer = null;
    var dismissed = false;

    function unlockScreen() {
      if (dismissed || !overlay) return;
      dismissed = true;
      clearInterval(greetTimer);

      overlay.classList.add('slide-unlock');

      try {
        localStorage.setItem('va7_has_visited', 'true');
      } catch (e) {}

      setTimeout(function () {
        if (overlay && overlay.parentNode) {
          overlay.parentNode.removeChild(overlay);
        }
      }, 700);
    }

    // Step 1: Show cursive "hello" drawing (2.4s)
    // Step 2: Cycle multilingual greetings like real iPhone
    setTimeout(function () {
      if (dismissed) return;
      if (helloSvg) {
        helloSvg.style.opacity = '0';
        helloSvg.style.transform = 'scale(0.95)';
      }

      function showNextGreeting() {
        if (dismissed || !langText) return;
        langText.classList.remove('active');

        setTimeout(function () {
          if (dismissed || !langText) return;
          langText.textContent = greetings[currentGreet];
          langText.classList.add('active');
          currentGreet = (currentGreet + 1) % greetings.length;
        }, 300);
      }

      showNextGreeting();
      greetTimer = setInterval(showNextGreeting, 1500);

      // Auto unlock after full intro cycle (4.8s)
      setTimeout(function () {
        unlockScreen();
      }, 3600);
    }, 2400);

    // Click / Tap to Unlock
    overlay.addEventListener('click', unlockScreen);

    // Touch Swipe Up to Unlock (real iPhone gesture)
    var touchStartY = 0;
    overlay.addEventListener('touchstart', function (e) {
      touchStartY = e.touches[0].clientY;
    }, { passive: true });

    overlay.addEventListener('touchend', function (e) {
      var touchEndY = e.changedTouches[0].clientY;
      if (touchStartY - touchEndY > 40) {
        unlockScreen();
      }
    }, { passive: true });

    // Scroll or Wheel to Unlock
    overlay.addEventListener('wheel', function (e) {
      if (Math.abs(e.deltaY) > 10) {
        unlockScreen();
      }
    }, { passive: true });

    // Any Key to Unlock
    document.addEventListener('keydown', function () {
      if (!dismissed) unlockScreen();
    }, { once: true });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initAppleHelloIntro();
    initScrollReveal();
    initTypingEffect();
    initNavHighlight();
    initMobileMenu();
    initDock();
  });

})();
