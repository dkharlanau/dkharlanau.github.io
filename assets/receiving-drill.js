// Enhance the same worked examples that are available without JavaScript.
(() => {
  const drill = document.querySelector('.receiving-drill');
  if (!drill) return;
  const scene = drill.querySelector('#scene');
  const count = drill.querySelector('#count');
  const answer = drill.querySelector('#action');
  const cases = [...drill.querySelectorAll('[data-scene]')];
  const status = drill.querySelector('[role="status"]');
  const next = drill.querySelector('[data-next]');
  const show = () => {
    cases.forEach((entry, index) => {
      entry.hidden = index !== scene.selectedIndex;
      entry.querySelector('details').hidden = true;
    });
    count.value = '';
    answer.value = '';
    status.replaceChildren();
    next.textContent = scene.selectedIndex === cases.length - 1 ? 'First case' : 'Next case';
  };

  scene.addEventListener('change', show);
  for (const field of [count, answer]) field.addEventListener('change', () => status.replaceChildren());
  next.addEventListener('click', () => {
    scene.selectedIndex = (scene.selectedIndex + 1) % cases.length;
    show();
    scene.focus();
  });
  drill.querySelector('[data-verify]').addEventListener('click', () => {
    if (!count.value) {
      status.textContent = 'Choose the quantity you can report first.';
      count.focus();
      return;
    }
    if (!answer.value) {
      status.textContent = 'Choose a next action first.';
      answer.focus();
      return;
    }
    const key = cases[scene.selectedIndex].querySelector('details');
    const feedback = document.createElement('p');
    const rightCount = count.value === key.dataset.count;
    const rightAction = answer.value === key.dataset.key;
    if (rightCount && rightAction) feedback.textContent = 'Both the count and the action fit the evidence.';
    else if (rightCount) feedback.textContent = 'Your count is right. Check who should act next.';
    else if (rightAction) feedback.textContent = 'Your next action is right. Check what you can report.';
    else feedback.textContent = 'Review both the quantity and the next action.';
    status.replaceChildren(feedback, ...[...key.querySelectorAll('p')].map(p => p.cloneNode(true)));
  });
  show();
  drill.querySelector('[data-controls]').hidden = false;
  drill.querySelector('[data-check]').hidden = false;
})();
