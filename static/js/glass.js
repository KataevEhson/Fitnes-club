// A quiet reflection follows the pointer only on devices with a mouse.
if (window.matchMedia('(hover: hover) and (prefers-reduced-motion: no-preference)').matches) {
    document.querySelectorAll('.header, .card, .overview-card').forEach(function (panel) {
        let frame;
        panel.addEventListener('pointermove', function (event) {
            cancelAnimationFrame(frame);
            frame = requestAnimationFrame(function () {
                const rect = panel.getBoundingClientRect();
                panel.style.setProperty('--glass-x', (event.clientX - rect.left) + 'px');
                panel.style.setProperty('--glass-y', (event.clientY - rect.top) + 'px');
            });
        });
        panel.addEventListener('pointerleave', function () {
            cancelAnimationFrame(frame);
            panel.style.removeProperty('--glass-x');
            panel.style.removeProperty('--glass-y');
        });
    });
}


