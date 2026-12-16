const themeButton = document.querySelector('#theme');
const dark = window.matchMedia?.('(prefers-color-scheme: dark)');
let themeChoice;

try {
  themeChoice = localStorage.getItem('otaviohg-theme');
} catch {
  themeChoice = null;
}

function applyTheme(value) {
  const theme = value === 'dark' || value === 'light' ? value : null;
  if (theme) document.documentElement.dataset.theme = theme;
  else delete document.documentElement.dataset.theme;
  themeButton.setAttribute('aria-pressed', String(theme === 'light' || (!theme && !(dark?.matches ?? true))));
}

themeButton.hidden = false;
applyTheme(themeChoice);
themeButton.addEventListener('click', () => {
  themeChoice = themeButton.getAttribute('aria-pressed') === 'true' ? 'dark' : 'light';
  applyTheme(themeChoice);
  try {
    localStorage.setItem('otaviohg-theme', themeChoice);
  } catch {
    // The theme still works for this page when storage is unavailable.
  }
});
dark?.addEventListener('change', () => {
  if (!themeChoice) applyTheme(null);
});

const filters = document.querySelector('#filters');
if (filters) {
  const skill = document.querySelector('#skill');
  const query = document.querySelector('#query');
  const cards = [...document.querySelectorAll('.card[data-skills]')];
  const results = document.querySelector('#results');
  const empty = document.querySelector('#empty');
  const fold = (value) => value.normalize('NFD').replace(/\p{Diacritic}/gu, '').toLowerCase().trim();
  const indexedCards = cards.map((card) => ({
    card,
    skills: new Set(card.dataset.skills.split(' ')),
    text: fold(card.dataset.search),
  }));

  function render() {
    const words = fold(query.value).split(/\s+/);
    let count = 0;
    for (const item of indexedCards) {
      const hasSkill = skill.value === 'all' || item.skills.has(skill.value);
      const matches = hasSkill && words.every((word) => item.text.includes(word));
      item.card.hidden = !matches;
      if (matches) count += 1;
    }
    empty.hidden = count !== 0;
    results.textContent = `${count} ${count === 1 ? results.dataset.one : results.dataset.many}.`;
  }

  filters.hidden = false;
  skill.addEventListener('change', render);
  query.addEventListener('input', render);
  filters.addEventListener('submit', (event) => event.preventDefault());
  filters.addEventListener('reset', () => queueMicrotask(render));
  render();
}
