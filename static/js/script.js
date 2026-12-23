const $ = id => document.getElementById(id);
const mine = {REAL: 0, FAKE: 0};

function bars(id, values) {
  const max = Math.max(1, ...Object.values(values));
  $(id).innerHTML = Object.entries(values).map(([k, v]) =>
    `<div class="bar"><span>${k}</span><div class="track"><div class="fill" style="width:${100 * v / max}%"></div></div><span>${v}</span></div>`
  ).join('');
}
bars('f1', STATS.f1);
bars('classes', STATS.classes);
bars('confidence', STATS.confidence);
bars('summary', mine);

$('btn').onclick = async () => {
  const text = $('news').value.trim();
  if (!text) { $('explain').textContent = 'Please enter some text.'; return; }
  $('explain').textContent = 'Analyzing...';
  try {
    const res = await fetch('predict', {method: 'POST',
      headers: {'Content-Type': 'application/json'}, body: JSON.stringify({text})});
    const d = await res.json();
    if (d.error) {
      $('label').textContent = 'Prediction: -';
      $('explain').textContent = d.error;
      $('words').innerHTML = ''; $('conf').textContent = '-';
      $('donut').style.background = '#e2e8f0';
      return;
    }
    $('label').textContent = 'Prediction: ' + d.label;
    $('conf').textContent = d.confidence + '%';
    $('donut').style.background = `conic-gradient(#2f6fdb ${d.confidence}%, #e2e8f0 0)`;
    $('explain').textContent = `Model confidence ${d.confidence}% (not the probability that the news is true). `
      + (d.words.length ? 'Words that pushed the model towards this result:' : 'No single word changed the result much.')
      + (d.count < 30 ? ' Short input, so treat this result with extra caution.' : '');
    $('words').innerHTML = d.words.map(w => `<li>${w[0]} (${w[1]} points)</li>`).join('');
    mine[d.label]++; bars('summary', mine);
  } catch (e) {
    $('explain').textContent = 'Could not reach the server.';
  }
};
