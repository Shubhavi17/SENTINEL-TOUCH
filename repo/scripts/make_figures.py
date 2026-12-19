"""Regenerates every diagram and result chart in docs/figures (results charts use the numbers REPORTED in the paper)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse, Circle, Rectangle, Polygon
import os
os.makedirs('docs/figures', exist_ok=True)
NAVY, TEAL, BLUE, AMB, RED = '#0F2A43', '#1B998B', '#2E6F9E', '#F4A259', '#D1495B'
TEAL_T, BLUE_T, AMB_T, RED_T, GREY_T = '#D4EFEA', '#D6E6F2', '#FDEBD3', '#F8D7DC', '#E3E9EF'

def fig_ax(w, h):
    fig = plt.figure(figsize=(w, h), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis('off')
    return fig, ax
def box(ax, x, y, w, h, t, fc=TEAL_T, ec=TEAL, fs=9, b=False, ls='-', tc=NAVY, lw=1.4):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=0.08', fc=fc, ec=ec, lw=lw, ls=ls))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=fs, fontweight='bold' if b else 'normal', color=tc, linespacing=1.15)
def arr(ax, x1, y1, x2, y2, ls='-', c=NAVY, st='-|>', lw=1.3):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=st, mutation_scale=11, lw=lw, color=c, ls=ls, shrinkA=0, shrinkB=0))
def ln(ax, x1, y1, x2, y2, c=NAVY, lw=1.2, ls='-'):
    ax.plot([x1, x2], [y1, y2], c=c, lw=lw, ls=ls, solid_capstyle='butt')
def txt(ax, x, y, t, fs=8.5, ha='center', va='center', c=NAVY, b=False, i=False):
    ax.text(x, y, t, ha=ha, va=va, fontsize=fs, color=c, fontweight='bold' if b else 'normal', style='italic' if i else 'normal', linespacing=1.15)
def save(fig, n): fig.savefig('docs/figures/' + n + '.png', dpi=200, facecolor='white'); plt.close(fig)

# ---- architecture
fig, ax = fig_ax(8, 5.3)
cols = [0.15, 2.15, 4.15, 6.15]; W = 1.7
for x, h in zip(cols, ['Sensing layer', 'Processing', 'Decision', 'Communication\n& output']): txt(ax, x + W / 2, 5.0, h, 10, b=True)
sens = [('Capacitive touch\nsensor', BLUE, 'white', '-', 4.1), ('IMU\n(accel + gyro)', BLUE, 'white', '-', 3.35), ('EDA/GSR\n(optional)', AMB_T, NAVY, '--', 2.6), ('HRV\n(optional)', AMB_T, NAVY, '--', 1.85), ('GPS\n(optional)', AMB_T, NAVY, '--', 1.1)]
for t, fc, tc, ls, y in sens:
    box(ax, cols[0], y, W, 0.6, t, fc=fc, ec=AMB if ls == '--' else BLUE, tc=tc, ls=ls, fs=8.5, b=(ls == '-'))
    ln(ax, cols[0] + W, y + 0.3, 1.98, y + 0.3, lw=1)
ln(ax, 1.98, 1.4, 1.98, 4.4, lw=1); arr(ax, 1.98, 4.4, 2.15, 4.4)
box(ax, cols[1], 4.0, W, 0.8, 'Quality checks &\ntimestamping'); box(ax, cols[1], 2.9, W, 0.7, 'Feature\nextraction'); box(ax, cols[1], 1.8, W, 0.7, 'Windowed\nstatistics')
arr(ax, 3.0, 4.0, 3.0, 3.6); arr(ax, 3.0, 2.9, 3.0, 2.5)
box(ax, cols[2], 4.0, W, 0.8, 'Boolean fusion\n(AND / OR)\n[evaluated]', fc=BLUE_T, ec=BLUE, lw=1.8)
box(ax, cols[2], 2.9, W, 0.8, 'Quality-aware\nweighted fusion\n[proposed only]', fc=RED_T, ec=RED, ls='--', lw=1.8)
box(ax, cols[2], 1.8, W, 0.7, 'Event\nde-duplication')
arr(ax, 3.85, 4.4, 4.15, 4.4); arr(ax, 3.85, 3.25, 4.15, 3.3, ls='--'); arr(ax, 3.85, 2.15, 4.15, 2.15)
box(ax, cols[3], 4.0, W, 0.8, 'IoT gateway &\ncloud notification', fc=GREY_T, ec='#7A8CA0'); box(ax, cols[3], 1.8, W, 0.7, 'Caregiver\nalert review', fc=AMB, ec=AMB, b=True)
arr(ax, 5.85, 4.4, 6.15, 4.4); arr(ax, 5.85, 2.15, 6.15, 2.15); arr(ax, 7.0, 4.0, 7.0, 2.5)
for i, (t, fc, ec, ls) in enumerate([('Core sensor', BLUE, BLUE, '-'), ('Optional (unverified)', AMB_T, AMB, '--'), ('Evaluated', BLUE_T, BLUE, '-'), ('Proposed only', RED_T, RED, '--')]):
    x = 0.15 + i * 2.0; ax.add_patch(Rectangle((x, 0.35), 0.3, 0.2, fc=fc, ec=ec, ls=ls, lw=1.2)); txt(ax, x + 0.38, 0.45, t, 8, ha='left')
save(fig, 'arch')

# ---- flow
fig, ax = fig_ax(9, 4.3)
cx = [0.1, 1.95, 3.8, 5.65]; bw = 1.55
for row, (name, y) in enumerate([('Touch\nsensor', 3.0), ('IMU\nsensor', 1.5)]):
    labs = [name, 'Quality\ngate', 'Feature\nextraction', 'Touch detector\nd ≥ 2.0 s, s ≥ 0.45' if row == 0 else 'Motion detector\nm ≥ 1.9 g']
    for i, t in enumerate(labs):
        box(ax, cx[i], y, bw, 0.9, t, fc=BLUE if i == 0 else (BLUE_T if i == 3 else TEAL_T), ec=BLUE if i in (0, 3) else TEAL, tc='white' if i == 0 else NAVY, b=(i == 0), fs=9)
        if i < 3: arr(ax, cx[i] + bw, y + 0.45, cx[i + 1], y + 0.45)
box(ax, 7.5, 2.05, 1.4, 0.9, 'AND / OR\nfusion', fc=BLUE_T, ec=BLUE, b=True, lw=1.8)
arr(ax, 7.2, 3.45, 7.5, 2.75); arr(ax, 7.2, 1.95, 7.5, 2.25)
box(ax, 7.5, 0.95, 1.4, 0.65, 'Event\nde-duplication'); box(ax, 7.5, 0.05, 1.4, 0.6, 'Alert\ncandidate', fc=AMB, ec=AMB, b=True)
arr(ax, 8.2, 2.05, 8.2, 1.6); arr(ax, 8.2, 0.95, 8.2, 0.65)
txt(ax, 3.4, 0.55, 'Thresholds τd = 2.0 s, τs = 0.45, τm = 1.9 g-equivalent are illustrative.\nLabels are assigned by scenario, not by the detectors.', 8.5, i=True)
save(fig, 'flow')

# ---- use case
fig, ax = fig_ax(6.5, 7.7)
ax.add_patch(Rectangle((1.5, 0.3), 3.5, 6.85, fc='white', ec='#7A8CA0', lw=1.5)); txt(ax, 3.25, 7.4, 'Sentinel-Touch system', 10, b=True)
ucs = ['Wear the smart textile', 'Generate touch signal', 'Generate motion signal', 'Trigger alert candidate', 'Receive alert', 'Review alert and sensor status', 'Acknowledge alert', 'Manage consent and settings']
ys = [6.75 - 0.85 * i for i in range(8)]
for t, y in zip(ucs, ys):
    ax.add_patch(Ellipse((3.25, y), 3.1, 0.62, fc=TEAL_T, ec=TEAL, lw=1.3)); txt(ax, 3.25, y, t, 8.5)
def actor(x, y, label):
    ax.add_patch(Circle((x, y + 0.5), 0.17, fc='white', ec=NAVY, lw=1.4)); ln(ax, x, y + 0.33, x, y - 0.15, lw=1.4); ln(ax, x - 0.3, y + 0.15, x + 0.3, y + 0.15, lw=1.4)
    ln(ax, x, y - 0.15, x - 0.25, y - 0.6, lw=1.4); ln(ax, x, y - 0.15, x + 0.25, y - 0.6, lw=1.4); txt(ax, x, y - 0.95, label, 9, b=True)
actor(0.65, 5.0, '«actor»\nChild (wearer)'); actor(5.85, 2.55, '«actor»\nCaregiver')
for y in ys[:4]: ln(ax, 0.9, 5.0, 1.7, y, lw=1)
for y in ys[4:]: ln(ax, 5.6, 2.55, 4.8, y, lw=1)
save(fig, 'usecase')

# ---- class diagram
fig, ax = fig_ax(8, 5.6)
def cls(x, y, name, attrs, ops, w=2.3):
    h1, h2, h3 = 0.4, 0.2 + 0.25 * len(attrs), 0.2 + 0.25 * len(ops); H = h1 + h2 + h3
    ax.add_patch(Rectangle((x, y), w, H, fc='white', ec=TEAL, lw=1.5))
    ax.add_patch(Rectangle((x, y + H - h1), w, h1, fc=TEAL, ec=TEAL)); txt(ax, x + w / 2, y + H - h1 / 2, name, 9.5, c='white', b=True)
    ln(ax, x, y + h3, x + w, y + h3, c=TEAL, lw=1.2)
    for i, a in enumerate(attrs): txt(ax, x + 0.12, y + H - h1 - 0.22 - 0.25 * i, a, 8.5, ha='left')
    for i, o in enumerate(ops): txt(ax, x + 0.12, y + h3 - 0.22 - 0.25 * i, o, 8.5, ha='left')
    return H
cxs = [0.2, 2.85, 5.5]
cls(cxs[0], 3.6, 'Sensor', ['+ channel', '+ status'], ['+ read()', '+ checkQuality()'])
cls(cxs[1], 3.6, 'Observation', ['+ timestamp', '+ features'], ['+ extractFeatures()'])
cls(cxs[2], 3.6, 'Detector', ['+ threshold'], ['+ evaluate()'])
cls(cxs[2], 0.9, 'FusionEngine', ['+ rule: AND / OR'], ['+ decide()'])
cls(cxs[1], 0.9, 'AlertEvent', ['+ eventId', '+ decision'], ['+ deduplicate()'])
cls(cxs[0], 0.9, 'CaregiverNotifier', ['+ retryCount'], ['+ send()'])
arr(ax, 2.5, 4.6, 2.85, 4.6); arr(ax, 5.15, 4.6, 5.5, 4.6); arr(ax, 6.65, 3.6, 6.65, 2.4); arr(ax, 5.5, 1.7, 5.15, 1.7); arr(ax, 2.85, 1.7, 2.5, 1.7)
txt(ax, 4.0, 0.35, '+ public     – private     # protected        arrows show the direction of data flow', 8.5, i=True)
save(fig, 'class')

# ---- sequence
fig, ax = fig_ax(9, 5.4)
px = [1.0, 2.8, 4.6, 6.4, 8.1]; names = ['Sensors', 'Processor', 'Fusion engine', 'Cloud gateway', 'Caregiver']
for x, n in zip(px, names): box(ax, x - 0.7, 4.7, 1.4, 0.5, n, fc=BLUE, ec=BLUE, tc='white', b=True, fs=9); ln(ax, x, 4.7, x, 0.4, c='#7A8CA0', lw=1, ls='--')
msgs = ['1. Raw readings', '2. Valid features', '3. Alert candidate', '4. Notification']
for i, m in enumerate(msgs):
    y = 4.1 - 0.8 * i; arr(ax, px[i] + 0.04, y, px[i + 1] - 0.04, y); txt(ax, (px[i] + px[i + 1]) / 2, y + 0.2, m, 8.5)
arr(ax, px[4] - 0.04, 0.9, px[3] + 0.04, 0.9, ls='--'); txt(ax, (px[3] + px[4]) / 2, 1.1, '5. Acknowledgement', 8.5)
save(fig, 'seq')

# ---- ER diagram
fig, ax = fig_ax(10, 7.5)
def ent(x, top, name, attrs, w=2.4):
    h = 0.5 + 0.25 * len(attrs); y = top - h
    ax.add_patch(Rectangle((x, y), w, h, fc='white', ec=NAVY, lw=1.5)); ax.add_patch(Rectangle((x, top - 0.42), w, 0.42, fc=TEAL_T, ec=NAVY, lw=1.5)); txt(ax, x + w / 2, top - 0.21, name, 10.5, b=True)
    for i, a_ in enumerate(attrs): txt(ax, x + 0.1, top - 0.66 - 0.25 * i, a_, 9.5, ha='left')
    return y
def dia(x, y, t, w=1.1, h=0.7):
    ax.add_patch(Polygon([(x - w / 2, y), (x, y + h / 2), (x + w / 2, y), (x, y - h / 2)], fc=AMB_T, ec=AMB, lw=1.4, zorder=3))
    ax.text(x, y, t, ha='center', va='center', fontsize=8.5, color=NAVY, zorder=4)
X = [0.2, 3.8, 7.4]
b_child = ent(X[0], 7.3, 'CHILD', ['session_id (PK)', 'consent_status'])
b_dev = ent(X[1], 7.3, 'WEARABLE_DEVICE', ['device_id (PK)', 'session_id (FK)', 'status'])
b_read = ent(X[2], 7.3, 'SENSOR_READING', ['reading_id (PK)', 'device_id (FK)', 'timestamp', 'channel', 'value', 'quality_flag'])
b_care = ent(X[0], 4.4, 'CAREGIVER', ['caregiver_id (PK)', 'contact_details'])
b_alert = ent(X[2], 4.4, 'ALERT_EVENT', ['event_id (PK)', 'reading_id (FK)', 'score', 'decision', 'status'])
b_cons = ent(X[0], 2.0, 'CONSENT_SETTINGS', ['setting_id (PK)', 'caregiver_id (FK)', 'location_consent', 'thresholds'])
ln(ax, 2.6, 6.8, 3.8, 6.8); dia(3.2, 6.8, 'wears'); txt(ax, 2.72, 7.0, '1', 9.5); txt(ax, 3.68, 7.0, '1', 9.5)
ln(ax, 6.2, 6.8, 7.4, 6.8); dia(6.8, 6.8, 'generates'); txt(ax, 6.32, 7.0, '1', 9.5); txt(ax, 7.28, 7.0, 'N', 9.5)
mid = (b_read + 4.4) / 2; ln(ax, 8.6, b_read, 8.6, 4.4, lw=1.2); dia(8.6, mid, 'triggers'); txt(ax, 8.85, b_read - 0.18, '1', 9.5); txt(ax, 8.85, 4.58, 'N', 9.5)
mid2 = (b_child + 4.4) / 2; ln(ax, 1.4, b_child, 1.4, 4.4, lw=1.2); dia(1.4, mid2, 'monitors'); txt(ax, 1.65, b_child - 0.18, '1', 9.5); txt(ax, 1.65, 4.58, 'N', 9.5)
ln(ax, 2.6, 3.8, 7.4, 3.8); dia(5.0, 3.8, 'notifies'); txt(ax, 2.8, 4.0, '1', 9.5); txt(ax, 7.2, 4.0, 'N', 9.5)
mid3 = (b_care + 2.0) / 2; ln(ax, 1.4, b_care, 1.4, 2.0, lw=1.2); dia(1.4, mid3, 'manages'); txt(ax, 1.65, b_care - 0.18, '1', 9.5); txt(ax, 1.65, 2.18, 'N', 9.5)
txt(ax, 6.4, 1.2, 'PK = primary key, FK = foreign key.\nChild identified only by a pseudonymous session ID.\nConceptual model: the present project evaluates synthetic\nrecords and stores no real child data.', 9.5, i=True)
save(fig, 'er')

# ---- DFD 0
fig, ax = fig_ax(8, 3.0)
box(ax, 0.2, 1.0, 1.7, 1.0, 'Child wearer\n(textile sensors)', fc=GREY_T, ec=NAVY, fs=9, b=True)
ax.add_patch(Circle((4.0, 1.5), 1.05, fc=TEAL_T, ec=TEAL, lw=1.6)); txt(ax, 4.0, 1.5, '0\nSentinel-Touch\nsystem', 9.5, b=True)
box(ax, 6.1, 1.0, 1.7, 1.0, 'Caregiver', fc=GREY_T, ec=NAVY, fs=9, b=True)
arr(ax, 1.9, 1.75, 2.97, 1.75); txt(ax, 2.43, 2.0, 'touch & motion\nsignals', 8)
arr(ax, 5.03, 1.75, 6.1, 1.75); txt(ax, 5.57, 2.0, 'alert\nnotification', 8)
arr(ax, 6.1, 1.25, 5.03, 1.25); txt(ax, 5.57, 0.8, 'acknowledgement,\nconsent & settings', 8)
save(fig, 'dfd0')

# ---- DFD 1
fig, ax = fig_ax(8, 5.3)
def proc(x, y, t): ax.add_patch(Circle((x, y), 0.85, fc=TEAL_T, ec=TEAL, lw=1.6)); txt(ax, x, y, t, 8.5, b=True)
box(ax, 0.2, 3.65, 1.5, 1.0, 'Child wearer\n(sensors)', fc=GREY_T, ec=NAVY, fs=9, b=True)
proc(3.4, 4.15, '1.0 Acquire &\nquality check'); proc(6.2, 4.15, '2.0 Extract\nfeatures'); proc(6.2, 1.9, '3.0 Apply\ndecision rule'); proc(3.4, 1.9, '4.0 De-duplicate\n& notify')
box(ax, 0.2, 1.4, 1.5, 1.0, 'Caregiver', fc=GREY_T, ec=NAVY, fs=9, b=True)
arr(ax, 1.7, 4.15, 2.55, 4.15); txt(ax, 2.12, 4.4, 'raw readings', 7.5)
arr(ax, 4.25, 4.15, 5.35, 4.15); txt(ax, 4.8, 4.4, 'valid data', 7.5)
arr(ax, 6.2, 3.3, 6.2, 2.75); txt(ax, 6.95, 3.0, 'features', 7.5)
arr(ax, 5.35, 1.9, 4.25, 1.9); txt(ax, 4.8, 2.15, 'alert candidate', 7.5)
arr(ax, 2.55, 1.9, 1.7, 1.9); txt(ax, 2.12, 2.15, 'notification', 7.5)
arr(ax, 1.7, 1.6, 2.55, 1.6); txt(ax, 2.12, 1.3, 'acknowledgement', 7.5)
ln(ax, 2.4, 0.55, 4.4, 0.55); ln(ax, 2.4, 0.1, 4.4, 0.1); txt(ax, 3.4, 0.33, 'D1  Event log', 8.5)
arr(ax, 3.4, 1.05, 3.4, 0.57, st='<|-|>')
save(fig, 'dfd1')

# ---- results charts
M = ['Touch-only', 'Motion-only', 'AND fusion', 'OR fusion']
import numpy as np
fig, ax = plt.subplots(figsize=(6.5, 3.7), dpi=200)
x = np.arange(4); w = 0.26
for k, (nm, vals, col) in enumerate([('Precision', [52.01, 54.51, 98.33, 40.93], BLUE), ('Recall', [73.48, 77.13, 59.72, 90.89], AMB), ('F1-score', [60.91, 63.87, 74.31, 56.44], TEAL)]):
    bars = ax.bar(x + (k - 1) * w, vals, w, label=nm, color=col)
    for b_, v in zip(bars, vals): ax.text(b_.get_x() + b_.get_width() / 2, v + 1.5, f'{v:.1f}', ha='center', fontsize=7.5)
ax.set_xticks(x); ax.set_xticklabels(M); ax.set_ylim(0, 115); ax.set_ylabel('Score (%)'); ax.legend(ncol=3, loc='upper left', frameon=False, fontsize=8)
ax.spines[['top', 'right']].set_visible(False); ax.set_title('Precision, recall and F1-score (synthetic data, N = 2,400)', fontsize=10)
fig.tight_layout(); fig.savefig('docs/figures/prf.png', facecolor='white'); plt.close(fig)

fig, ax = plt.subplots(figsize=(6.5, 3.3), dpi=200)
for k, (nm, vals, col) in enumerate([('False positives', [335, 318, 5, 648], RED), ('False negatives', [131, 113, 199, 45], BLUE)]):
    bars = ax.bar(x + (k - 0.5) * 0.35, vals, 0.35, label=nm, color=col)
    for b_, v in zip(bars, vals): ax.text(b_.get_x() + b_.get_width() / 2, v + 10, str(v), ha='center', fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(M); ax.set_ylim(0, 760); ax.set_ylabel('Count'); ax.legend(frameon=False, fontsize=8)
ax.spines[['top', 'right']].set_visible(False); ax.set_title('False positives and false negatives by method', fontsize=10)
fig.tight_layout(); fig.savefig('docs/figures/fpfn.png', facecolor='white'); plt.close(fig)

fig, ax = plt.subplots(figsize=(6.5, 3.4), dpi=200)
sd = [0.0, 0.2, 0.4, 0.6, 0.8]
for nm, vals, col in [('Precision', [98.33, 95.36, 94.93, 88.01, 82.35], BLUE), ('Recall', [59.72, 58.30, 56.88, 56.48, 53.85], AMB), ('F1-score', [74.31, 72.36, 71.14, 68.80, 65.12], TEAL)]:
    ax.plot(sd, vals, marker='o', label=nm, color=col, lw=2)
    ax.text(0.82, vals[-1], f'{vals[-1]:.1f}', fontsize=8, va='center')
ax.set_xlim(-0.05, 0.92); ax.set_ylim(40, 105); ax.set_xlabel('Added noise SD'); ax.set_ylabel('Score (%)'); ax.legend(frameon=False, fontsize=8, loc='lower left')
ax.spines[['top', 'right']].set_visible(False); ax.set_title('AND fusion under added synthetic noise', fontsize=10)
fig.tight_layout(); fig.savefig('docs/figures/noise.png', facecolor='white'); plt.close(fig)

fig, axs = plt.subplots(1, 4, figsize=(6.8, 2.1), dpi=200)
cm = {'Touch-only': [[1571, 335], [131, 363]], 'Motion-only': [[1588, 318], [113, 381]], 'AND fusion': [[1901, 5], [199, 295]], 'OR fusion': [[1258, 648], [45, 449]]}
for a, (nm, m) in zip(axs, cm.items()):
    a.imshow([[0, 1], [1, 0]], cmap=matplotlib.colors.ListedColormap([TEAL_T, RED_T]), vmin=0, vmax=1)
    for i in range(2):
        for j in range(2): a.text(j, i, str(m[i][j]), ha='center', va='center', fontsize=9, fontweight='bold', color=NAVY)
    a.set_xticks([0, 1]); a.set_xticklabels(['Neg', 'Pos'], fontsize=7); a.set_yticks([0, 1]); a.set_yticklabels(['Neg', 'Pos'], fontsize=7); a.set_title(nm, fontsize=8.5)
    a.set_xlabel('Predicted', fontsize=7)
axs[0].set_ylabel('Actual', fontsize=7)
fig.tight_layout(); fig.savefig('docs/figures/conf.png', facecolor='white'); plt.close(fig)
print('ok')
