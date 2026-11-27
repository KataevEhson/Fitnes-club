const peopleSection = document.querySelector('.people-section');
const peopleToggle = document.querySelector('.people-toggle');

if (peopleSection && peopleToggle) {
    peopleToggle.addEventListener('click', function () {
        const paused = peopleSection.classList.toggle('is-paused');
        peopleToggle.setAttribute('aria-pressed', String(paused));
        peopleToggle.textContent = paused ? '▶ Продолжить' : 'Ⅱ Пауза';
    });
}
