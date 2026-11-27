
document.querySelectorAll('input[type="password"]').forEach(function (input) {
    const wrapper = document.createElement('span');
    wrapper.className = 'password-wrap';
    input.parentNode.insertBefore(wrapper, input);
    wrapper.appendChild(input);
    const toggle = document.createElement('button');
    toggle.type = 'button';
    toggle.className = 'password-toggle';
    toggle.textContent = 'Показать';
    toggle.setAttribute('aria-label', 'Показать пароль');
    toggle.setAttribute('aria-pressed', 'false');
    wrapper.appendChild(toggle);

    toggle.addEventListener('click', function () {
        const show = input.type === 'password';
        input.type = show ? 'text' : 'password';
        toggle.textContent = show ? 'Скрыть' : 'Показать';
        toggle.setAttribute('aria-label', show ? 'Скрыть пароль' : 'Показать пароль');
        toggle.setAttribute('aria-pressed', String(show));
    });
});


if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('.form-card .button').forEach(function (button) {
        button.addEventListener('click', function (event) {
            const ripple = document.createElement('span');
            const box = button.getBoundingClientRect();
            ripple.className = 'ripple';
            ripple.style.left = (event.clientX - box.left - 6) + 'px';
            ripple.style.top = (event.clientY - box.top - 6) + 'px';
            button.appendChild(ripple);
            ripple.addEventListener('animationend', function () { ripple.remove(); });
        });
    });
}





