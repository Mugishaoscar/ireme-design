// Ireme Design – small progressive enhancements.
// Every page still works without JavaScript.

(function () {
    "use strict";

    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

    /* ---------- Mobile navigation ---------- */

    function setUpNavigation() {
        const toggle = document.querySelector(".nav-toggle");
        const nav = document.getElementById("site-nav");
        if (!toggle || !nav) return;

        function setOpen(open) {
            toggle.setAttribute("aria-expanded", String(open));
            nav.classList.toggle("is-open", open);
        }

        toggle.addEventListener("click", () => {
            setOpen(toggle.getAttribute("aria-expanded") !== "true");
        });

        document.addEventListener("keydown", (event) => {
            if (event.key === "Escape" && nav.classList.contains("is-open")) {
                setOpen(false);
                toggle.focus();
            }
        });
    }

    /* ---------- Testimonial carousel ----------
       Slides one card to the left, pauses so people can read,
       then repeats. The second copy of the cards makes the wrap seamless. */

    const PAUSE_MS = 4000;

    function setUpCarousel() {
        const track = document.querySelector(".review-track");
        if (!track) return;

        const belt = track.querySelector(".review-belt");
        const group = belt.querySelector(".review-group");
        const duplicate = group.nextElementSibling;
        const cards = Array.from(group.children);

        if (cards.length < 2 || !duplicate) return;

        let current = 0;
        let timer = null;
        let paused = false;

        function positionAt(index) {
            const target = index === cards.length ? duplicate : cards[index];
            belt.style.transform = `translateX(-${target.offsetLeft}px)`;
        }

        function schedule() {
            window.clearTimeout(timer);
            timer = window.setTimeout(step, PAUSE_MS);
        }

        function step() {
            if (paused || document.hidden || reducedMotion.matches) {
                schedule();
                return;
            }
            belt.classList.add("is-sliding");
            current += 1;
            positionAt(current);
        }

        function start() {
            if (reducedMotion.matches) {
                // Let people scroll the cards themselves instead.
                track.classList.remove("is-animated");
                belt.classList.remove("is-sliding");
                belt.style.transform = "";
                current = 0;
                return;
            }
            track.classList.add("is-animated");
            schedule();
        }

        belt.addEventListener("transitionend", (event) => {
            if (event.target !== belt || event.propertyName !== "transform") return;

            if (current === cards.length) {
                // Both copies start with the same card, so this jump is invisible.
                belt.classList.remove("is-sliding");
                current = 0;
                positionAt(0);
            }
            schedule();
        });

        // Hold still while someone is reading or using the keyboard.
        track.addEventListener("mouseenter", () => { paused = true; });
        track.addEventListener("mouseleave", () => { paused = false; });
        track.addEventListener("focusin", () => { paused = true; });
        track.addEventListener("focusout", () => { paused = false; });

        window.addEventListener("resize", () => {
            if (track.classList.contains("is-animated")) {
                belt.classList.remove("is-sliding");
                positionAt(current);
            }
        });

        reducedMotion.addEventListener("change", start);
        start();
    }

    /* ---------- "View more" on Our Work ---------- */

    function setUpViewMore() {
        document.querySelectorAll("[data-view-more]").forEach((button) => {
            const list = document.getElementById(button.getAttribute("aria-controls"));
            if (!list) return;

            const extras = list.querySelectorAll(".is-extra");
            if (!extras.length) {
                button.parentElement.remove();
                return;
            }

            extras.forEach((item) => { item.hidden = true; });
            button.parentElement.hidden = false;

            button.addEventListener("click", () => {
                extras.forEach((item) => { item.hidden = false; });
                button.setAttribute("aria-expanded", "true");
                button.parentElement.hidden = true;
                const firstNew = extras[0].querySelector("button, a");
                if (firstNew) firstNew.focus();
            });
        });
    }

    /* ---------- Photo viewer ---------- */

    function setUpLightbox() {
        const dialog = document.getElementById("photo-viewer");
        if (!dialog || typeof dialog.showModal !== "function") return;

        const image = dialog.querySelector("img");
        const caption = dialog.querySelector(".lightbox-caption");

        // Each photo is a normal link to the full image, so it still works without JavaScript.
        document.querySelectorAll("a[data-caption]").forEach((link) => {
            link.addEventListener("click", (event) => {
                event.preventDefault();
                image.src = link.href;
                image.alt = link.querySelector("img").alt;
                caption.textContent = link.dataset.caption;
                dialog.showModal();
            });
        });

        dialog.querySelector(".lightbox-close").addEventListener("click", () => dialog.close());

        // Close when clicking the dark area around the photo.
        dialog.addEventListener("click", (event) => {
            if (event.target === dialog) dialog.close();
        });

        dialog.addEventListener("close", () => { image.removeAttribute("src"); });
    }

    setUpNavigation();
    setUpCarousel();
    setUpViewMore();
    setUpLightbox();
})();
