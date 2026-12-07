from pathlib import Path
import csv
import matplotlib.pyplot as plt
base = Path(__file__).resolve().parents[1]
with (base/'data/scenarios.csv').open() as f:
    rows = list(csv.DictReader(f))
fig, ax = plt.subplots(figsize=(8, 4.6))
bars = ax.bar([r['scenario'] for r in rows], [float(r['wacc_percent']) for r in rows])
ax.bar_label(bars, fmt='%.2f%%')
ax.set_ylim(0, 10)
ax.set_ylabel('Nominal EUR WACC (%)')
ax.set_title('Mayr-Melnhof | Reported scenarios')
(base/'figures').mkdir(exist_ok=True)
fig.tight_layout()
fig.savefig(base/'figures/wacc_scenarios.png', dpi=180)
plt.close(fig)
