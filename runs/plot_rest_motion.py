"""Chart of how still the parked driver-side blade is: results/rest_motion.png from results/rest_motion.json."""
import json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

R = json.load(open('results/rest_motion.json'))
D = {i: json.load(open(f'results/designs/{i}.json')) for i in R}
TEXT, TEXT2, GRID = '#191919', '#666666', '#e6e6e6'
SERIES = [('twin_still', '#257de0', 'still at rest (new dwell drive)'),
          ('twin_max', '#f47230', 'maximum coverage (toggle drive)'),
          ('twin_toggle', '#00b894', 'staggered strokes (toggle drive)')]
plt.rcParams.update({'font.size': 9, 'text.color': TEXT, 'axes.labelcolor': TEXT2, 'xtick.color': TEXT2, 'ytick.color': TEXT2,
                     'axes.edgecolor': '#cccccc'})
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={'width_ratios': [1.35, 1]})
win = D['twin_still']['spec']['meta']['rest_window_deg']
for ax, top, title in ((axs[0], 100.0, 'Movement up to 100 mm'), (axs[1], 2.0, 'The same, up to 2 mm')):
    ax.axvspan(win[0], win[1], color='#f2f2f2', zorder=0)
    for did, col, lab in SERIES:
        if did not in R:
            continue
        c = np.array(R[did]['nominal'][0]['curve_mm'])
        deg = np.arange(len(c)) * 360.0 / len(c)
        deg = (deg + 180.0) % 360.0 - 180.0
        o = np.argsort(deg)
        y = np.where(c[o] > top * 1.5, np.nan, c[o])              # leave the chart cleanly where the sweep starts
        ax.plot(deg[o], y, color=col, lw=1.6, solid_capstyle='round', label=lab)
    ax.set_xlim(-180, 180); ax.set_ylim(0, top)
    ax.set_xticks(range(-180, 181, 60))
    ax.grid(color=GRID, lw=0.8); ax.set_axisbelow(True)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    ax.set_xlabel('motor angle from the park angle (degrees)')
    ax.set_title(title, loc='left', fontsize=9, color=TEXT2)
axs[0].set_ylabel('driver-side blade: largest movement of\na blade end from its parked position (mm)')
axs[0].text(0.5 * (win[0] + win[1]), 96, "new drive's rest window (140°)", ha='center', va='top', fontsize=8, color=TEXT2)
# direct labels
tm = R['twin_max']['nominal'][0]['backoff_mm']; tt = R['twin_toggle']['nominal'][0]['backoff_mm']
ts = R['twin_still']['nominal'][0]['window_mm']
axs[0].annotate(f'maximum coverage: backs off {tm:.0f} mm\nand returns while the other blade crosses', xy=(-50, 70), xytext=(-176, 84), fontsize=8, color=TEXT,
                arrowprops=dict(arrowstyle='-', color=TEXT2, lw=0.6))
axs[0].annotate(f'staggered strokes: {tt:.0f} mm', xy=(-62, 10), xytext=(-176, 30), fontsize=8, color=TEXT,
                arrowprops=dict(arrowstyle='-', color=TEXT2, lw=0.6))
axs[0].annotate('still at rest: flat', xy=(60, 0.8), xytext=(20, 22), fontsize=8, color=TEXT,
                arrowprops=dict(arrowstyle='-', color=TEXT2, lw=0.6))
axs[1].annotate(f'still at rest: within {ts:.2f} mm\nfor the whole rest window', xy=(40, ts), xytext=(-170, 1.55), fontsize=8, color=TEXT,
                arrowprops=dict(arrowstyle='-', color=TEXT2, lw=0.6))
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=3, fontsize=8.5, frameon=False)
fig.suptitle('How still the parked blades are: the three upright-blade designs over one motor turn', x=0.01, ha='left', fontsize=10.5, color=TEXT)
fig.tight_layout(rect=(0, 0.06, 1, 0.95))
fig.savefig('results/rest_motion.png', dpi=110, facecolor='white')
print('wrote results/rest_motion.png')
