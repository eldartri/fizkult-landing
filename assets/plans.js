const sportGroups = Array.from(document.querySelectorAll('[data-plan-sport]'));
const sportLinks = document.querySelectorAll('[data-plan-filter]');

function applyPlanFilter() {
  const target = document.getElementById(location.hash.slice(1));
  const group = target?.closest('[data-plan-sport]');
  const program = target?.closest('details.program');

  for (const section of sportGroups) {
    section.hidden = Boolean(group && section !== group);
  }
  for (const link of sportLinks) {
    const selected = link.hash === '#' + (group?.id ?? 'catalog');
    if (selected) {
      link.setAttribute('aria-current', 'true');
    } else {
      link.removeAttribute('aria-current');
    }
  }
  if (program) {
    program.open = true;
  }
  if (group) {
    target.scrollIntoView();
  }
}

window.addEventListener('hashchange', applyPlanFilter);
applyPlanFilter();
