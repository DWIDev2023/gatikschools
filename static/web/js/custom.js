'use strict'

$(document).ready(function() {
    if ($(window).width() <= 1024){
        $('.menu-toggle').removeClass('invisible');
        $('.menu-toggle').addClass('visible');
        $('#respMenu').addClass('invisible');
    }else{
        $('.menu-toggle').addClass('invisible');
        $('.menu-toggle').removeClass('visible');
        $('#respMenu').removeClass('invisible');
    }
    $('.menu-toggle').on('click', function(){
        $('#respMenu').toggleClass('invisible');
    });

    var btn = $('.top-navigate');

    $(window).scroll(function() {
        if ($(window).scrollTop() > 300) {
            btn.addClass('show');
        } else {
            btn.removeClass('show');
        }
    });

    btn.on('click', function(e) {
        e.preventDefault();
        $('html, body').animate({scrollTop:0}, '300');
    });

    
})

(function() {
    // Get the section slug passed from Django
    const sectionSlug = "{{ slug|escapejs }}";

    // Run scroll AFTER the entire page is fully rendered and painted
    function scrollToSection() {
        if (!sectionSlug) return;
        const target = document.getElementById(sectionSlug);
        if (!target) return;

        // Use offset if you have a fixed navbar
        const headerOffset = 80; // adjust this value
        const elementPosition = target.getBoundingClientRect().top + window.scrollY;
        const offsetPosition = elementPosition - headerOffset;

        window.scrollTo({ top: offsetPosition, behavior: "smooth" });
    }

    // 1. Run after full load
    window.addEventListener("load", () => {
        setTimeout(scrollToSection, 300);
    });

    // 2. Run again after a short delay (covers super-fast loads)
    document.addEventListener("readystatechange", () => {
        if (document.readyState === "complete") {
        setTimeout(scrollToSection, 400);
        }
    });

    // 3. Also handle navigation clicks (same page)
    document.querySelectorAll("nav a").forEach(link => {
        link.addEventListener("click", function(e) {
            const href = this.getAttribute("href");
            const slug = href.split("/").filter(Boolean).pop();
            const target = document.getElementById(slug);
        
            if (target) {
                e.preventDefault();
                const elementPosition = target.getBoundingClientRect().top + window.scrollY;
                const offsetPosition = elementPosition - 80;
                window.scrollTo({ top: offsetPosition, behavior: "smooth" });
                history.pushState(null, "", href);
            }
        });
    });
})();

document.addEventListener("DOMContentLoaded", function () {
    const buttons = document.querySelectorAll(".btn-tabs");
    const tabs = document.querySelectorAll(".tab1, .tab2, .tab3, .tab4");

    // Only run if both buttons and tabs exist
    if (buttons.length && tabs.length) {
        buttons.forEach(btn => {
            btn.addEventListener("click", function () {
                // Remove 'active' from all buttons
                buttons.forEach(b => b.classList.remove("active"));
                // Hide all tabs
                tabs.forEach(tab => tab.classList.add("d-none"));

                // Add 'active' to clicked button
                this.classList.add("active");

                // Determine which tab to show based on button class (p1 -> tab1)
                for (let i = 1; i <= 4; i++) {
                    if (this.classList.contains(`p${i}`)) {
                        const targetTab = document.querySelector(`.tab${i}`);
                        if (targetTab) targetTab.classList.remove("d-none");
                        break;
                    }
                }
            });
        });
    }

    if (window.location.pathname === "/founders") {
        const section = document.querySelector(".founder-section");
        if (section) {
            section.scrollIntoView({ behavior: "smooth" });
        }
    }

    if (window.location.pathname === "/methodology-of-education") {
        const section = document.querySelector(".method-section");
        if (section) {
            section.scrollIntoView({ behavior: "smooth" });
        }
    }

    const activateTab = (tabIndex) => {
        // Deactivate all
        buttons.forEach(b => b.classList.remove("active"));
        tabs.forEach(tab => tab.classList.add("d-none"));

        // Activate selected
        const activeButton = document.querySelector(`.btn-tabs.p${tabIndex}`);
        const activeTab = document.querySelector(`.tab${tabIndex}`);
        if (activeButton) activeButton.classList.add("active");
        if (activeTab) activeTab.classList.remove("d-none");

        // Scroll to tabs container
        const tabsContainer = document.querySelector(".tabs-container");
        if (tabsContainer) tabsContainer.scrollIntoView({ behavior: "smooth" });
    };

    if (window.location.pathname === "/foundational-program") {
        activateTab(1);
    }

    if (window.location.pathname === "/preparatory-program") {
        activateTab(2);
    }

    if (window.location.pathname === "/middle-school-program") {
        activateTab(3);
    }

    if (window.location.pathname === "/secondary-school-program") {
        activateTab(4);
    }
});
