document.addEventListener('DOMContentLoaded', () => {
    const toggle = document.getElementById('sitemapToggle');
    const closeBtn = document.getElementById('sitemapClose');
    const body = document.body;

    function openSitemap() {
        body.classList.add('sitemap-open');
    }

    function closeSitemap() {
        body.classList.remove('sitemap-open');
    }

    if (toggle) {
        toggle.addEventListener('click', openSitemap);
    }

    if (closeBtn) {
        closeBtn.addEventListener('click', closeSitemap);
    }

    // Close sitemap with ESC key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            closeSitemap();
        }
    });

    // ===== MOBILE NAV TOGGLE =====
    const navToggle = document.getElementById("navToggle");
    const navLinks = document.querySelectorAll(".nav-links a");

    if (navToggle) {
        navToggle.addEventListener("click", () => {
            body.classList.toggle("nav-open");
        });

        // Close menu when a link is clicked
        navLinks.forEach(link => {
            link.addEventListener("click", () => {
                body.classList.remove("nav-open");
            });
        });
    }

});

