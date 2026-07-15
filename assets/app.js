(function () {
  'use strict';

  // Intersection Observer for reveal animations
  const observerOptions = {
    root: null,
    rootMargin: '0px 0px -50px 0px',
    threshold: 0.05,
  };

  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        revealObserver.unobserve(entry.target);
      }
    });
  }, observerOptions);

  document.querySelectorAll('.reveal').forEach((el) => revealObserver.observe(el));

  // Safety fallback: ensure content is visible after a short delay
  setTimeout(() => {
    document.querySelectorAll('.reveal').forEach((el) => el.classList.add('visible'));
  }, 1500);

  // Progress line
  const progressLine = document.getElementById('progressLine');
  function updateProgress() {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const progress = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
    if (progressLine) {
      progressLine.style.width = progress + '%';
    }
  }

  window.addEventListener('scroll', updateProgress, { passive: true });
  updateProgress();

  // Navigation active state
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-links a');

  function updateActiveNav() {
    let current = '';
    sections.forEach((section) => {
      const sectionTop = section.offsetTop - 120;
      if (window.scrollY >= sectionTop) {
        current = section.getAttribute('id');
      }
    });

    navLinks.forEach((link) => {
      link.classList.remove('active');
      if (link.getAttribute('href') === '#' + current) {
        link.classList.add('active');
      }
    });
  }

  window.addEventListener('scroll', updateActiveNav, { passive: true });
  updateActiveNav();

  // Mobile nav toggle
  const navToggle = document.getElementById('navToggle');
  const navLinksContainer = document.getElementById('navLinks');

  if (navToggle && navLinksContainer) {
    navToggle.addEventListener('click', () => {
      navToggle.classList.toggle('open');
      navLinksContainer.classList.toggle('open');
    });

    navLinksContainer.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        navToggle.classList.remove('open');
        navLinksContainer.classList.remove('open');
      });
    });
  }

  // To top button
  const toTop = document.getElementById('toTop');
  function toggleToTop() {
    if (toTop) {
      if (window.scrollY > 500) {
        toTop.classList.add('visible');
      } else {
        toTop.classList.remove('visible');
      }
    }
  }

  window.addEventListener('scroll', toggleToTop, { passive: true });
  toggleToTop();

  if (toTop) {
    toTop.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // Code tabs
  document.querySelectorAll('.tabbed-code').forEach((tabbed) => {
    const buttons = tabbed.querySelectorAll('.tab-btn');
    const contents = tabbed.querySelectorAll('.tab-content');

    buttons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const target = btn.dataset.tab;

        buttons.forEach((b) => b.classList.remove('active'));
        contents.forEach((c) => c.classList.remove('active'));

        btn.classList.add('active');
        const activeContent = tabbed.querySelector('#' + target);
        if (activeContent) {
          activeContent.classList.add('active');
        }
      });
    });
  });

  // Copy buttons
  document.querySelectorAll('.copy-btn').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const wrapper = btn.closest('.tab-content') || btn.parentElement;
      const codeBlock = wrapper.querySelector('pre code');
      if (!codeBlock) return;

      const text = codeBlock.innerText;

      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(text);
        } else {
          const textarea = document.createElement('textarea');
          textarea.value = text;
          textarea.style.position = 'fixed';
          textarea.style.opacity = '0';
          document.body.appendChild(textarea);
          textarea.select();
          document.execCommand('copy');
          document.body.removeChild(textarea);
        }

        const original = btn.textContent;
        btn.textContent = 'Скопировано ✓';
        btn.classList.add('copied');

        setTimeout(() => {
          btn.textContent = original;
          btn.classList.remove('copied');
        }, 2000);
      } catch (err) {
        console.error('Copy failed', err);
        btn.textContent = 'Ошибка';
        setTimeout(() => {
          btn.textContent = 'Копировать';
        }, 2000);
      }
    });
  });

  // Smooth reveal on load for hero
  setTimeout(() => {
    document.querySelectorAll('.hero .reveal').forEach((el) => el.classList.add('visible'));
  }, 100);
})();
