/* ============================================
   NOVA FITNESS — Main JavaScript
   Handles: Navigation, FAQ, Popup, Scroll effects
   ============================================ */

document.addEventListener('DOMContentLoaded', () => {

  // --- Mobile Menu Toggle ---
  const toggle = document.querySelector('.navbar-toggle');
  const mobileMenu = document.querySelector('.mobile-menu');
  const mobileClose = document.querySelector('.mobile-menu-close');

  if (toggle && mobileMenu) {
    toggle.addEventListener('click', () => mobileMenu.classList.add('active'));
    if (mobileClose) {
      mobileClose.addEventListener('click', () => mobileMenu.classList.remove('active'));
    }
    mobileMenu.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => mobileMenu.classList.remove('active'));
    });
  }

  // --- FAQ Accordion ---
  document.querySelectorAll('.faq-question').forEach(question => {
    question.addEventListener('click', () => {
      const item = question.parentElement;
      const isActive = item.classList.contains('active');
      // Close all
      document.querySelectorAll('.faq-item').forEach(i => i.classList.remove('active'));
      // Open clicked (if it was closed)
      if (!isActive) item.classList.add('active');
    });
  });

  // --- Email Popup (shows after 30 seconds or 50% scroll, once per session) ---
  const popupOverlay = document.querySelector('.email-popup-overlay');
  const popupClose = document.querySelector('.email-popup-close');

  if (popupOverlay && !sessionStorage.getItem('nova_popup_shown')) {
    const showPopup = () => {
      popupOverlay.classList.add('active');
      sessionStorage.setItem('nova_popup_shown', 'true');
    };

    // Timer trigger
    const popupTimer = setTimeout(showPopup, 30000);

    // Scroll trigger
    const scrollHandler = () => {
      const scrollPercent = (window.scrollY / (document.body.scrollHeight - window.innerHeight)) * 100;
      if (scrollPercent > 50) {
        showPopup();
        clearTimeout(popupTimer);
        window.removeEventListener('scroll', scrollHandler);
      }
    };
    window.addEventListener('scroll', scrollHandler);

    if (popupClose) {
      popupClose.addEventListener('click', () => {
        popupOverlay.classList.remove('active');
        clearTimeout(popupTimer);
        window.removeEventListener('scroll', scrollHandler);
      });
    }

    // Close on overlay click
    popupOverlay.addEventListener('click', (e) => {
      if (e.target === popupOverlay) {
        popupOverlay.classList.remove('active');
        clearTimeout(popupTimer);
      }
    });
  }

  // --- Sticky Banner (shows after scrolling past hero) ---
  const stickyBanner = document.querySelector('.sticky-banner');
  if (stickyBanner) {
    window.addEventListener('scroll', () => {
      if (window.scrollY > window.innerHeight) {
        stickyBanner.classList.add('active');
      } else {
        stickyBanner.classList.remove('active');
      }
    });
  }

  // --- Navbar Background on Scroll ---
  const navbar = document.querySelector('.navbar');
  if (navbar) {
    window.addEventListener('scroll', () => {
      if (window.scrollY > 50) {
        navbar.style.padding = '10px 0';
        navbar.style.boxShadow = '0 2px 20px rgba(0,0,0,0.3)';
      } else {
        navbar.style.padding = '15px 0';
        navbar.style.boxShadow = 'none';
      }
    });
  }

  // --- Smooth Scroll for Anchor Links ---
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', (e) => {
      const target = document.querySelector(anchor.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });

});
