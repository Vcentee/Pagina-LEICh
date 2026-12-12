const navbar = document.getElementById("navbar");
const navLinks = document.getElementById("nav-links");
const siteHeader = document.getElementById("site-header");
const institutionalBar = document.querySelector(".institutional-bar");

// IDENTIFICAR Y DESACTIVAR LA PÁGINA ACTUAL

const currentPath = window.location.pathname;
const isHomePage = currentPath === "/" || currentPath.endsWith("/index.html");

const themeToggle = document.querySelector(".theme-toggle");
const themeCueStorageKey = "leic-theme-cue-dismissed";
let themeCueDismissed = false;
try {
    themeCueDismissed = localStorage.getItem(themeCueStorageKey) === "true";
} catch (error) {
    // La pista puede ocultarse durante esta visita aunque el navegador no permita guardarlo.
}
if (themeToggle) {
    let themeTransitionTimer;
    const renderTheme = theme => {
        const isDark = theme === "dark";
        document.documentElement.dataset.theme = isDark ? "dark" : "light";
        themeToggle.setAttribute("aria-pressed", String(isDark));
        themeToggle.setAttribute("aria-label", isDark ? "Activar modo claro" : "Activar modo oscuro");
        themeToggle.title = isDark ? "Activar modo claro" : "Activar modo oscuro";
        themeToggle.innerHTML = isDark
            ? '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.42 1.42m11.3 11.3 1.42 1.42M2 12h2m16 0h2M4.93 19.07l1.42-1.42m11.3-11.3 1.42-1.42"/></svg>'
            : '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 15.2A8.5 8.5 0 0 1 8.8 3.5 8.6 8.6 0 1 0 20.5 15.2Z"/></svg>';
    };

    renderTheme(document.documentElement.dataset.theme === "dark" ? "dark" : "light");
    themeToggle.addEventListener("click", () => {
        themeCueDismissed = true;
        themeToggle.classList.remove("is-demo-hover");
        try {
            localStorage.setItem(themeCueStorageKey, "true");
        } catch (error) {
            // El cambio de tema sigue funcionando aunque no se pueda guardar esta preferencia.
        }
        window.clearTimeout(themeTransitionTimer);
        document.documentElement.classList.add("theme-transitioning");
        const nextTheme = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
        renderTheme(nextTheme);
        themeTransitionTimer = window.setTimeout(() => {
            document.documentElement.classList.remove("theme-transitioning");
        }, 450);
        try {
            localStorage.setItem("leic-theme", nextTheme);
        } catch (error) {
            // El cambio sigue funcionando durante esta visita aunque no se pueda guardar.
        }
    });
}

const homeScrollButton = document.getElementById("home-scroll-button");
const homeScrollTarget = document.getElementById("equipo-in-situ");
homeScrollButton?.addEventListener("click", event => {
    if (!homeScrollTarget) return;
    event.preventDefault();

    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const targetBox = homeScrollTarget.getBoundingClientRect();
    const targetCenterY = window.scrollY + targetBox.top + targetBox.height / 2;
    const compactHeaderHeight = window.matchMedia("(max-width: 768px)").matches ? 78 : 126;
    const viewportCenterY = compactHeaderHeight + (window.innerHeight - compactHeaderHeight) / 2;
    const targetScrollY = targetCenterY - viewportCenterY;
    window.scrollTo({ top: Math.max(0, targetScrollY), behavior: reducedMotion ? "auto" : "smooth" });
    if (window.location.hash !== "#equipo-in-situ") {
        window.history.pushState(null, "", "#equipo-in-situ");
    }
});
// Comparte el ciclo de pistas interactivas entre las páginas.
const setupInteractionCue = ({ getTargets, main = document.querySelector("main"), respectReducedMotion = true }) => {
    let cueTimers = [];
    let cueClearTimer = null;
    let activeTargets = new Set();

    const clearCue = () => {
        activeTargets.forEach(target => target.classList.remove("is-demo-hover"));
        activeTargets.clear();
        window.clearTimeout(cueClearTimer);
    };

    const motionIsAllowed = () =>
        !respectReducedMotion || !window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    const showCue = () => {
        clearCue();
        if (!motionIsAllowed()) return;

        activeTargets = new Set(getTargets().filter(target =>
            target && (target !== themeToggle || !themeCueDismissed)
        ));
        activeTargets.forEach(target => target.classList.add("is-demo-hover"));
        cueClearTimer = window.setTimeout(clearCue, 1600);
    };

    const scheduleCueSequence = (firstDelay = 0) => {
        cueTimers.forEach(timer => window.clearTimeout(timer));
        cueTimers = [];
        clearCue();
        if (!motionIsAllowed()) return;

        const lastCueAt = firstDelay === 0 ? 60000 : 65000;
        for (let cueAt = firstDelay; cueAt <= lastCueAt; cueAt += 10000) {
            cueTimers.push(window.setTimeout(showCue, cueAt));
        }
    };

    window.addEventListener("pageshow", () => scheduleCueSequence());
    main?.addEventListener("pointerover", event => {
        if (event.target.closest?.("a, button, input, select, textarea, [role='button']")) {
            scheduleCueSequence(15000);
        }
    });
};
// Pista periódica para descubrir que la flecha del inicio es interactiva.
if (homeScrollButton) setupInteractionCue({ getTargets: () => [homeScrollButton, themeToggle] });

