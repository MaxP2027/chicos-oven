// Hide the navigation only once its disclosure button is ready to use.
const toggle = document.querySelector('.nav-toggle');
const navigation = document.querySelector('#navigation');

function setNavigation(open) {
  toggle.setAttribute('aria-expanded', String(open));
}

toggle.addEventListener('click', () => setNavigation(toggle.getAttribute('aria-expanded') !== 'true'));
toggle.hidden = false;

document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
    setNavigation(false);
    toggle.focus();
  }
});

document.addEventListener('click', event => {
  if (!toggle.contains(event.target) && !navigation.contains(event.target)) setNavigation(false);
});

window.matchMedia('(min-width: 62rem)').addEventListener('change', () => setNavigation(false));

// Rotate only on request. A visitor can read a flavor name without a timer.
const showcase = document.querySelector('.showcase');
if (showcase) {
  const slides = [...showcase.querySelectorAll('.feature')];
  const caption = showcase.querySelector('.dial a');
  let current = 0;

  function changeFlavor(delta) {
    slides[current].hidden = true;
    current = (current + delta + slides.length) % slides.length;
    const slide = slides[current];
    slide.hidden = false;
    caption.textContent = slide.dataset.name;
    caption.hash = slide.dataset.flavor;
  }

  showcase.querySelectorAll('button').forEach(button => {
    button.addEventListener('click', () => changeFlavor(Number(button.dataset.step)));
    button.hidden = false;
  });
  showcase.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') changeFlavor(-1);
    if (event.key === 'ArrowRight') changeFlavor(1);
  });
}

// The thumbnail links still open the original files on older browsers.
const viewer = document.querySelector('#viewer');
if (viewer && typeof viewer.showModal === 'function') {
  const photos = [...document.querySelectorAll('.gallery a')];
  const photo = viewer.querySelector('img');
  const caption = viewer.querySelector('figcaption');
  let current = 0;

  function display(index) {
    current = (index + photos.length) % photos.length;
    const link = photos[current];
    photo.src = link.href;
    photo.alt = link.querySelector('img').alt;
    caption.textContent = photo.alt;
  }

  photos.forEach((link, index) => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      display(index);
      viewer.showModal();
    });
  });
  viewer.querySelector('[data-close]').addEventListener('click', () => viewer.close());
  viewer.querySelectorAll('[data-step]').forEach(button => {
    button.addEventListener('click', () => display(current + Number(button.dataset.step)));
  });
  viewer.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') display(current - 1);
    if (event.key === 'ArrowRight') display(current + 1);
  });
}

const heroAction = document.querySelector('.hero .button');
if (heroAction && 'IntersectionObserver' in window) {
  const quickMenu = document.querySelector('.quick');
  const observer = new IntersectionObserver(([entry]) => {
    quickMenu.hidden = entry.isIntersecting;
  });
  observer.observe(heroAction);
}
