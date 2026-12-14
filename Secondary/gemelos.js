(() => {
    const details = document.querySelector(".digital-config-details");
    const summary = details?.querySelector("summary");
    const capabilities = details?.querySelector(".digital-capabilities");
    const presentation = details?.closest(".digital-model-card")?.querySelector(".digital-model-intro, .digital-model-content");

    if (!details || !summary || !capabilities || !presentation) return;

    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
    const siteHeader = document.getElementById("site-header");
    let isAnimating = false;
    let detailAnimationToken = 0;

    const slides = [...document.querySelectorAll("[data-digital-slide]")];
    const carouselButtons = [...document.querySelectorAll("[data-model-step]")];
    let activeSlideIndex = Math.max(0, slides.findIndex(slide => !slide.hidden));
    let isChangingSlide = false;

    const fitPresentationVideo = slide => {
        if (!slide || slide.hidden) return;
        const videoFrame = slide.querySelector(".digital-model-video");
        if (!videoFrame || videoFrame.classList.contains("canal-demonstration")) return;

        const documentTop = videoFrame.getBoundingClientRect().top + window.scrollY;
        const remainingHeight = window.innerHeight - documentTop - 32;
        if (remainingHeight <= 0) return;

        const availableCardWidth = slide.clientWidth - 36;
        const maxWidth = Math.min(
            window.innerWidth * 0.84,
            window.innerHeight * 0.98,
            1100,
            availableCardWidth,
            remainingHeight * (16 / 9)
        );

        if (Number.isFinite(maxWidth) && maxWidth > 0) {
            videoFrame.style.width = `${Math.floor(maxWidth)}px`;
        }
    };

    const fitActivePresentationVideo = () => fitPresentationVideo(slides[activeSlideIndex]);
    window.requestAnimationFrame(fitActivePresentationVideo);
    window.addEventListener("resize", fitActivePresentationVideo, { passive: true });
    window.addEventListener("load", fitActivePresentationVideo, { once: true });

    for (const demoFrame of document.querySelectorAll("#model-selector-demonstration-frame, #elements-demonstration-frame, #configuration-demonstration-frame, #solver-showcase-frame, #solver-demonstration-frame, #obstacle-demonstration-frame")) {
        let demoVisible = false;
        const isPickerDemo = demoFrame.id === "model-selector-demonstration-frame";
        const isElementsDemo = demoFrame.id === "elements-demonstration-frame";
        const isConfigurationDemo = demoFrame.id === "configuration-demonstration-frame";
        const messageType = isPickerDemo ? "leich-picker-demonstration" : isElementsDemo ? "leich-elements-demonstration" : demoFrame.id === "solver-demonstration-frame" || demoFrame.id === "solver-showcase-frame" ? "leich-solver-demonstration" : "leich-obstacle-demonstration";
        const syncDemo = () => {
            demoFrame.contentWindow?.postMessage({ type: messageType, theme: document.documentElement.dataset.theme === "dark" ? "dark" : "light", playing: demoVisible && (isPickerDemo || isElementsDemo || isConfigurationDemo || demoFrame.id === "solver-showcase-frame" || !document.hidden) }, "*");
        };
        demoFrame.addEventListener("load", syncDemo);
        new MutationObserver(syncDemo).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
        new IntersectionObserver(entries => {
            demoVisible = entries.some(entry => entry.isIntersecting);
            if (demoVisible && !demoFrame.hasAttribute("src")) demoFrame.src = demoFrame.dataset.src;
            syncDemo();
        }).observe(demoFrame);
        document.addEventListener("visibilitychange", syncDemo);
    }

    const syncAccessibleName = () => {
        summary.setAttribute(
            "aria-label",
            details.open ? "Contraer configuración" : "Saber más de su configuración"
        );
    };

    const returnToPresentation = () => {
        const headerHeight = Math.max(siteHeader?.getBoundingClientRect().height ?? 0, 176);
        const targetTop = window.scrollY + presentation.getBoundingClientRect().top - headerHeight - 24;

        window.scrollTo({
            top: Math.max(0, targetTop),
            behavior: reducedMotion.matches ? "auto" : "smooth"
        });
    };

    const afterHeightTransition = (token, callback) => {
        let finished = false;
        let timeoutId;

        const finish = () => {
            if (finished) return;
            finished = true;
            window.clearTimeout(timeoutId);
            capabilities.removeEventListener("transitionend", onTransitionEnd);
            if (token === detailAnimationToken) callback();
        };

        const onTransitionEnd = event => {
            if (event.target === capabilities && event.propertyName === "height") finish();
        };

        capabilities.addEventListener("transitionend", onTransitionEnd);
        timeoutId = window.setTimeout(finish, 700);
    };

    const expand = () => {
        const token = ++detailAnimationToken;
        isAnimating = true;
        details.open = true;
        syncAccessibleName();

        capabilities.style.height = "0px";
        capabilities.style.opacity = "0";
        capabilities.style.transform = "translateY(-12px)";
        void capabilities.offsetHeight;

        afterHeightTransition(token, () => {
            capabilities.style.height = "auto";
            capabilities.style.opacity = "1";
            capabilities.style.transform = "translateY(0)";
            isAnimating = false;
        });

        window.requestAnimationFrame(() => {
            capabilities.style.height = `${capabilities.scrollHeight}px`;
            capabilities.style.opacity = "1";
            capabilities.style.transform = "translateY(0)";
        });
    };

    const collapse = () => {
        const token = ++detailAnimationToken;
        isAnimating = true;
        capabilities.style.height = `${capabilities.scrollHeight}px`;
        capabilities.style.opacity = "1";
        capabilities.style.transform = "translateY(0)";
        void capabilities.offsetHeight;

        afterHeightTransition(token, () => {
            details.open = false;
            syncAccessibleName();
            capabilities.style.removeProperty("height");
            capabilities.style.removeProperty("opacity");
            capabilities.style.removeProperty("transform");
            isAnimating = false;
            window.requestAnimationFrame(returnToPresentation);
        });

        window.requestAnimationFrame(() => {
            capabilities.style.height = "0px";
            capabilities.style.opacity = "0";
            capabilities.style.transform = "translateY(-12px)";
        });
    };

    const resetCardDetails = card => {
        const cardDetails = card.querySelector(".digital-config-details");
        if (!cardDetails) return;

        if (cardDetails === details) {
            detailAnimationToken++;
            isAnimating = false;
        }

        cardDetails.open = false;
        const cardSummary = cardDetails.querySelector("summary");
        cardSummary?.setAttribute("aria-label", "Saber más de su configuración");
        const panel = cardDetails.querySelector(".digital-capabilities");
        panel?.style.removeProperty("height");
        panel?.style.removeProperty("opacity");
        panel?.style.removeProperty("transform");
    };

    const changeSlide = step => {
        if (isChangingSlide || slides.length < 2) return;

        const nextIndex = (activeSlideIndex + step + slides.length) % slides.length;
        if (nextIndex === activeSlideIndex) return;

        const currentSlide = slides[activeSlideIndex];
        const nextSlide = slides[nextIndex];
        resetCardDetails(currentSlide);

        if (reducedMotion.matches) {
            currentSlide.hidden = true;
            nextSlide.hidden = false;
            activeSlideIndex = nextIndex;
            return;
        }

        isChangingSlide = true;
        const direction = step < 0 ? "backward" : "forward";
        const exitClass = `is-exiting-${direction}`;
        const enterClass = `is-entering-${direction}`;
        currentSlide.classList.add(exitClass);

        window.setTimeout(() => {
            currentSlide.hidden = true;
            currentSlide.classList.remove(exitClass);
            nextSlide.hidden = false;
            nextSlide.classList.add(enterClass);
            activeSlideIndex = nextIndex;
            window.requestAnimationFrame(() => fitPresentationVideo(nextSlide));
        }, 260);

        window.setTimeout(() => {
            nextSlide.classList.remove(enterClass);
            isChangingSlide = false;
        }, 700);
    };

    carouselButtons.forEach(button => {
        button.addEventListener("click", () => changeSlide(Number(button.dataset.modelStep)));
    });

    summary.addEventListener("click", event => {
        event.preventDefault();
        if (isAnimating) return;

        if (reducedMotion.matches) {
            details.open = !details.open;
            syncAccessibleName();
            if (!details.open) window.requestAnimationFrame(returnToPresentation);
            return;
        }

        if (details.open) collapse();
        else expand();
    });
})();