const navItems = document.querySelectorAll(".nav-links a.nav-item");

navItems.forEach(link => {
    const linkPath = new URL(link.href).pathname;
    const isCurrentPage = isHomePage
        ? linkPath === "/" || linkPath.endsWith("/index.html")
        : linkPath === currentPath;

    if (isCurrentPage && link.getAttribute("href") !== "#contacto") {
        link.classList.add("active");
        link.setAttribute("aria-current", "page");
        link.setAttribute("tabindex", "-1");
    }
});

// CONTROL DE POSICIÓN Y ANIMACIÓN DEL HEADER

if (siteHeader && navbar && navLinks) {
    const pageEnd = document.getElementById("page-end");
    const pageBottomSpace = document.createElement("div");
    pageBottomSpace.className = "page-bottom-space";
    pageBottomSpace.setAttribute("aria-hidden", "true");
    pageEnd.insertAdjacentElement("beforebegin", pageBottomSpace);
    const headerSpacer = document.createElement("div");
    headerSpacer.className = "site-header-spacer";
    headerSpacer.setAttribute("aria-hidden", "true");
    siteHeader.insertAdjacentElement("afterend", headerSpacer);

    let headerAnimation = false;
    let atBottomObserved = false;
    let returningUpFromBottom = false;
    let previousScrollPosition = window.scrollY;
    const mobileNavbarQuery = window.matchMedia("(max-width: 768px)");
    const isAtDocumentBottom = () =>
        window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
    const setMobileCompact = compact => {
        siteHeader.classList.toggle("is-compact", compact);
        institutionalBar.classList.toggle("compact", compact);
    };
    setMobileCompact(mobileNavbarQuery.matches && window.scrollY > 70);
    let bottomTriggerDistance = mobileNavbarQuery.matches ? 0 : pageBottomSpace.offsetHeight;
    const mobileMenuToggle = document.createElement("button");
    mobileMenuToggle.type = "button";
    mobileMenuToggle.className = "mobile-nav-toggle";
    mobileMenuToggle.setAttribute("aria-controls", "nav-links");
    mobileMenuToggle.setAttribute("aria-expanded", "false");
    navbar.insertBefore(mobileMenuToggle, navLinks);

    const setMobileMenuOpen = isOpen => {
        siteHeader.classList.toggle("mobile-menu-open", isOpen);
        mobileMenuToggle.setAttribute("aria-expanded", String(isOpen));
        mobileMenuToggle.setAttribute("aria-label", isOpen ? "Cerrar menú" : "Abrir menú");
        mobileMenuToggle.innerHTML = isOpen
            ? '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>'
            : '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>';
    };

    setMobileMenuOpen(false);
    mobileMenuToggle.addEventListener("click", () => {
        setMobileMenuOpen(!siteHeader.classList.contains("mobile-menu-open"));
    });
    navItems.forEach(link => link.addEventListener("click", () => setMobileMenuOpen(false)));

    const syncHeader = () => {
        if (headerAnimation) return;

        if (siteHeader.classList.contains("at-bottom") === atBottomObserved) return;

        headerAnimation = true;

        if (atBottomObserved) {
            siteHeader.classList.add("leaving");

            siteHeader.addEventListener("animationend", function leaveEnd(event) {
                if (event.animationName !== "header-leave") return;
                siteHeader.removeEventListener("animationend", leaveEnd);
                siteHeader.classList.remove("leaving");
                siteHeader.classList.add("at-bottom", "entering" );
                if (mobileNavbarQuery.matches) setMobileCompact(false);

                siteHeader.addEventListener("animationend", function enterEnd(event) {
                    if (event.animationName !== "header-enter") return;
                    siteHeader.removeEventListener("animationend", enterEnd);
                    siteHeader.classList.remove("entering");
                    headerAnimation = false;
                    syncHeader();
                });
            });

        } else {
            siteHeader.classList.add("returning");

            siteHeader.addEventListener("animationend", function returnEnd(event) {
                if (event.animationName !== "header-return") return;
                siteHeader.removeEventListener("animationend", returnEnd);

                siteHeader.classList.remove("returning", "at-bottom" );


                siteHeader.addEventListener("animationend", function topEnterEnd(event) {
                    if (event.animationName !== "header-enter-top") return;
                    siteHeader.removeEventListener("animationend", topEnterEnd);

                    siteHeader.classList.remove("entering-top");
                    headerAnimation = false;
                    syncHeader();
                });

                siteHeader.classList.add("entering-top");
            });
        }
    };

    const handleEndIntersection = entries => {
        if (mobileNavbarQuery.matches) {
            // En móvil el final se fija hasta que la persona empieza a subir.
            // Cambios tardíos de altura (por imágenes o contenido animado) no deben
            // devolver el header arriba por sí solos.
            if (!returningUpFromBottom && isAtDocumentBottom()) atBottomObserved = true;
        } else {
            const endIsInBottomZone = entries.some(entry => entry.isIntersecting);
            if (!endIsInBottomZone) returningUpFromBottom = false;
            // El margen del observador solo marca una zona de proximidad; el header
            // cambia de lugar cuando el desplazamiento alcanza el final real.
            atBottomObserved = isAtDocumentBottom() && !returningUpFromBottom;
        }
        syncHeader();
    };

    let endObserver = new IntersectionObserver(handleEndIntersection, {
        threshold: 0,
        // Escritorio detecta la zona reservada; ambos modos validan el final real.
        rootMargin: `0px 0px ${bottomTriggerDistance}px 0px`
    });

    endObserver.observe(pageEnd);

    mobileNavbarQuery.addEventListener("change", event => {
        setMobileCompact(event.matches && window.scrollY > 70);
        bottomTriggerDistance = event.matches ? 0 : pageBottomSpace.offsetHeight;
        endObserver.disconnect();
        endObserver = new IntersectionObserver(handleEndIntersection, {
            threshold: 0,
            rootMargin: `0px 0px ${bottomTriggerDistance}px 0px`
        });
        endObserver.observe(pageEnd);
    });

    // En cuanto empieza a subir, devuelve el header arriba sin esperar a salir del margen.
    window.addEventListener("scroll", () => {
        const currentScrollPosition = window.scrollY;
        const scrollingUp = currentScrollPosition < previousScrollPosition;
        const scrollingDown = currentScrollPosition > previousScrollPosition;
        previousScrollPosition = currentScrollPosition;

        setMobileCompact(mobileNavbarQuery.matches && currentScrollPosition > 70);

        if (mobileNavbarQuery.matches && siteHeader.classList.contains("mobile-menu-open")) {
            const isLeavingBottom = siteHeader.classList.contains("at-bottom") && scrollingUp;
            const isStillInDocumentFlow = !siteHeader.classList.contains("at-bottom");
            if (isLeavingBottom || isStillInDocumentFlow) setMobileMenuOpen(false);
        }

        if (scrollingUp && (atBottomObserved || siteHeader.classList.contains("at-bottom"))) {
            returningUpFromBottom = true;
            atBottomObserved = false;
            syncHeader();
            return;
        }

        if (mobileNavbarQuery.matches) {
            const reachedDocumentBottom = isAtDocumentBottom();

            if (!reachedDocumentBottom) {
                returningUpFromBottom = false;
            } else if (!returningUpFromBottom) {
                atBottomObserved = true;
                syncHeader();
            } else if (scrollingDown) {
                returningUpFromBottom = false;
                atBottomObserved = true;
                syncHeader();
            }
        } else if (scrollingDown && isAtDocumentBottom()) {
            if (returningUpFromBottom) {
                returningUpFromBottom = false;
            }
            atBottomObserved = true;
            syncHeader();
        }
    }, { passive: true });
}

