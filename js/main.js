const root = document.documentElement;
const theme = document.querySelector('#theme-toggle');
const menu = document.querySelector('#menu-btn');
const nav = document.querySelector('#nav-links');

function updateTheme() {
  const dark = root.dataset.theme === 'dark';
  theme.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
  document.querySelector('meta[name=theme-color]').content = dark ? '#070e1d' : '#f7faff';
}
updateTheme();
theme.onclick = () => {
  root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('portfolio-theme', root.dataset.theme); } catch {}
  updateTheme();
};

function showMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  menu.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  nav.classList.toggle('open', open);
  if (open) nav.querySelector('a').focus();
}
menu.onclick = () => showMenu(!nav.classList.contains('open'));
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) showMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    showMenu(false);
    menu.focus();
  }
});

const links = [...nav.querySelectorAll('a')];
const sections = [...document.querySelectorAll('main > section')];
function highlight() {
  const active = sections.filter(section => section.getBoundingClientRect().top <= 160).pop();
  links.forEach(link => {
    if (link.hash === '#' + active?.id) link.setAttribute('aria-current', 'true');
    else link.removeAttribute('aria-current');
  });
}
window.addEventListener('scroll', highlight, { passive:true });
highlight();

const stages = document.querySelectorAll('.flow button');
for (const stage of stages) {
  stage.onclick = () => {
    stages.forEach(button => button.setAttribute('aria-pressed', String(stage === button)));
    document.querySelector('#stage').textContent = stage.dataset.note;
  };
}
const file = document.querySelector('#file');
file.onchange = () => {
  document.querySelector('#result').textContent = file.selectedIndex ?
    'Fail → ORDERS_FILE_NOT_FOUND' : 'CopyOrdersToParquet → Parquet';
};
document.querySelector('#copy-email').onclick = async () => {
  const status = document.querySelector('#copy-status');
  const email = document.querySelector('#contact [href^="mailto:"]').href.slice(7);
  try {
    await navigator.clipboard.writeText(email);
    status.textContent = 'Email copied';
  } catch {
    status.textContent = 'Select and copy ' + email;
  }
};
document.querySelector('#year').textContent = new Date().getFullYear();
