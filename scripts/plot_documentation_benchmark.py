#!/usr/bin/env python3
"""Render a descriptive figure from the checked-in documentation experiment."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
result = json.loads((ROOT / 'datasets/documentation-contracts/results.json').read_text())
modes = ['full_markdown', 'concise_markdown', 'core_markdown', 'compact_core', 'task_bundle']
labels = ['Full Markdown', 'Concise Markdown', 'Core Markdown', 'Core JSON', 'Task-aware bundle']
rows = [result['same_selected_records'][mode] for mode in modes]
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'svg.hashsalt': 'documentation-contracts-v02', 'svg.fonttype': 'none'})
fig, axes = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={'width_ratios': [1.45, 1]})
colors = ['#687588'] * 4 + ['#1254f5']
for ax, values, xmax, xlabel in [
    (axes[0], [row['median_context_units'] for row in rows], 800, 'Median serialized context tokens'),
    (axes[1], [row['complete_tasks'] for row in rows], 48, 'Tasks with every required evidence item'),
]:
    ax.barh(range(len(modes)), values, color=colors, height=.55)
    ax.invert_yaxis(); ax.set_xlim(0, xmax); ax.set_yticks(range(len(modes)))
    ax.set_xlabel(xlabel, labelpad=12)
    ax.set_axisbelow(True); ax.grid(axis='x', color='#e3e6ea', linewidth=.8)
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.tick_params(axis='both', length=0)
    for i, value in enumerate(values):
        label = f'{value:g}' if ax is axes[0] else f'{value:g}/42'
        ax.text(value + xmax * .02, i, label, va='center', fontsize=12)
axes[0].set_yticklabels(labels); axes[1].set_yticklabels([])
axes[1].set_xticks([0, 10, 20, 30, 42])
fig.suptitle('Context size and evidence completeness', x=.035, ha='left', fontsize=20, fontweight='bold')
fig.text(.035, .88, 'Same BM25 top-three records · 42 synthetic tasks · cl100k_base · No answering model evaluated', fontsize=12, color='#57606e')
fig.text(.035, .02, 'Core views omit rationale and examples. The task-aware bundle includes them for explanation tasks.', fontsize=11, color='#57606e')
fig.subplots_adjust(left=.20, right=.96, top=.80, bottom=.20, wspace=.15)
fig.savefig(ROOT / 'assets/img/research/documentation-context-tradeoff.svg', metadata={'Date': None, 'Creator': 'Documentation Contract Study; generated from results.json'})
plt.close(fig)