// FILTROS DE LA PÁGINA DE PERSONAS

const peopleGrid = document.getElementById("people-grid");

if (peopleGrid) {
    const peopleCards = [...peopleGrid.querySelectorAll(".person-card")];
    const roleFilter = document.getElementById("role-filter");
    const researchFilter = document.getElementById("research-filter");
    const nameFilter = document.getElementById("name-filter");
    const initialPerson = new URLSearchParams(window.location.search).get("persona");
    if (initialPerson) nameFilter.value = initialPerson;
    const clearFilters = document.getElementById("clear-filters");
    const peopleResults = document.getElementById("people-results");

    const normalizeText = value => value
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .toLocaleLowerCase("es");

    const filterPeople = (animate = true) => {
        const role = normalizeText(roleFilter.value);
        const research = normalizeText(researchFilter.value);
        const name = normalizeText(nameFilter.value.trim());
        let visibleCount = 0;

        peopleCards.forEach(card => {
            const matchesRole = !role || normalizeText(card.dataset.role) === role;
            const researchLines = card.dataset.research.split("|").map(normalizeText);
            const matchesResearch = !research || researchLines.includes(research);
            const matchesName = !name || normalizeText(card.dataset.name).includes(name);
            const isVisible = matchesRole && matchesResearch && matchesName;

            const wasHidden = card.hidden;
            card.hidden = !isVisible;

            if (isVisible) {
                if (animate && wasHidden) {
                    card.classList.remove("filter-enter");
                    void card.offsetWidth;
                    card.style.setProperty("--filter-order", visibleCount);
                    card.classList.add("filter-enter");
                }
                visibleCount++;
            } else {
                card.classList.remove("filter-enter");
            }
        });

        peopleResults.textContent = `${visibleCount} ${visibleCount === 1 ? "persona encontrada" : "personas encontradas"}`;
    };

    roleFilter.addEventListener("change", filterPeople);
    researchFilter.addEventListener("change", filterPeople);
    nameFilter.addEventListener("input", filterPeople);
    clearFilters.addEventListener("click", () => requestAnimationFrame(filterPeople));

    filterPeople();
}

