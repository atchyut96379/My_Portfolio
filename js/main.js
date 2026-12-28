const root = document.documentElement;
const themeToggle = document.getElementById("theme-toggle");
const menuBtn = document.getElementById("menu-btn");
const navLinks = document.getElementById("nav-links");
const copyBtn = document.getElementById("copy-email");
const copyStatus = document.getElementById("copy-status");
const yearEl = document.getElementById("year");

function preferredTheme() {
  const stored = localStorage.getItem("portfolio-theme");
  if (stored === "light" || stored === "dark") return stored;
  return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function applyTheme(theme) {
  root.setAttribute("data-theme", theme);
  if (themeToggle) {
    themeToggle.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
    themeToggle.textContent = theme === "dark" ? "Light" : "Dark";
  }
}

applyTheme(preferredTheme());

themeToggle?.addEventListener("click", () => {
  const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
  localStorage.setItem("portfolio-theme", next);
  applyTheme(next);
});

menuBtn?.addEventListener("click", () => {
  const open = navLinks.classList.toggle("open");
  menuBtn.setAttribute("aria-expanded", String(open));
});

navLinks?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    navLinks.classList.remove("open");
    menuBtn?.setAttribute("aria-expanded", "false");
  });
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

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) entry.target.classList.add("visible");
    });
  },
  { threshold: 0.12 }
);

document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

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
