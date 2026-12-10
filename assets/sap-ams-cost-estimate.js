(() => {
  const form = document.getElementById('ams-cost-inputs');
  const results = document.getElementById('ams-cost-results');
  if (!form || !results) return;

  const money = new Intl.NumberFormat('en-US', {style: 'currency', currency: 'USD'});
  const whole = new Intl.NumberFormat('en-US');
  // The inputs allow hundredths of a minute, a dollar, and a percent.
  // Keep fractional cents exact until display or the break-even ceiling.
  const unitsPerCent = 60n * 100n * 10000n;
  const formatCost = (cost, requestCount = 1n) => {
    const divisor = unitsPerCent * requestCount;
    const cents = (cost + divisor / 2n) / divisor;
    const fraction = (cents % 100n).toString().padStart(2, '0');
    return money.formatToParts(cents / 100n)
      .map(part => part.type === 'fraction' ? fraction : part.value)
      .join('');
  };
  const set = (key, value) => {
    results.querySelector('[data-cost-result="' + key + '"]').textContent = value;
  };

  const calculate = () => {
    if (!form.reportValidity()) return;

    const read = name => form.elements.namedItem(name).valueAsNumber;
    const hundredths = name => BigInt(Math.round(read(name) * 100));
    const years = BigInt(form.elements.namedItem('years').value);
    const requestCount = BigInt(read('volume')) * years;
    const hourly = hundredths('hourly');
    const fixed = (hundredths('setup') + years * hundredths('annual')) * unitsPerCent;
    const manualUnit = hundredths('manualMinutes') * hourly * 10000n;
    const exceptionUnit = hundredths('exceptionRate') * hundredths('exceptionMinutes') * hourly;
    const variableUnit = hundredths('usageUnit') * unitsPerCent + exceptionUnit;
    const manualTotal = requestCount * manualUnit;
    const automatedTotal = fixed + requestCount * variableUnit;
    const delta = manualTotal - automatedTotal;
    const absoluteDifference = delta < 0n ? -delta : delta;
    const marginPerAnnualRequest = years * (manualUnit - variableUnit);

    set('period', years === 1n ? '1 year' : years + ' years');
    set('manual', formatCost(manualTotal) + ' total · ' + formatCost(manualUnit) + ' per request');
    set('automated', formatCost(automatedTotal) + ' total · ' + formatCost(automatedTotal, requestCount) + ' per request');
    if (delta === 0n) {
      set('difference', 'Equal cost');
    } else {
      const direction = delta < 0n ? ' higher with automation' : ' lower with automation';
      const amount = absoluteDifference * 2n < unitsPerCent ? 'Less than $0.01' : formatCost(absoluteDifference);
      set('difference', amount + direction);
    }
    if (marginPerAnnualRequest > 0n) {
      const threshold = (fixed + marginPerAnnualRequest - 1n) / marginPerAnnualRequest;
      set('breakEven', threshold > 1n ? whole.format(threshold) + ' requests per year' : '1 request per year');
    } else if (marginPerAnnualRequest === 0n && fixed === 0n) {
      set('breakEven', 'Equal cost at every volume');
    } else {
      set('breakEven', 'No break-even at these per-request costs');
    }
    const reviewMinutes = read('exceptionMinutes');
    const labor = read('hourly');
    const requestCountNumber = read('volume') * Number(years);
    if (reviewMinutes > 0 && labor > 0) {
      const manualCost = read('manualMinutes') * labor / 60;
      const fixedCostPerRequest = (read('setup') + Number(years) * read('annual')) / requestCountNumber;
      const threshold = 100 * (manualCost - read('usageUnit') - fixedCostPerRequest) / (reviewMinutes * labor / 60);
      if (threshold < 0) set('exceptionThreshold', 'Automation costs more even with no exception review');
      else if (threshold > 100) set('exceptionThreshold', 'Automation remains cheaper at all review rates from 0% to 100%');
      else set('exceptionThreshold', threshold.toFixed(2) + '% of requests, with these assumptions');
    } else {
      set('exceptionThreshold', 'No threshold: exception review has no labor cost in these inputs');
    }
  };
  form.addEventListener('submit', event => {
    event.preventDefault();
    calculate();
  });
  const loadQueueExample = () => {
    const example = {years: 1, volume: 2400, manualMinutes: 6, hourly: 60,
      setup: 4500, annual: 1800, usageUnit: 0.25, exceptionRate: 25, exceptionMinutes: 8};
    for (const [name, value] of Object.entries(example)) form.elements.namedItem(name).value = value;
    calculate();
  };
  form.querySelector('[data-load-queue-example]').addEventListener('click', loadQueueExample);
  form.querySelector('[data-download-estimate]').addEventListener('click', () => {
    if (!form.reportValidity()) return;
    calculate();
    const labels = {
      years: 'Years', volume: 'Requests per year', manualMinutes: 'Manual minutes per request',
      hourly: 'Labor cost per hour (USD)', setup: 'Setup and rollout (USD)',
      annual: 'Annual platform and support (USD)', usageUnit: 'Usage cost per request (USD)',
      exceptionRate: 'Requests needing review (%)', exceptionMinutes: 'Minutes per review'
    };
    const assumptions = Object.entries(labels).map(([name, label]) => `- ${label}: ${form.elements.namedItem(name).value}`);
    const outcome = ['period', 'manual', 'automated', 'difference', 'breakEven', 'exceptionThreshold']
      .map(key => `- ${key}: ${results.querySelector('[data-cost-result="' + key + '"]').textContent}`);
    const text = ['# SAP support automation estimate', '', 'Illustrative model. Validate costs and assumptions for your own workflow.',
      '', '## Assumptions', ...assumptions, '', '## Result', ...outcome,
      '', 'The model assumes constant annual volume and rates with no discounting. Released time is not automatically a cash saving.',
      '', 'Source: https://dkharlanau.github.io/atlas/concepts/sap-ams-cost-reduction-framework/#first-year-cost', ''].join('\n');
    const url = URL.createObjectURL(new Blob([text], {type: 'text/markdown;charset=utf-8'}));
    const link = document.createElement('a'); link.href = url; link.download = 'sap-automation-estimate.md'; link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  });
  if (location.hash === '#queue-example') loadQueueExample();

  form.hidden = false;
})();