// Pista ocasional para descubrir los accesos de contacto.
if (peopleGrid) {
    setupInteractionCue({
        getTargets: () => [peopleGrid.querySelector(".person-card:not([hidden]) .person-contact--research"), themeToggle],
        respectReducedMotion: false
    });
}
// Pista periódica para indicar que las opciones de Contacto son clicables.
const contactOptionCards = [...document.querySelectorAll(".contact-options-grid .contact-option-card")];
if (contactOptionCards.length) {
    setupInteractionCue({ getTargets: () => [...contactOptionCards, themeToggle] });
}
if (themeToggle && !homeScrollButton && !peopleGrid && !contactOptionCards.length) {
    setupInteractionCue({ getTargets: () => [themeToggle] });
}
// FILTROS DE LA PÁGINA DE INVESTIGACIÓN

const createResearchVideoCycle = (video, frame) => {
    let restartTimer;
    let restarting = false;

    const coverBeforeEnd = () => {
        if (!Number.isFinite(video.duration) || video.duration <= 0) return;
        // Use playback time, not a wall-clock timer, so the cover stays tied to the video.
        // Begin 2.5 seconds before the end; the CSS fade finishes well before it ends.
        if (restarting || video.currentTime < video.duration - 2.5) return;

        restarting = true;
        frame.classList.add("is-fading");
        // Once the overlay is fully black, restart immediately instead of waiting for `ended`.
        restartTimer = window.setTimeout(() => {
            video.currentTime = 0;
            video.play().then(() => {
                frame.classList.remove("is-fading");
                restarting = false;
            }).catch(() => {
                frame.classList.remove("is-fading");
                restarting = false;
            });
        }, 500);
    };

    video.addEventListener("timeupdate", coverBeforeEnd);
    video.addEventListener("loadedmetadata", coverBeforeEnd);

    const startFirstPlay = () => {
        frame.classList.remove("is-fading");
        video.currentTime = 0;
        video.play().catch(() => frame.classList.remove("is-fading"));
    };

    return {
        start: startFirstPlay,
        stop() {
            window.clearTimeout(restartTimer);
            restarting = false;
            video.pause();
            video.currentTime = 0;
            frame.classList.remove("is-fading");
        }
    };
};

