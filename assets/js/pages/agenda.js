(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const filters = $('agenda-filters');
  if (!filters) return;
  const entries = [...$('agenda-list').children];
  const normalize = text => text.toLocaleLowerCase('pt-BR').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  function today() {
    const parts = new Intl.DateTimeFormat('en-CA', {timeZone:'America/Sao_Paulo', year:'numeric', month:'2-digit', day:'2-digit'}).formatToParts(new Date());
    const values = Object.fromEntries(parts.map(p => [p.type, p.value]));
    return values.year + '-' + values.month + '-' + values.day;
  }
  function apply() {
    const query = normalize($('agenda-query').value.trim());
    const semester = $('agenda-semester').value;
    const period = $('agenda-period').value;
    const deadlines = $('agenda-deadlines').checked;
    const currentDate = today();
    let count = 0;
    for (const event of entries) {
      const past = event.dataset.end < currentDate;
      event.hidden = !(normalize(event.textContent).includes(query) &&
        (!semester || event.dataset.semester === semester) &&
        (!deadlines || event.dataset.deadline === 'true') &&
        (period === 'all' || (period === 'past' ? past : !past)));
      if (!event.hidden) count++;
    }
    $('agenda-count').textContent = count + (count === 1 ? ' compromisso' : ' compromissos');
    $('agenda-empty').hidden = count !== 0;
  }
  filters.addEventListener('input', apply);
  filters.addEventListener('change', apply);
  $('agenda-reset').addEventListener('click', () => {
    $('agenda-query').value = '';
    $('agenda-semester').value = '';
    $('agenda-period').value = 'all';
    $('agenda-deadlines').checked = false;
    apply();
  });
  if (entries.every(entry => entry.dataset.end < today())) $('agenda-period').value = 'all';
  filters.hidden = false;
  apply();
})();
