'use strict'

const sections = document.querySelectorAll('.animate__animated');

const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
    if (entry.isIntersecting) {
        const el = entry.target;
        const animation = el.getAttribute('data-animation');
        const delay = el.dataset.delay || '0';

        el.classList.add(`animate__${animation}`, 'visible');
        el.style.animationDelay = `${delay}ms`;

        // Optional: stop observing after first animation
        observer.unobserve(el);
    }
    });
}, {
    threshold: 0.1
});

sections.forEach(section => {
    observer.observe(section);
});