const syncHomeVideoFade = (video) => {
    const duration = video.duration;
    if (!Number.isFinite(duration) || duration <= 0) return;
    const time = video.currentTime;
    const opacity = Math.max(0, Math.min(1, time / 2, (duration - time) / 2));
    video.style.opacity = opacity.toFixed(3);
};

const trackHomeVideoFade = (video) => {
    let animationFrame = null;
    const update = () => {
        syncHomeVideoFade(video);
        if (video.paused || video.ended) {
            animationFrame = null;
            return;
        }
        animationFrame = window.requestAnimationFrame(update);
    };
    const start = () => {
        if (animationFrame === null) update();
    };
    video.addEventListener("play", start);
    video.addEventListener("playing", start);
    video.addEventListener("seeked", () => syncHomeVideoFade(video));
    video.addEventListener("pause", () => {
        if (animationFrame !== null) window.cancelAnimationFrame(animationFrame);
        animationFrame = null;
    });
};

const researchList = document.getElementById("research-list");

if (researchList) {
    const atmosphericVideo = researchList.querySelector(".research-video video");
    if (atmosphericVideo) {
        const atmosphericVideoLoop = createResearchVideoCycle(atmosphericVideo, atmosphericVideo.closest(".research-video"));

        const videoObserver = new IntersectionObserver((entries) => {
            if (entries.some(entry => entry.isIntersecting)) {
                atmosphericVideoLoop.start();
                videoObserver.disconnect();
            }
        }, {
            rootMargin: "0px 0px 360px 0px",
            threshold: 0
        });
        videoObserver.observe(atmosphericVideo);
    }

    const researchItems = [...researchList.querySelectorAll(".research-item")];
    const personFilter = document.getElementById("research-person-filter");
    const areaFilter = document.getElementById("research-area-filter");
    const researchFilterForm = document.getElementById("research-filters");
    const researchResultCount = document.getElementById("research-results");
    personFilter.value = new URLSearchParams(window.location.search).get("persona") || "";

    const filterResearch = () => {
        const selectedPerson = personFilter.value.trim().normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLocaleLowerCase("es");
        const selectedArea = areaFilter.value;
        let visibleCount = 0;

        researchItems.forEach(item => {
            const people = item.dataset.people ? item.dataset.people.split("|") : [];
            const normalizedPeople = people.map(person => person.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLocaleLowerCase("es"));
            const matchesPerson = !selectedPerson || normalizedPeople.some(person => person.includes(selectedPerson));
            const matchesArea = !selectedArea || item.dataset.area === selectedArea;
            const isVisible = matchesPerson && matchesArea;

            item.hidden = !isVisible;
            if (isVisible) visibleCount++;
        });

        researchResultCount.textContent = `${visibleCount} ${visibleCount === 1 ? "línea de investigación" : "líneas de investigación"}`;
    };

    personFilter.addEventListener("input", filterResearch);
    areaFilter.addEventListener("change", filterResearch);
    researchFilterForm.addEventListener("reset", () => requestAnimationFrame(filterResearch));
    filterResearch();
}

