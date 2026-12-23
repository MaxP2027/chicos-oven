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

window.matchMedia('(min-width: 55rem)').addEventListener('change', () => setNavigation(false));
