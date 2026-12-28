const root = document.documentElement;
root.classList.add("js");

const themeToggle = document.getElementById("theme-toggle");
const menuBtn = document.getElementById("menu-btn");
const navLinks = document.getElementById("nav-links");
const copyBtn = document.getElementById("copy-email");
const copyStatus = document.getElementById("copy-status");
const yearEl = document.getElementById("year");
const moreMenu = document.querySelector(".more");
const lightbox = document.getElementById("lightbox");
const lightboxImage = document.getElementById("lightbox-image");
const lightboxCaption = document.getElementById("lightbox-caption");
const lightboxClose = document.getElementById("lightbox-close");
const lightboxPrev = document.getElementById("lightbox-prev");
const lightboxNext = document.getElementById("lightbox-next");
const lightboxFull = document.getElementById("lightbox-full");
const galleryButtons = [...document.querySelectorAll(".gallery-open")];
let lastGalleryTrigger = null;
let galleryIndex = 0;
let lastMenuTrigger = null;

function readStoredTheme() {
  try {
    return localStorage.getItem("portfolio-theme");
  } catch {
    return null;
  }
}

function writeStoredTheme(theme) {
  try {
    localStorage.setItem("portfolio-theme", theme);
  } catch {
    /* Theme still applies for this visit if storage is unavailable. */
  }
}

function preferredTheme() {
  const stored = readStoredTheme();
  if (stored === "light" || stored === "dark") return stored;
  return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function applyTheme(theme) {
  root.setAttribute("data-theme", theme);
  if (themeToggle) {
    themeToggle.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
  }
}

function closeMenu() {
  if (!navLinks || !menuBtn) return;
  navLinks.classList.remove("open");
  menuBtn.setAttribute("aria-expanded", "false");
  menuBtn.setAttribute("aria-label", "Open menu");
  if (moreMenu) moreMenu.open = false;
}

applyTheme(preferredTheme());

themeToggle?.addEventListener("click", () => {
  const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
  writeStoredTheme(next);
  applyTheme(next);
});

menuBtn?.addEventListener("click", () => {
  const open = navLinks.classList.toggle("open");
  menuBtn.setAttribute("aria-expanded", String(open));
  menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  lastMenuTrigger = menuBtn;
  if (open) navLinks.querySelector("a")?.focus();
});

navLinks?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => closeMenu());
});

document.addEventListener("click", (event) => {
  if (!navLinks?.classList.contains("open")) return;
  if (event.target.closest(".site-header")) return;
  closeMenu();
});

copyBtn?.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText("atchyut2025@gmail.com");
    copyStatus.textContent = "Email copied to clipboard.";
  } catch {
    copyStatus.textContent = "Please copy: atchyut2025@gmail.com";
  }
});

if (yearEl) yearEl.textContent = String(new Date().getFullYear());

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) entry.target.classList.add("visible");
      });
    },
    { threshold: 0.01, rootMargin: "0px 0px -8% 0px" }
  );
  document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));
  window.setTimeout(() => {
    document.querySelectorAll(".reveal").forEach((el) => el.classList.add("visible"));
  }, 1200);

  const sections = [...document.querySelectorAll("main section[id]")];
  const navAnchors = [...document.querySelectorAll(".nav-links a")];
  const sectionObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        navAnchors.forEach((anchor) => {
          const current = anchor.getAttribute("href") === `#${entry.target.id}`;
          if (current) anchor.setAttribute("aria-current", "true");
          else anchor.removeAttribute("aria-current");
        });
      });
    },
    { rootMargin: "-40% 0px -50% 0px", threshold: 0.01 }
  );
  sections.forEach((section) => sectionObserver.observe(section));
} else {
  document.querySelectorAll(".reveal").forEach((el) => el.classList.add("visible"));
}

function showGalleryItem(index) {
  if (!galleryButtons.length || !lightboxImage || !lightboxCaption) return;
  galleryIndex = (index + galleryButtons.length) % galleryButtons.length;
  const trigger = galleryButtons[galleryIndex];
  lastGalleryTrigger = trigger;
  lightboxImage.src = trigger.dataset.full;
  lightboxImage.alt = trigger.querySelector("img")?.alt || "";
  lightboxCaption.textContent = trigger.dataset.caption || "";
  if (lightboxFull) lightboxFull.href = trigger.dataset.full;
}

function openLightbox(trigger) {
  if (!lightbox) return;
  const index = galleryButtons.indexOf(trigger);
  showGalleryItem(index < 0 ? 0 : index);
  if (typeof lightbox.showModal === "function") lightbox.showModal();
  else lightbox.setAttribute("open", "");
  lightboxClose?.focus();
}

function closeLightbox() {
  if (!lightbox) return;
  if (typeof lightbox.close === "function") lightbox.close();
  else lightbox.removeAttribute("open");
  lastGalleryTrigger?.focus();
}

galleryButtons.forEach((button) => {
  button.addEventListener("click", () => openLightbox(button));
});

lightboxClose?.addEventListener("click", closeLightbox);
lightboxPrev?.addEventListener("click", () => showGalleryItem(galleryIndex - 1));
lightboxNext?.addEventListener("click", () => showGalleryItem(galleryIndex + 1));
lightbox?.addEventListener("click", (event) => {
  if (event.target === lightbox) closeLightbox();
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    if (lightbox?.open) {
      closeLightbox();
      return;
    }
    if (navLinks?.classList.contains("open")) {
      closeMenu();
      lastMenuTrigger?.focus();
    }
    if (moreMenu?.open) moreMenu.open = false;
  }
  if (!lightbox?.open) return;
  if (event.key === "ArrowRight") showGalleryItem(galleryIndex + 1);
  if (event.key === "ArrowLeft") showGalleryItem(galleryIndex - 1);
  if (event.key === "Tab") {
    const focusable = [...lightbox.querySelectorAll("button, a")];
    if (!focusable.length) return;
    const first = focusable[0];
    const last = focusable[focusable.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  }
});