// Rotación de los avances de investigación y personas del inicio.
const homeResearchPreview = document.querySelector(".home-research-preview");
if (homeResearchPreview) {
    const researchSlides = [
        "Hemodinámica",
        "Flujo de sistemas cerrados",
        "Flujo en sistemas abiertos",
        "Gemelos digitales",
        "Modelación atmosférica y calidad del aire",
        "Reconstrucción de estados dinámicos"
    ];
    const researchName = homeResearchPreview.querySelector(".home-research-name");
    const researchCount = homeResearchPreview.querySelector(".home-slide-count");
    const researchArt = homeResearchPreview.querySelector(".home-research-art");
    const homeResearchVideo = homeResearchPreview.querySelector(".home-research-video");
    const homeResearchSection = homeResearchPreview.closest(".home-research");
    const researchArtThemes = ["hemodynamics", "closed-flow", "open-flow", "digital-twins", "atmosphere", "state-reconstruction"];
    const researchSectionThemes = ["white", "soft", "white", "soft", "soft", "soft"];
    const researchCardThemes = ["white", "soft", "white", "soft", "atmosphere", "soft"];
    let currentResearch = 0;
    let researchTransitioning = false;
    let homeVideoRestartTimer;
    let researchAutoTimer;

    homeResearchSection.dataset.theme = researchSectionThemes[currentResearch];
    homeResearchPreview.dataset.theme = researchCardThemes[currentResearch];

    if (homeResearchVideo) {
        trackHomeVideoFade(homeResearchVideo);
        homeResearchVideo.addEventListener("ended", () => {
            if (currentResearch !== 4) return;
            homeResearchVideo.style.opacity = "0";
            homeVideoRestartTimer = window.setTimeout(() => {
                if (currentResearch !== 4) return;
                homeResearchVideo.currentTime = 0;
                homeResearchVideo.play().catch(() => { homeResearchVideo.style.opacity = "1"; });
            }, 700);
        });
    }

    const showResearch = (step = 1) => {
        if (researchTransitioning) return;
        researchTransitioning = true;
        const directionClass = step < 0 ? "is-changing-backward" : "is-changing-forward";
        homeResearchPreview.classList.remove("is-changing-forward", "is-changing-backward");
        homeResearchPreview.classList.add("is-changing");
        homeResearchPreview.classList.add(directionClass);
        window.setTimeout(() => {
        currentResearch = (currentResearch + step + researchSlides.length) % researchSlides.length;
        researchName.textContent = researchSlides[currentResearch];
        researchCount.textContent = `${String(currentResearch + 1).padStart(2, "0")} / ${String(researchSlides.length).padStart(2, "0")}`;
        researchArt.setAttribute("aria-label", `Espacio para imagen de ${researchSlides[currentResearch]}`);
        researchArt.dataset.theme = researchArtThemes[currentResearch];
        homeResearchSection.dataset.theme = researchSectionThemes[currentResearch];
        homeResearchPreview.dataset.theme = researchCardThemes[currentResearch];
        window.clearTimeout(homeVideoRestartTimer);
        researchArt.classList.remove("is-fading");
        if (homeResearchVideo) {
            if (currentResearch === 4) {
                homeResearchVideo.style.opacity = "0";
                homeResearchVideo.currentTime = 0;
                homeResearchVideo.play().catch(() => {});
            } else {
                homeResearchVideo.pause();
                homeResearchVideo.currentTime = 0;
                homeResearchVideo.style.opacity = "1";
            }
        }
        }, 300);
        window.setTimeout(() => {
            homeResearchPreview.classList.remove("is-changing", "is-changing-forward", "is-changing-backward");
            researchTransitioning = false;
        }, 740);
    };
    homeResearchPreview.querySelectorAll("[data-research-step]").forEach(button => {
        button.addEventListener("click", () => {
            window.clearTimeout(researchAutoTimer);
            showResearch(Number(button.dataset.researchStep));
            scheduleResearchAdvance();
        });
    });

    const scheduleResearchAdvance = () => {
        window.clearTimeout(researchAutoTimer);
        researchAutoTimer = window.setTimeout(() => {
            if (!document.hidden) showResearch(1);
            scheduleResearchAdvance();
        }, 10000);
    };

    scheduleResearchAdvance();
}

const homePeopleTrack = document.querySelector(".home-people-track");
if (homePeopleTrack) {
    const originalCards = [...homePeopleTrack.querySelectorAll(".home-person-card")];
    originalCards.forEach(card => {
        const clone = card.cloneNode(true);
        clone.setAttribute("aria-hidden", "true");
        homePeopleTrack.append(clone);
    });

    const setPeopleLoopSpeed = () => {
        const gap = parseFloat(getComputedStyle(homePeopleTrack).gap) || 0;
        const loopWidth = originalCards.reduce((width, card) => width + card.getBoundingClientRect().width, 0) + gap * Math.max(0, originalCards.length - 1);
        homePeopleTrack.style.setProperty("--home-people-duration", `${Math.max(25, loopWidth / 38)}s`);
    };
    setPeopleLoopSpeed();
    window.addEventListener("resize", setPeopleLoopSpeed);
}



