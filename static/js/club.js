const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#club-navigation');
const compactNavigation = window.matchMedia('(max-width: 760px)');

function setMenu(open) {
    navigation.hidden = compactNavigation.matches && !open;
    menuButton.hidden = !compactNavigation.matches;
    menuButton.setAttribute('aria-expanded', String(compactNavigation.matches && open));
}

if (menuButton && navigation) {
    setMenu(false);
    compactNavigation.addEventListener('change', () => {
        const focusWasInMenu = navigation.contains(document.activeElement);
        const focusWasOnToggle = document.activeElement === menuButton;
        setMenu(false);
        if (compactNavigation.matches && focusWasInMenu) menuButton.focus();
        if (!compactNavigation.matches && focusWasOnToggle) navigation.querySelector('a').focus();
    });

    menuButton.addEventListener('click', () => setMenu(navigation.hidden));
    menuButton.closest('header').addEventListener('keydown', (event) => {
        if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
            setMenu(false);
            menuButton.focus();
        }
    });
}

const gallery = document.querySelector('#people-gallery');
const galleryControls = document.querySelector('.gallery-controls');

if (gallery) {
    for (const card of gallery.querySelectorAll('.people-card')) {
        card.style.alignSelf = 'start';
        card.style.marginBlockStart = '0';
        card.style.paddingTop = '4px';
    }

    for (const photo of gallery.querySelectorAll('.people-photo img')) {
        photo.style.transform = 'none';
    }
}

if (gallery && galleryControls && 'ResizeObserver' in window) {
    const previous = galleryControls.querySelector('[data-gallery-step="-1"]');
    const next = galleryControls.querySelector('[data-gallery-step="1"]');
    const motion = window.matchMedia('(prefers-reduced-motion: reduce)');

    function updateControls() {
        const remaining = gallery.scrollWidth - gallery.clientWidth - gallery.scrollLeft;
        previous.setAttribute('aria-disabled', String(gallery.scrollLeft <= 1));
        next.setAttribute('aria-disabled', String(remaining <= 1));
    }

    galleryControls.hidden = false;
    for (const button of [previous, next]) {
        button.addEventListener('click', () => {
            if (button.getAttribute('aria-disabled') === 'true') return;
            const card = gallery.querySelector('.people-card');
            const gap = parseFloat(getComputedStyle(card.parentElement).columnGap);
            const stride = card.getBoundingClientRect().width + gap;
            const visibleCards = Math.max(1, Math.floor((gallery.clientWidth + gap) / stride));
            const target = Math.round(gallery.scrollLeft / stride) + visibleCards * Number(button.dataset.galleryStep);
            gallery.scrollTo({ left: target * stride, behavior: motion.matches ? 'auto' : 'smooth' });
        });
    }
    gallery.addEventListener('scroll', updateControls, { passive: true });
    new ResizeObserver(updateControls).observe(gallery);
    updateControls();
}
