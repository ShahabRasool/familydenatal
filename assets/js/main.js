// ---------- Navigation menu ----------

const menu = document.querySelector('[data-menu]');
const menuGroups = [...menu.querySelectorAll('[data-menu-group]')];
const isMobile = matchMedia('(max-width: 960px)');

function closeGroups(except) {
  for (const group of menuGroups) {
    if (group !== except) group.open = false;
  }
}

// On desktop the menu is always open; on mobile it starts closed.
function resetMenu() {
  closeGroups();
  menu.open = !isMobile.matches;
}

function dismissMenu() {
  closeGroups();
  if (isMobile.matches) menu.open = false;
}

resetMenu();
isMobile.addEventListener('change', resetMenu);

for (const group of menuGroups) {
  group.addEventListener('toggle', () => {
    if (group.open) closeGroups(group);
  });
}

document.addEventListener('click', event => {
  if (!menu.contains(event.target)) dismissMenu();
});

menu.addEventListener('focusout', event => {
  if (event.relatedTarget && !menu.contains(event.relatedTarget)) dismissMenu();
});

document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;

  const openGroup = menuGroups.find(group => group.open);
  if (openGroup) {
    openGroup.open = false;
    openGroup.querySelector('summary').focus();
  } else if (isMobile.matches && menu.open) {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});

// ---------- Scroll animations ----------
// Elements with data-reveal (and the children of data-reveal-children) wait
// until they scroll into view. Their "shown:" classes then play once.

const allowsMotion = matchMedia('(prefers-reduced-motion: no-preference)').matches;

if (allowsMotion && 'IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const { isIntersecting, target } of entries) {
      if (!isIntersecting) continue;
      target.dataset.reveal = 'shown';
      observer.unobserve(target);
    }
  }, { rootMargin: '0px 0px -8% 0px' });

  for (const element of document.querySelectorAll('[data-reveal], [data-reveal-children] > *')) {
    element.dataset.reveal = 'waiting';
    observer.observe(element);
  }

  // The bottom of the page can sit inside the 8% margin, so reveal what is left there.
  addEventListener('scroll', () => {
    const atBottom = innerHeight + scrollY >= document.documentElement.scrollHeight - 4;
    if (!atBottom) return;
    for (const element of document.querySelectorAll('[data-reveal="waiting"]')) {
      if (element.getBoundingClientRect().bottom > 0) element.dataset.reveal = 'shown';
    }
  }, { passive: true });
}
