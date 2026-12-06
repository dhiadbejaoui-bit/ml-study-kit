import math, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
BG = (15, 23, 42); PANEL = (30, 41, 59); PANEL2 = (51, 65, 85)
TXT = (226, 232, 240); MUTED = (148, 163, 184)
CYAN = (34, 211, 238); ORANGE = (251, 146, 60); GREEN = (74, 222, 128)
BLUE = (96, 165, 250); RED = (248, 113, 113); PURPLE = (167, 139, 250); YELLOW = (250, 204, 21)
FD = "/usr/share/fonts/opentype/inter/"
_fc = {}
def F(size, w="Regular"):
    k = (size, w)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD + f"Inter-{w}.otf", size)
    return _fc[k]
def FM(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)

def wrap(d, text, font, maxw):
    words = text.split(); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def ctext(d, xy, text, font, fill=TXT, anchor="mm"):
    d.text(xy, text, font=font, fill=fill, anchor=anchor)

def box(d, x0, y0, x1, y1, fill=PANEL, outline=None, r=14, width=2):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill, outline=outline, width=width)

def arrow(d, p0, p1, col=MUTED, w=4, head=12):
    d.line([p0, p1], fill=col, width=w)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    pts = [p1, (p1[0] - head * math.cos(a - 0.45), p1[1] - head * math.sin(a - 0.45)),
           (p1[0] - head * math.cos(a + 0.45), p1[1] - head * math.sin(a + 0.45))]
    d.polygon(pts, fill=col)

def dot(d, x, y, r=8, fill=BLUE, outline=None, w=3):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=outline, width=w)

def dashed(d, p0, p1, col=MUTED, w=2, dash=10):
    L = math.dist(p0, p1); n = int(L // dash)
    for i in range(0, n, 2):
        a = i / n; b = min((i + 1) / n, 1)
        d.line([(p0[0] + (p1[0] - p0[0]) * a, p0[1] + (p1[1] - p0[1]) * a),
                (p0[0] + (p1[0] - p0[0]) * b, p0[1] + (p1[1] - p0[1]) * b)], fill=col, width=w)

# ---------------- diagrams: f(d, X0, Y0, X1, Y1, step) ----------------
def dg_ml_box(d, X0, Y0, X1, Y1, s):
    cy = (Y0 + Y1) // 2
    for i in range(3):
        box(d, X0 + 10 + i * 8, cy - 90 + i * 8, X0 + 150 + i * 8, cy + 10 + i * 8, fill=PANEL2)
    ctext(d, (X0 + 90, cy - 30), "Examples", F(22, "SemiBold"))
    ctext(d, (X0 + 90, cy + 50), "(old data)", F(18), MUTED)
    arrow(d, (X0 + 180, cy - 30), (X0 + 240, cy - 30), CYAN)
    box(d, X0 + 245, cy - 90, X0 + 395, cy + 30, fill=(8, 51, 68), outline=CYAN)
    ctext(d, (X0 + 320, cy - 45), "Model", F(26, "Bold"), CYAN)
    ctext(d, (X0 + 320, cy - 10), "learns", F(18), TXT)
    if s >= 1:
        arrow(d, (X0 + 400, cy - 30), (X0 + 455, cy - 30), ORANGE)
        box(d, X0 + 460, cy - 90, X1 - 5, cy + 30, fill=(67, 38, 15), outline=ORANGE)
        ctext(d, (X0 + 515, cy - 45), "New case", F(19, "SemiBold"), ORANGE)
        ctext(d, (X0 + 515, cy - 10), "→ prediction", F(18))

def dg_x_model_y(d, X0, Y0, X1, Y1, s):
    cy = Y0 + 160
    box(d, X0 + 10, cy - 55, X0 + 150, cy + 55, outline=BLUE)
    ctext(d, (X0 + 80, cy - 10), "X", F(52, "Bold"), BLUE); ctext(d, (X0 + 80, cy + 33), "inputs", F(17), MUTED)
    arrow(d, (X0 + 155, cy), (X0 + 215, cy), MUTED)
    box(d, X0 + 220, cy - 55, X0 + 370, cy + 55, fill=(8, 51, 68), outline=CYAN)
    ctext(d, (X0 + 295, cy), "Model", F(28, "Bold"), CYAN)
    arrow(d, (X0 + 375, cy), (X0 + 435, cy), MUTED)
    if s >= 2:
        box(d, X0 + 440, cy - 55, X1 - 10, cy + 55, outline=ORANGE)
        ctext(d, (X0 + 505, cy - 10), "ŷ", F(52, "Bold"), ORANGE); ctext(d, (X0 + 505, cy + 33), "guess", F(17), MUTED)
    if s >= 1:
        box(d, X0 + 440, cy + 130, X1 - 10, cy + 240, outline=GREEN)
        ctext(d, (X0 + 505, cy + 175), "y", F(52, "Bold"), GREEN); ctext(d, (X0 + 505, cy + 220), "real answer", F(17), MUTED)
    if s >= 2:
        ctext(d, (X0 + 505, cy + 93), "≈ ?", F(30, "Bold"), YELLOW)
        ctext(d, (X0 + 230, cy + 185), "Goal: ŷ close to y", F(26, "SemiBold"), YELLOW)

def dg_dataset(d, X0, Y0, X1, Y1, s):
    cols = ["Patient", "Age", "Size", "Texture", "Class"]
    rows = [["P1", "45", "1.8", "0.42", "Benign"], ["P2", "63", "4.7", "0.81", "Malignant"],
            ["P3", "38", "1.2", "0.35", "Benign"], ["P4", "57", "3.9", "0.70", "Malignant"]]
    cw = [100, 70, 80, 100, 130]; x = X0 + 10; y = Y0 + 70; rh = 56
    xs = [x]
    for c in cw: xs.append(xs[-1] + c)
    if s == 1: box(d, xs[1] - 2, y - 4, xs[4] + 2, y + rh * 5 + 4, fill=(8, 51, 68), r=8)
    if s == 2: box(d, xs[4] - 2, y - 4, xs[5] + 2, y + rh * 5 + 4, fill=(67, 38, 15), r=8)
    if s == 0: box(d, xs[0] - 4, y + rh * 2 - 2, xs[5] + 4, y + rh * 3 + 2, fill=(30, 64, 50), r=8)
    for i, c in enumerate(cols):
        ctext(d, ((xs[i] + xs[i + 1]) / 2, y + rh / 2), c, F(19, "Bold"), MUTED)
    for r_, row in enumerate(rows):
        for i, v in enumerate(row):
            col = TXT
            if i == 4: col = RED if v == "Malignant" else GREEN
            ctext(d, ((xs[i] + xs[i + 1]) / 2, y + rh * (r_ + 1) + rh / 2), v, F(20), col)
        d.line([xs[0], y + rh * (r_ + 1), xs[5], y + rh * (r_ + 1)], fill=PANEL2, width=1)
    lab = ["← one row = one instance", "features (the clues)", "label (the answer)"][s]
    colr = [GREEN, CYAN, ORANGE][s]
    ctext(d, ((X0 + X1) / 2, y + rh * 5 + 45), lab, F(24, "SemiBold"), colr)

def dg_three_families(d, X0, Y0, X1, Y1, s):
    names = [("Supervised", "labels ✓", GREEN), ("Unsupervised", "no labels", BLUE), ("Reinforcement", "reward / penalty", PURPLE)]
    for i, (n, sub, c) in enumerate(names):
        y = Y0 + 30 + i * 150
        on = i <= s
        box(d, X0 + 20, y, X1 - 20, y + 120, fill=PANEL if on else BG, outline=c if on else PANEL2, width=3)
        ctext(d, (X0 + 50, y + 45), n, F(30, "Bold"), c if on else PANEL2, "lm")
        ctext(d, (X0 + 50, y + 85), sub, F(20), TXT if on else PANEL2, "lm")
        if on:
            ex = ["email → spam?", "find customer groups", "robot learns to walk"][i]
            ctext(d, (X1 - 45, y + 85), ex, F(17), MUTED, "rm")

def scatter_two(d, X0, Y0, w, h, seed=3, n=10):
    rnd = random.Random(seed)
    for i in range(n):
        dot(d, X0 + rnd.uniform(0.1, 0.42) * w, Y0 + rnd.uniform(0.15, 0.85) * h, 7, GREEN)
        dot(d, X0 + rnd.uniform(0.58, 0.9) * w, Y0 + rnd.uniform(0.15, 0.85) * h, 7, RED)

def dg_class_vs_reg(d, X0, Y0, X1, Y1, s):
    w = (X1 - X0 - 40) // 2; h = 330; y = Y0 + 50
    for k in range(2):
        x = X0 + 10 + k * (w + 20)
        on = (k == 0 and s < 2) or (k == 1 and s == 2)
        box(d, x, y, x + w, y + h, fill=PANEL, outline=CYAN if on else PANEL2, width=3)
    x = X0 + 10
    scatter_two(d, x, y, w, h)
    d.line([x + w / 2, y + 20, x + w / 2, y + h - 20], fill=YELLOW, width=3)
    ctext(d, (x + w / 2, y + h + 35), "Classification", F(24, "Bold"), CYAN)
    ctext(d, (x + w / 2, y + h + 68), "→ a category", F(19), MUTED)
    x = X0 + 30 + w; rnd = random.Random(5)
    for i in range(12):
        t = i / 11
        dot(d, x + 25 + t * (w - 50), y + h - 30 - t * (h - 80) + rnd.uniform(-25, 25), 6, BLUE)
    d.line([x + 20, y + h - 25, x + w - 20, y + 45], fill=YELLOW, width=3)
    ctext(d, (x + w / 2, y + h + 35), "Regression", F(24, "Bold"), CYAN)
    ctext(d, (x + w / 2, y + h + 68), "→ a number", F(19), MUTED)

def dg_threshold(d, X0, Y0, X1, Y1, s):
    y = Y0 + 200; x0 = X0 + 30; x1 = X1 - 30
    d.rounded_rectangle([x0, y - 14, (x0 + x1) / 2, y + 14], radius=6, fill=(30, 64, 50))
    d.rounded_rectangle([(x0 + x1) / 2, y - 14, x1, y + 14], radius=6, fill=(90, 30, 30))
    for v in [0, 0.5, 1]:
        ctext(d, (x0 + v * (x1 - x0), y + 45), str(v), F(22), MUTED)
    xm = (x0 + x1) / 2
    d.line([xm, y - 60, xm, y + 25], fill=YELLOW, width=4)
    ctext(d, (xm, y - 80), "threshold 0.5", F(20, "SemiBold"), YELLOW)
    ctext(d, (x0 + 10, y - 45), "class 0 (negative)", F(18), GREEN, "lm")
    ctext(d, (x1 - 10, y - 45), "class 1 (positive)", F(18), RED, "rm")
    if s >= 1:
        xv = x0 + 0.78 * (x1 - x0); dot(d, xv, y, 13, ORANGE, TXT)
        ctext(d, (xv, y + 95), "0.78 → SPAM", F(22, "Bold"), RED)
    if s >= 2:
        xv = x0 + 0.23 * (x1 - x0); dot(d, xv, y, 13, ORANGE, TXT)
        ctext(d, (xv, y + 95), "0.23 → not spam", F(22, "Bold"), GREEN)

def dg_ova_ovo(d, X0, Y0, X1, Y1, s):
    if s == 0:
        for i, (c, col) in enumerate([("A", GREEN), ("B", BLUE), ("C", PURPLE)]):
            y = Y0 + 40 + i * 110
            box(d, X0 + 20, y, X0 + 330, y + 85, outline=col)
            ctext(d, (X0 + 175, y + 42), f"Model {c}:  {c} vs rest", F(22, "SemiBold"), col)
            ctext(d, (X0 + 400, y + 42), ["0.20", "0.71", "0.09"][i], F(24, "Bold"), YELLOW if i == 1 else MUTED)
        ctext(d, (X0 + 290, Y0 + 400), "max score → class B", F(26, "Bold"), YELLOW)
        return
    cx, cy, R = (X0 + X1) / 2, Y0 + 190, 140
    pos = {}
    for i, (c, col) in enumerate([("A", GREEN), ("B", BLUE), ("C", PURPLE), ("D", ORANGE)]):
        a = -math.pi / 2 + i * math.pi / 2
        pos[c] = (cx + R * math.cos(a), cy + R * math.sin(a), col)
    ks = list(pos)
    for i in range(4):
        for j in range(i + 1, 4):
            d.line([pos[ks[i]][:2], pos[ks[j]][:2]], fill=MUTED, width=3)
    for c, (x, y, col) in pos.items():
        dot(d, x, y, 34, BG, col, 4); ctext(d, (x, y), c, F(30, "Bold"), col)
    ctext(d, (cx, Y0 + 385), "4 classes → 6 pairs → 6 models", F(24, "SemiBold"), TXT)
    if s >= 2: ctext(d, (cx, Y0 + 430), "N(N−1)/2 = 4×3/2 = 6", F(26, "Bold"), YELLOW)

def dg_clusters(d, X0, Y0, X1, Y1, s):
    rnd = random.Random(7)
    cents = [(0.25, 0.3, GREEN), (0.72, 0.32, BLUE), (0.48, 0.75, ORANGE)]
    w, h = X1 - X0 - 40, 400; x, y = X0 + 20, Y0 + 30
    box(d, x, y, x + w, y + h)
    for cxr, cyr, col in cents:
        for k in range(14):
            px = x + (cxr + rnd.gauss(0, 0.06)) * w; py = y + (cyr + rnd.gauss(0, 0.07)) * h
            dot(d, px, py, 7, col if s >= 0 else MUTED)
        d.ellipse([x + (cxr - 0.17) * w, y + (cyr - 0.2) * h, x + (cxr + 0.17) * w, y + (cyr + 0.2) * h], outline=col, width=3)
    ctext(d, (x + w / 2, y + h + 35), "the algorithm discovered 3 groups", F(22, "SemiBold"), TXT)

def dg_pipeline(d, X0, Y0, X1, Y1, s):
    steps = ["Problem", "Collect", "Prepare", "Split", "Train", "Validate", "Test", "Use"]
    cols = [MUTED, BLUE, BLUE, CYAN, GREEN, YELLOW, ORANGE, PURPLE]
    for i, t in enumerate(steps):
        r, c = divmod(i, 2)
        x = X0 + 20 + c * 290; y = Y0 + 10 + r * 105
        box(d, x, y, x + 240, y + 75, outline=cols[i], width=3)
        ctext(d, (x + 120, y + 38), f"{i + 1}. {t}", F(24, "SemiBold"), cols[i])
        if c == 0: arrow(d, (x + 245, y + 38), (x + 285, y + 38), MUTED, 3, 10)
        elif i < 7: arrow(d, (x + 120, y + 78), (X0 + 140, y + 112), MUTED, 3, 10)

def dg_split(d, X0, Y0, X1, Y1, s):
    x0, x1 = X0 + 20, X1 - 20; y = Y0 + 120; L = x1 - x0
    parts = [(0.70, "Train 70%", GREEN, "studying"), (0.15, "Val 15%", YELLOW, "mock exams"), (0.15, "Test 15%", ORANGE, "final exam")]
    x = x0
    for i, (p, n, c, m) in enumerate(parts):
        on = i <= s
        d.rectangle([x, y, x + p * L - 4, y + 90], fill=c if on else PANEL2)
        ctext(d, (x + p * L / 2, y + 45), n.split()[0], F(22, "Bold"), BG if on else MUTED)
        if on:
            ctext(d, (x + p * L / 2, y + 125), n.split()[1], F(22, "SemiBold"), c)
            ctext(d, (x + p * L / 2, y + 160 + (30 if i == 2 else 0)), m, F(19), TXT)
        x += p * L

def dg_fitting(d, X0, Y0, X1, Y1, s):
    rnd = random.Random(11)
    xsr = [i / 11 for i in range(12)]
    ys = [0.5 + 0.35 * math.sin(t * 5.5) + rnd.uniform(-0.22, 0.22) for t in xsr]
    titles = [("Underfit", RED), ("Good fit", GREEN), ("Overfit", RED)]
    w = (X1 - X0 - 40) // 3; h = 240; y0 = Y0 + 80
    for k in range(3):
        x0 = X0 + 5 + k * (w + 15)
        hl = (s == 1 and k == 0) or (s == 2 and k == 2) or (s == 3 and k == 1)
        box(d, x0, y0, x0 + w, y0 + h, outline=YELLOW if hl else PANEL2, width=3)
        P = lambda t, v: (x0 + 15 + t * (w - 30), y0 + h - 15 - v * (h - 30))
        for t, v in zip(xsr, ys): dot(d, *P(t, v), 5, BLUE)
        if k == 0: d.line([P(0, 0.45), P(1, 0.55)], fill=ORANGE, width=3)
        if k == 1: d.line([P(t / 50, 0.5 + 0.35 * math.sin(t / 50 * 5.5)) for t in range(51)], fill=ORANGE, width=3)
        if k == 2: d.line([P(t, v) for t, v in zip(xsr, ys)], fill=ORANGE, width=3)
        ctext(d, (x0 + w / 2, y0 + h + 30), titles[k][0], F(22, "Bold"), titles[k][1])
    ctext(d, ((X0 + X1) / 2, y0 + h + 90), ["new data is what matters", "too simple: misses the shape", "memorizes the noise", "the balanced one wins"][s], F(22, "SemiBold"), YELLOW)

# --- kNN
KNN_PTS = [(0.42, 0.55, GREEN), (0.60, 0.40, GREEN), (0.62, 0.65, BLUE), (0.30, 0.68, BLUE), (0.70, 0.52, BLUE),
           (0.15, 0.2, GREEN), (0.22, 0.35, GREEN), (0.3, 0.15, GREEN), (0.85, 0.8, BLUE), (0.85, 0.3, BLUE), (0.15, 0.85, BLUE), (0.78, 0.15, GREEN)]
NEWP = (0.5, 0.5)
def knn_plot(d, X0, Y0, X1, Y1, k=None, lines=False):
    x, y, w, h = X0 + 20, Y0 + 20, X1 - X0 - 40, 400
    box(d, x, y, x + w, y + h)
    P = lambda a, b: (x + a * w, y + b * h)
    srt = sorted(KNN_PTS, key=lambda p: math.dist((p[0] * w, p[1] * h), (NEWP[0] * w, NEWP[1] * h)))
    if lines:
        for p in KNN_PTS: d.line([P(*NEWP), P(p[0], p[1])], fill=PANEL2, width=2)
    if k:
        r = math.dist((srt[k - 1][0] * w, srt[k - 1][1] * h), (NEWP[0] * w, NEWP[1] * h)) + 16
        c = P(*NEWP); d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=YELLOW, width=3)
    for p in KNN_PTS: dot(d, *P(p[0], p[1]), 10, p[2])
    dot(d, *P(*NEWP), 12, ORANGE, TXT)
    return srt

def dg_knn_idea(d, X0, Y0, X1, Y1, s):
    knn_plot(d, X0, Y0, X1, Y1, k=3)
    ctext(d, ((X0 + X1) / 2, Y0 + 460), "orange = new point. Look at its neighbors!", F(21, "SemiBold"), ORANGE)

def dg_knn_steps(d, X0, Y0, X1, Y1, s):
    knn_plot(d, X0, Y0, X1, Y1, k=3 if s >= 2 else None, lines=(s == 1))
    msg = ["K = 3", "distance to every point", "keep the 3 closest", "2 green, 1 blue", "→ GREEN wins"][s]
    ctext(d, ((X0 + X1) / 2, Y0 + 460), msg, F(24, "Bold"), YELLOW)

def dg_knn_k(d, X0, Y0, X1, Y1, s):
    x, y, w, h = X0 + 20, Y0 + 20, X1 - X0 - 40, 400
    knn_plot(d, X0, Y0, X1, Y1)
    srt = sorted(KNN_PTS, key=lambda p: math.dist((p[0] * w, p[1] * h), (NEWP[0] * w, NEWP[1] * h)))
    c = (x + NEWP[0] * w, y + NEWP[1] * h)
    for k, col in [(1, GREEN), (3, YELLOW), (5, BLUE)]:
        r = math.dist((srt[k - 1][0] * w, srt[k - 1][1] * h), (NEWP[0] * w, NEWP[1] * h)) + 16
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=col, width=3)
    ctext(d, ((X0 + X1) / 2, Y0 + 460), ["k=1 green · k=3 green · k=5 blue", "small K → jumpy, noisy", "large K → too smooth"][s], F(22, "Bold"), YELLOW)

def dg_distances(d, X0, Y0, X1, Y1, s):
    x, y, u = X0 + 70, Y0 + 400, 85
    for i in range(7):
        d.line([x + i * u, y, x + i * u, y - 5 * u], fill=PANEL2, width=1)
    for j in range(6):
        d.line([x, y - j * u, x + 6 * u, y - j * u], fill=PANEL2, width=1)
    A = (x + u, y - u); B = (x + 5 * u, y - 4 * u)
    if s >= 2:
        d.line([A, (B[0], A[1]), B], fill=ORANGE, width=5)
        ctext(d, (x + 3 * u, A[1] + 28), "4", F(22, "Bold"), ORANGE)
        ctext(d, (B[0] + 25, y - 2.5 * u), "3", F(22, "Bold"), ORANGE)
        ctext(d, (x + 1.4 * u, y - 4.6 * u), "Manhattan: 4+3 = 7", F(22, "Bold"), ORANGE, "lm")
    d.line([A, B], fill=CYAN, width=5)
    if s >= 1: ctext(d, (x + 1.4 * u, y - 4.2 * u + 70), "Euclid: √(16+9) = 5", F(22, "Bold"), CYAN, "lm")
    dot(d, *A, 11, GREEN); dot(d, *B, 11, RED)
    ctext(d, (A[0] - 10, A[1] + 25), "A(1,1)", F(19, "SemiBold"), GREEN)
    ctext(d, (B[0] + 10, B[1] - 25), "B(5,4)", F(19, "SemiBold"), RED)

def dg_weights(d, X0, Y0, X1, Y1, s):
    data = [("A", 0.10, 10, RED), ("B", 0.45, 2.2, GREEN), ("C", 0.50, 2.0, GREEN), ("D", 0.80, 1.25, GREEN)]
    base = Y0 + 380; bw = 90
    for i, (n, dist, wt, c) in enumerate(data):
        x = X0 + 50 + i * 130
        hh = wt * 30
        d.rectangle([x, base - hh, x + bw, base], fill=c)
        ctext(d, (x + bw / 2, base - hh - 22), f"{wt}", F(22, "Bold"), TXT)
        ctext(d, (x + bw / 2, base + 25), n, F(22, "Bold"), c)
        ctext(d, (x + bw / 2, base + 55), f"d={dist}", F(17), MUTED)
    ctext(d, ((X0 + X1) / 2, Y0 + 30), "weight = 1 / distance", F(26, "Bold"), YELLOW)

def dg_scaling(d, X0, Y0, X1, Y1, s):
    scaled = s >= 2
    vals = [("age", 0.18 if scaled else 10, BLUE), ("income", 0.07 if scaled else 6000, ORANGE)]
    mx = 0.2 if scaled else 6000
    base = Y0 + 380
    for i, (n, v, c) in enumerate(vals):
        x = X0 + 110 + i * 220; hh = max(v / mx * 280, 3)
        d.rectangle([x, base - hh, x + 120, base], fill=c)
        ctext(d, (x + 60, base - hh - 22), f"{v}", F(24, "Bold"), TXT)
        ctext(d, (x + 60, base + 28), n, F(22, "SemiBold"), c)
    ctext(d, ((X0 + X1) / 2, Y0 + 30), "difference between client A and B", F(20), MUTED)
    ctext(d, ((X0 + X1) / 2, Y0 + 460), "after scaling: fair comparison ✓" if scaled else "raw: income crushes age ✗", F(24, "Bold"), GREEN if scaled else RED)

def house(d, x, y, col, label):
    d.polygon([(x, y), (x + 50, y - 45), (x + 100, y)], fill=col)
    d.rectangle([x + 12, y, x + 88, y + 70], fill=col)
    ctext(d, (x + 50, y + 100), label, F(24, "Bold"), TXT)

def dg_knn_reg(d, X0, Y0, X1, Y1, s):
    for i, v in enumerate([180, 190, 200]):
        house(d, X0 + 30 + i * 170, Y0 + 120, BLUE, f"{v}k")
    arrow(d, ((X0 + X1) / 2, Y0 + 270), ((X0 + X1) / 2, Y0 + 330), YELLOW)
    house(d, (X0 + X1) / 2 - 50, Y0 + 390, ORANGE, "")
    ctext(d, ((X0 + X1) / 2, Y0 + 500), "average = 190k", F(28, "Bold"), ORANGE)

# --- SVM
def svm_scene(d0, X0, Y0, X1, Y1, margin=55, soft=False, labels=True, rect=None):
    RX, RY, w, h = rect or (X0 + 20, Y0 + 10, X1 - X0 - 40, 420)
    box(d0, RX, RY, RX + w, RY + h)
    sub = Image.new("RGB", (int(w) - 6, int(h) - 6), PANEL); d = ImageDraw.Draw(sub)
    x, y = -3, -3
    # boundary: line from bottom-left to top-right
    cx, cy = x + w / 2, y + h / 2
    ang = math.radians(-55); dx, dy = math.cos(ang), math.sin(ang); nx, ny = -dy, dx
    Lh = 260
    def ln(off, col, dash=False, wd=3):
        p0 = (cx - dx * Lh + nx * off, cy - dy * Lh + ny * off); p1 = (cx + dx * Lh + nx * off, cy + dy * Lh + ny * off)
        (dashed if dash else d.line)(*([d, p0, p1, col, wd] if dash else [[p0, p1]]), **({} if dash else dict(fill=col, width=wd)))
    if margin:
        # margin band
        poly = [(cx - dx * Lh + nx * margin, cy - dy * Lh + ny * margin), (cx + dx * Lh + nx * margin, cy + dy * Lh + ny * margin),
                (cx + dx * Lh - nx * margin, cy + dy * Lh - ny * margin), (cx - dx * Lh - nx * margin, cy - dy * Lh - ny * margin)]
        d.polygon(poly, fill=(40, 52, 72))
        ln(margin, MUTED, True); ln(-margin, MUTED, True)
    ln(0, YELLOW, False, 4)
    rnd = random.Random(2)
    def place(t, off, col, ring=False):
        px, py = cx + dx * t + nx * off, cy + dy * t + ny * off
        if x + 12 < px < x + w - 12 and y + 12 < py < y + h - 12:
            dot(d, px, py, 9, col, YELLOW if ring else None, 3)
            if ring: d.ellipse([px - 16, py - 16, px + 16, py + 16], outline=YELLOW, width=3)
    for i in range(9):
        place(rnd.uniform(-200, 200), margin + rnd.uniform(25, 130), BLUE)
        place(rnd.uniform(-200, 200), -margin - rnd.uniform(25, 130), RED)
    place(-60, margin, BLUE, True); place(80, margin, BLUE, True); place(10, -margin, RED, True)
    if soft:
        place(-120, margin * 0.4, RED); place(130, -margin * 0.3, BLUE); place(40, margin * 0.9, RED)
    d0._image.paste(sub, (int(RX) + 3, int(RY) + 3))

def dg_svm_margin(d, X0, Y0, X1, Y1, s):
    svm_scene(d, X0, Y0, X1, Y1, margin=0 if s == 0 else 60)
    ctext(d, ((X0 + X1) / 2, Y0 + 470), ["the separating line", "widest street = biggest margin", "circled = support vectors"][s], F(23, "Bold"), YELLOW)

def dg_svm_soft(d, X0, Y0, X1, Y1, s):
    svm_scene(d, X0, Y0, X1, Y1, margin=60, soft=(s == 1))
    ctext(d, ((X0 + X1) / 2, Y0 + 470), ["hard: no mistakes allowed", "soft: a few points cross — that's OK"][s], F(23, "Bold"), YELLOW)

def dg_svm_c(d, X0, Y0, X1, Y1, s):
    w = (X1 - X0 - 30) // 2
    svm_scene(d, X0, Y0, X1, Y1, margin=22, rect=(X0 + 5, Y0 + 40, w, 330))
    svm_scene(d, X0, Y0, X1, Y1, margin=75, soft=True, rect=(X0 + 25 + w, Y0 + 40, w, 330))
    ctext(d, (X0 + 5 + w / 2, Y0 + 15), "Large C", F(24, "Bold"), RED if s != 1 else MUTED)
    ctext(d, (X0 + 25 + w * 1.5, Y0 + 15), "Small C", F(24, "Bold"), GREEN if s >= 1 else MUTED)
    ctext(d, (X0 + 5 + w / 2, Y0 + 400), "narrow, strict", F(20), TXT)
    ctext(d, (X0 + 25 + w * 1.5, Y0 + 400), "wide, tolerant", F(20), TXT)
    if s == 2: ctext(d, ((X0 + X1) / 2, Y0 + 460), "default C = 1", F(24, "Bold"), YELLOW)

def dg_kernel(d, X0, Y0, X1, Y1, s):
    rnd = random.Random(4)
    if s == 0:
        x, y, w, h = X0 + 60, Y0 + 10, 440, 420
        box(d, x, y, x + w, y + h); cx, cy = x + w / 2, y + h / 2
        for i in range(30):
            a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 70); dot(d, cx + r * math.cos(a), cy + r * math.sin(a), 8, RED)
            a = rnd.uniform(0, 6.28); r = rnd.uniform(130, 190); dot(d, cx + r * math.cos(a), cy + r * math.sin(a), 8, BLUE)
        ctext(d, ((X0 + X1) / 2, Y0 + 470), "no straight line works here ✗", F(23, "Bold"), RED)
    else:
        x, y, w, h = X0 + 20, Y0 + 10, X1 - X0 - 40, 420
        box(d, x, y, x + w, y + h)
        for i in range(30):
            r = rnd.uniform(0, 1); px = x + w / 2 + rnd.choice([-1, 1]) * r * 120
            dot(d, px, y + h - 60 - (1 - r) * 40 - 200, 8, RED)
            r = rnd.uniform(1.9, 2.7); px = x + w / 2 + rnd.choice([-1, 1]) * r * 85
            dot(d, px, y + h - 60 - rnd.uniform(0, 40), 8, BLUE)
        d.line([x + 20, y + h - 160, x + w - 20, y + h - 160], fill=YELLOW, width=4)
        ctext(d, (x + w - 30, y + h - 185), "flat plane", F(19, "SemiBold"), YELLOW, "rm")
        ctext(d, (x + 30, y + 40), "↑ new dimension (lifted)", F(19), MUTED, "lm")
        ctext(d, ((X0 + X1) / 2, Y0 + 470), "lift red points up → now separable ✓", F(23, "Bold"), GREEN)

def dg_gamma(d, X0, Y0, X1, Y1, s):
    w = (X1 - X0 - 30) // 2; h = 330; rnd = random.Random(9)
    pts = [(rnd.uniform(0.1, 0.9), rnd.uniform(0.1, 0.9)) for _ in range(14)]
    for k in range(2):
        x, y = X0 + 5 + k * (w + 20), Y0 + 40
        box(d, x, y, x + w, y + h)
        if k == 0:
            d.ellipse([x + 0.15 * w, y + 0.15 * h, x + 0.85 * w, y + 0.85 * h], outline=YELLOW, width=3)
        for i, (a, b) in enumerate(pts):
            col = BLUE if math.dist((a, b), (0.5, 0.5)) < 0.33 else RED
            if k == 1:
                d.ellipse([x + a * w - 22, y + b * h - 22, x + a * w + 22, y + b * h + 22], outline=YELLOW, width=2)
            dot(d, x + a * w, y + b * h, 7, col)
        hl = (s == 0 and k == 0) or (s == 1 and k == 1)
        ctext(d, (x + w / 2, y - 22), ["small γ (0.01)", "large γ (10)"][k], F(23, "Bold"), YELLOW if hl else MUTED)
        ctext(d, (x + w / 2, y + h + 30), ["smooth ✓", "wiggly → overfit ✗"][k], F(20), GREEN if k == 0 else RED)

# --- images
def dg_pixels(d, X0, Y0, X1, Y1, s):
    rnd = random.Random(1); n = 6; cs = 58; x, y = X0 + 20, Y0 + 20
    bright = 40 if s == 2 else 0
    for i in range(n):
        for j in range(n):
            v = min(255, (200 if 1 <= i <= 4 and 1 <= j <= 4 else 50) + rnd.randint(-20, 20) + bright)
            sh = 1 if s == 3 else 0
            jj = j - sh
            v2 = (200 if 1 <= i <= 4 and 1 <= jj <= 4 else 50) + bright
            v = v2 if s == 3 else v
            d.rectangle([x + j * cs, y + i * cs, x + (j + 1) * cs - 2, y + (i + 1) * cs - 2], fill=(v, v, v))
            ctext(d, (x + j * cs + cs / 2, y + i * cs + cs / 2), str(v), F(15, "SemiBold"), BG if v > 120 else TXT)
    ctext(d, (X0 + 380 + 80, Y0 + 60), ["", "", "", ""][s], F(20))
    txt = ["image = grid of numbers", "huge vectors → slow", "more light → all numbers change", "shift by 1 pixel → new vector"][s]
    ctext(d, ((X0 + X1) / 2, Y0 + 430), txt, F(24, "Bold"), YELLOW)
    if s >= 1:
        ctext(d, (X1 - 10, Y0 + 120), "100×100", F(22, "Bold"), CYAN, "rm")
        ctext(d, (X1 - 10, Y0 + 150), "= 10,000", F(20), TXT, "rm")
        ctext(d, (X1 - 10, Y0 + 210), "224×224×3", F(22, "Bold"), ORANGE, "rm")
        ctext(d, (X1 - 10, Y0 + 240), "= 150,528", F(20), TXT, "rm")

def dg_descriptor_chain(d, X0, Y0, X1, Y1, s):
    items = [("Image", MUTED), ("Descriptor", CYAN), ("Feature vector", GREEN), ("Classifier", ORANGE)]
    for i, (t, c) in enumerate(items):
        y = Y0 + 10 + i * 100
        box(d, X0 + 100, y, X1 - 100, y + 70, outline=c, width=3)
        ctext(d, ((X0 + X1) / 2, y + 35), t, F(26, "Bold"), c)
        if i < 3: arrow(d, ((X0 + X1) / 2, y + 72), ((X0 + X1) / 2, y + 98), MUTED, 3, 10)
    if s >= 2:
        ctext(d, ((X0 + X1) / 2, Y0 + 445), "HOG = shape   ·   LBP = texture", F(24, "Bold"), YELLOW)

def dg_hog_grad(d, X0, Y0, X1, Y1, s):
    x, y = X0 + 120, Y0 + 40; S = 340
    d.rectangle([x, y, x + S, y + S], fill=(20, 20, 20))
    d.ellipse([x + 70, y + 70, x + S - 70, y + S - 70], fill=(220, 220, 220))
    cx, cy, R = x + S / 2, y + S / 2, (S - 140) / 2
    for k in range(12):
        a = k * math.pi / 6; px, py = cx + R * math.cos(a), cy + R * math.sin(a)
        arrow(d, (px - 20 * math.cos(a), py - 20 * math.sin(a)), (px + 25 * math.cos(a), py + 25 * math.sin(a)), ORANGE, 4, 10)
    ctext(d, ((X0 + X1) / 2, Y0 + 430), "arrows = gradients on the edges", F(23, "Bold"), ORANGE)

def dg_hog_cells(d, X0, Y0, X1, Y1, s):
    x, y, cs, n = X0 + 10, Y0 + 30, 64, 5
    rnd = random.Random(3)
    for i in range(n):
        for j in range(n):
            x0, y0 = x + j * cs, y + i * cs
            on_b = s >= 3 and i < 2 and j < 2
            d.rectangle([x0, y0, x0 + cs - 2, y0 + cs - 2], fill=(8, 51, 68) if on_b else PANEL, outline=PANEL2 if s >= 1 else None)
            if s >= 2 or s == 0:
                a0 = rnd.uniform(0, 3.14)
                for k in range(4):
                    a = a0 + k * math.pi / 4; L = (22 if k == 0 else rnd.uniform(5, 14))
                    cx, cy = x0 + cs / 2, y0 + cs / 2
                    d.line([cx - L * math.cos(a), cy - L * math.sin(a), cx + L * math.cos(a), cy + L * math.sin(a)], fill=ORANGE if k == 0 else MUTED, width=3)
    if s >= 3:
        d.rectangle([x, y, x + 2 * cs - 2, y + 2 * cs - 2], outline=YELLOW, width=3)
    hx = X0 + 360; base = Y0 + 300
    if s >= 2:
        vals = [3, 8, 14, 6, 2, 1, 4, 9, 5]
        for k, v in enumerate(vals):
            d.rectangle([hx + k * 24, base - v * 14, hx + k * 24 + 18, base], fill=ORANGE)
        ctext(d, (hx + 108, base + 25), "0°  →  180°", F(17), MUTED)
        ctext(d, (hx + 108, Y0 + 50), "1 cell = 1 histogram", F(20, "Bold"), ORANGE)
    msg = ["gradient for each pixel", "cells of 8×8 pixels", "pixels vote for their direction", "blocks are normalized", "all histograms → HOG vector"][s]
    ctext(d, ((X0 + X1) / 2, Y0 + 430), msg, F(23, "Bold"), YELLOW)

def grid3(d, x, y, vals, cs=62, hl=None, fs=24, colf=None):
    for i in range(3):
        for j in range(3):
            v = vals[i][j]
            fill = PANEL
            if i == 1 and j == 1: fill = (67, 38, 15)
            if colf and v not in ("", None) and not (i == 1 and j == 1): fill = colf(v)
            d.rectangle([x + j * cs, y + i * cs, x + (j + 1) * cs - 3, y + (i + 1) * cs - 3], fill=fill)
            ctext(d, (x + j * cs + cs / 2 - 1, y + i * cs + cs / 2 - 1), str(v), F(fs, "Bold"), TXT)

def dg_lbp(d, X0, Y0, X1, Y1, s):
    img = [[55, 60, 40], [65, 50, 30], [80, 70, 45]]
    bits = [[1, 1, 0], [1, "", 0], [1, 1, 0]]
    wts = [[1, 2, 4], [128, "", 8], [64, 32, 16]]
    if s == 0:
        rnd = random.Random(5)
        for i in range(8):
            for j in range(9):
                v = rnd.randint(60, 200); d.rectangle([X0 + 20 + j * 60, Y0 + 20 + i * 50, X0 + 78 + j * 60, Y0 + 68 + i * 50], fill=(v, int(v * 0.8), int(v * 0.65)))
        ctext(d, ((X0 + X1) / 2, Y0 + 460), "texture = how brightness changes locally", F(22, "Bold"), YELLOW)
        return
    grid3(d, X0 + 10, Y0 + 30, img)
    ctext(d, (X0 + 100, Y0 + 15), "image (center 50)", F(18), MUTED)
    if s >= 2:
        arrow(d, (X0 + 200, Y0 + 125), (X0 + 235, Y0 + 125), MUTED, 3, 10)
        grid3(d, X0 + 240, Y0 + 30, bits, colf=lambda v: (30, 90, 60) if v == 1 else (90, 30, 30))
        ctext(d, (X0 + 330, Y0 + 15), "bits", F(18), MUTED)
    if s >= 3:
        grid3(d, X0 + 10, Y0 + 250, wts, fs=20)
        ctext(d, (X0 + 100, Y0 + 235), "weights (2⁰…2⁷)", F(18), MUTED)
        ctext(d, (X0 + 230, Y0 + 300), "1+2+128+64+32", F(24, "SemiBold"), TXT, "lm")
        ctext(d, (X0 + 230, Y0 + 350), "LBP = 227", F(40, "Bold"), ORANGE, "lm")
    if s == 1: ctext(d, (X0 + 300, Y0 + 300), "compare each neighbor\nwith the center", F(22, "SemiBold"), YELLOW)
    if s == 2: ctext(d, ((X0 + X1) / 2, Y0 + 300), "60 ≥ 50 → 1     40 < 50 → 0", F(24, "Bold"), YELLOW)

def dg_lbp_patterns(d, X0, Y0, X1, Y1, s):
    pats = [("11111111", "flat zone"), ("11110000", "edge"), ("00011100", "line"), ("10101010", "irregular")]
    order = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (1, 0)]
    if s == 2:
        cx, cy = (X0 + X1) / 2, Y0 + 200
        d.ellipse([cx - 120, cy - 120, cx + 120, cy + 120], outline=MUTED, width=2)
        for k in range(8):
            a = k * math.pi / 4; dot(d, cx + 120 * math.cos(a), cy + 120 * math.sin(a), 14, BLUE)
        dot(d, cx, cy, 14, ORANGE); d.line([cx, cy, cx + 120, cy], fill=YELLOW, width=3)
        ctext(d, (cx + 60, cy - 18), "R = 1", F(20, "Bold"), YELLOW)
        ctext(d, (cx, cy + 180), "P = 8 neighbors, R = 1 → LBP(8,1)", F(24, "Bold"), YELLOW)
        return
    for idx, (code, name) in enumerate(pats):
        on = (idx < 2) if s == 0 else (idx >= 2)
        x = X0 + 15 + (idx % 2) * 290; y = Y0 + 10 + (idx // 2) * 230
        g = [["", "", ""], ["", "", ""], ["", "", ""]]
        for b, (i, j) in zip(code, order): g[i][j] = b
        grid3(d, x, y, g, cs=50, fs=20, colf=lambda v: ((30, 90, 60) if v == "1" else (90, 30, 30)) if on else PANEL)
        ctext(d, (x + 170, y + 55), code, FM(17), TXT if on else PANEL2, "lm")
        ctext(d, (x + 170, y + 90), name, F(22, "Bold"), YELLOW if on else PANEL2, "lm")

def dg_lbp_hist(d, X0, Y0, X1, Y1, s):
    g = [[12, 15, 15, 8], [12, 12, 8, 8], [3, 3, 20, 20], [3, 7, 20, 20]]
    cs = 64; x, y = X0 + 10, Y0 + 30
    cols = [(8, 51, 68), (67, 38, 15), (30, 64, 50), (59, 35, 90)]
    for i in range(4):
        for j in range(4):
            reg = (i // 2) * 2 + j // 2
            d.rectangle([x + j * cs, y + i * cs, x + (j + 1) * cs - 3, y + (i + 1) * cs - 3], fill=cols[reg] if s >= 1 else PANEL)
            ctext(d, (x + j * cs + cs / 2, y + i * cs + cs / 2), str(g[i][j]), F(22, "Bold"), TXT)
    if s >= 1:
        hx, base = X0 + 320, Y0 + 260
        for k, (c, n) in enumerate([(12, 3), (15, 1), (8, 0)]):
            d.rectangle([hx + k * 70, base - n * 45, hx + k * 70 + 50, base], fill=ORANGE)
            ctext(d, (hx + k * 70 + 25, base + 22), str(c), F(20, "Bold"), TXT)
            ctext(d, (hx + k * 70 + 25, base - n * 45 - 18), str(n), F(18), MUTED)
        ctext(d, (hx + 95, Y0 + 30), "region 1: code → count", F(20, "Bold"), ORANGE)
    if s >= 2:
        ctext(d, ((X0 + X1) / 2, Y0 + 400), "X = [H1, H2, H3, H4]", F(30, "Bold"), YELLOW)

# --- trees
def node(d, x, y, t, col, w=150, h=56, fs=19):
    box(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=PANEL, outline=col, width=3, r=12)
    ctext(d, (x, y), t, F(fs, "Bold"), col)

def edge(d, a, b, lab=None):
    d.line([a, b], fill=MUTED, width=3)
    if lab: ctext(d, ((a[0] + b[0]) / 2 + (-18 if b[0] < a[0] else 18), (a[1] + b[1]) / 2 - 6), lab, F(16, "SemiBold"), MUTED)

def spam_tree(d, X0, Y0, s=9, labels=False):
    cx = X0 + 250
    r = (cx, Y0 + 40); n1 = (cx + 120, Y0 + 150); n2 = (cx + 200, Y0 + 260)
    l1 = (cx - 170, Y0 + 150); l2 = (cx + 10, Y0 + 260); l3 = (cx + 110, Y0 + 370); l4 = (cx + 270, Y0 + 370)
    edge(d, (r[0], r[1] + 28), (l1[0], l1[1] - 28), "yes")
    if s >= 1:
        edge(d, (r[0], r[1] + 28), (n1[0], n1[1] - 28), "no")
        edge(d, (n1[0], n1[1] + 28), (l2[0], l2[1] - 28), "yes"); edge(d, (n1[0], n1[1] + 28), (n2[0], n2[1] - 28), "no")
        edge(d, (n2[0], n2[1] + 28), (l3[0], l3[1] - 28), "yes"); edge(d, (n2[0], n2[1] + 28), (l4[0], l4[1] - 28), "no")
    node(d, *r, "Suspicious link?", CYAN, 210)
    node(d, *l1, "SPAM", RED, 120)
    if s >= 1:
        node(d, *n1, "Known sender?", CYAN, 190); node(d, *l2, "NOT SPAM", GREEN, 130)
        node(d, *n2, "Urgent words?", CYAN, 190); node(d, *l3, "SPAM", RED, 110); node(d, *l4, "SPAM", RED, 110)
    return dict(r=r, n1=n1, l1=l1)

def dg_tree(d, X0, Y0, X1, Y1, s):
    spam_tree(d, X0, Y0, s)
    if s == 2: ctext(d, ((X0 + X1) / 2, Y0 + 460), "IF no link AND known sender → NOT SPAM", F(21, "Bold"), YELLOW)

def dg_tree_parts(d, X0, Y0, X1, Y1, s):
    p = spam_tree(d, X0, Y0, 9)
    if s >= 0: ctext(d, (p["r"][0] - 120, p["r"][1]), "ROOT →", F(20, "Bold"), YELLOW, "rm")
    if s >= 1: ctext(d, (p["n1"][0] + 150, p["n1"][1] - 30), "internal node", F(18, "Bold"), YELLOW)
    if s >= 2:
        ctext(d, (p["l1"][0], p["l1"][1] + 50), "↑ LEAF", F(20, "Bold"), YELLOW)
        ctext(d, ((X0 + X1) / 2, Y0 + 460), "depth of this tree = 3", F(22, "Bold"), YELLOW)

def dots_node(d, x, y, g, r_, label, sub):
    box(d, x, y, x + 170, y + 170, outline=PANEL2)
    k = 0
    for i in range(g + r_):
        col = GREEN if i < g else RED
        dot(d, x + 30 + (k % 4) * 37, y + 40 + (k // 4) * 45, 12, col); k += 1
    ctext(d, (x + 85, y + 200), label, F(20, "Bold"), TXT)
    ctext(d, (x + 85, y + 230), sub, F(18), YELLOW)

def dg_purity(d, X0, Y0, X1, Y1, s):
    if s < 2:
        for i, (g, r_, lab, gi) in enumerate([(8, 0, "pure", "Gini 0"), (6, 2, "a bit mixed", "Gini 0.375"), (4, 4, "very mixed", "Gini 0.5")]):
            dots_node(d, X0 + 5 + i * 195, Y0 + 40, g, r_, lab, gi if s >= 1 else "")
        return
    ctext(d, ((X0 + X1) / 2, Y0 + 15), "12 students: 6 pass · 6 fail", F(20, "Bold"), TXT)
    for k, (q, a, b, good) in enumerate([("Revises regularly?", (5, 1), (1, 5), True), ("Takes the bus?", (3, 3), (3, 3), False)]):
        y = Y0 + 60 + k * 210
        ctext(d, (X0 + 20, y + 15), q, F(21, "Bold"), CYAN, "lm")
        for j, (g, r_) in enumerate([a, b]):
            for i in range(6):
                dot(d, X0 + 40 + j * 270 + i * 34, y + 70, 11, GREEN if i < g else RED)
        ctext(d, (X0 + 290, y + 135), "big gain ✓" if good else "gain = 0 ✗", F(22, "Bold"), GREEN if good else RED)

def dg_gain_table(d, X0, Y0, X1, Y1, s):
    rows = [("Test", "Split", "Gini after", "Gain"), ("Suspicious link?", "4/0 | 2/4", "0.267", "0.213"), ("Unknown sender?", "3/2 | 3/2", "0.480", "0.000")]
    xs = [X0 + 10, X0 + 210, X0 + 340, X0 + 470, X1]
    for i, r in enumerate(rows):
        y = Y0 + 60 + i * 70
        if i == 1 and s >= 1: box(d, X0 + 5, y - 8, X1 - 5, y + 58, fill=(30, 64, 50), r=8)
        for j, v in enumerate(r):
            ctext(d, ((xs[j] + xs[j + 1]) / 2, y + 25), v, F(19, "Bold" if i == 0 else "Regular"), MUTED if i == 0 else TXT)
    ctext(d, ((X0 + X1) / 2, Y0 + 20), "root: 6 spam / 4 not → Gini 0.48", F(20, "SemiBold"), CYAN)
    msg = ["try every question", "0.213 > 0 → pick 'suspicious link'", "repeat on each child (greedy)"][s]
    ctext(d, ((X0 + X1) / 2, Y0 + 360), msg, F(24, "Bold"), YELLOW)

def mini_tree(d, cx, y, depth, col, span=150):
    pts = [(cx, y)]
    lev = 0; step = min(48, 260 / max(depth, 1))
    for lev in range(depth):
        new = []
        n = len(pts); sp = span / (2 ** lev)
        for (px, py) in pts:
            for sgn in (-1, 1):
                q = (px + sgn * sp / 2, py + step)
                d.line([(px, py), q], fill=col, width=2); new.append(q)
        pts = new if len(new) <= 64 else new
    for p in pts: dot(d, p[0], p[1], 3, col)
    dot(d, cx, y, 6, col)

def dg_depth(d, X0, Y0, X1, Y1, s):
    for k, (dep, lab, c) in enumerate([(1, "depth 1\nunderfit", RED), (3, "depth 3\ngood", GREEN), (6, "depth 6\noverfit", RED)]):
        cx = X0 + 100 + k * 190
        mini_tree(d, cx, Y0 + 60, dep, c, 92)
        ctext(d, (cx, Y0 + 380), lab, F(22, "Bold"), c)

def dg_vote(d, X0, Y0, X1, Y1, s):
    if s == 2:
        vals = [120, 135, 150]
    else:
        vals = ["Spam", "Not spam", "Spam"]
    for i, v in enumerate(vals):
        cx = X0 + 100 + i * 190
        mini_tree(d, cx, Y0 + 40, 2, GREEN, 120)
        col = (RED if v == "Spam" else GREEN) if isinstance(v, str) else BLUE
        ctext(d, (cx, Y0 + 170), str(v) + ("k" if not isinstance(v, str) else ""), F(24, "Bold"), col)
        arrow(d, (cx, Y0 + 195), ((X0 + X1) / 2, Y0 + 290), MUTED, 3, 10)
    res = "average = 135k" if s == 2 else "vote 2/3 → SPAM"
    box(d, X0 + 150, Y0 + 300, X1 - 150, Y0 + 380, outline=YELLOW, width=3)
    ctext(d, ((X0 + X1) / 2, Y0 + 340), res, F(26, "Bold"), YELLOW)

def letters(d, x, y, arr, cols):
    for i, (c, col) in enumerate(zip(arr, cols)):
        box(d, x + i * 70, y, x + i * 70 + 60, y + 60, outline=col, width=3, r=10)
        ctext(d, (x + i * 70 + 30, y + 30), c, F(28, "Bold"), col)

def dg_bootstrap(d, X0, Y0, X1, Y1, s):
    ctext(d, (X0 + 20, Y0 + 20), "original data", F(20), MUTED, "lm")
    letters(d, X0 + 20, Y0 + 45, "ABCDE", [CYAN] * 5)
    ctext(d, (X0 + 20, Y0 + 150), "bootstrap sample (with replacement)", F(20), MUTED, "lm")
    letters(d, X0 + 20, Y0 + 175, "ABBDE", [CYAN, CYAN, YELLOW, CYAN, CYAN])
    ctext(d, (X0 + 380, Y0 + 205), "B twice!", F(20, "Bold"), YELLOW, "lm")
    if s >= 1:
        ctext(d, (X0 + 20, Y0 + 290), "≈ 63.2% picked  ·  ≈ 36.8% never", F(24, "Bold"), TXT, "lm")
    if s >= 2:
        letters(d, X0 + 20, Y0 + 340, "C", [ORANGE])
        ctext(d, (X0 + 100, Y0 + 370), "C = out-of-bag → test data for free", F(22, "Bold"), ORANGE, "lm")

def dg_forest(d, X0, Y0, X1, Y1, s):
    feats = [["Age", "Debt"], ["Income", "History"], ["Age", "Savings"], ["Debt", "Income"]]
    for i in range(4):
        cx = X0 + 75 + i * 145
        ctext(d, (cx, Y0 + 15), f"sample {i + 1}", F(16), MUTED)
        mini_tree(d, cx, Y0 + 45, 2, GREEN, 100)
        if s >= 1:
            for k, f in enumerate(feats[i]): ctext(d, (cx, Y0 + 170 + k * 26), f, F(16, "SemiBold"), CYAN)
        if s >= 2:
            ctext(d, (cx, Y0 + 245), ["Yes", "Yes", "No", "Yes"][i], F(22, "Bold"), GREEN if i != 2 else RED)
            arrow(d, (cx, Y0 + 265), ((X0 + X1) / 2, Y0 + 330), MUTED, 3, 10)
    if s >= 2:
        box(d, X0 + 130, Y0 + 335, X1 - 130, Y0 + 410, outline=YELLOW, width=3)
        ctext(d, ((X0 + X1) / 2, Y0 + 372), "forest says: YES", F(26, "Bold"), YELLOW)

DIAG = {k[3:]: v for k, v in globals().items() if k.startswith("dg_")}

# ---------------- frames ----------------
def base(chname, title, idx, total):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 6], fill=CYAN)
    ctext(d, (50, 42), chname.upper(), F(18, "Bold"), CYAN, "lm")
    ctext(d, (W - 50, 42), f"{idx}/{total}", F(18), MUTED, "rm")
    ctext(d, (50, 92), title, F(40, "Bold"), TXT, "lm")
    d.rectangle([50, 125, 130, 129], fill=ORANGE)
    # progress bar
    d.rectangle([0, H - 6, W * idx / total, H], fill=ORANGE)
    return im, d

def frame(ch, si, step):
    sc = ch["scenes"][si]
    im, d = base(ch["name"] + " · " + ch["title"], sc["title"], si + 1, len(ch["scenes"]))
    has = sc["diagram"] is not None
    bx0, bx1 = 50, (600 if has else 1230)
    y = 170
    for j, (b, _) in enumerate(sc["steps"][: step + 1]):
        if b is None: continue
        cur = j == step
        fs = 27 if has else 32
        lines = wrap(d, b, F(fs, "SemiBold" if cur else "Regular"), bx1 - bx0 - 50)
        hh = len(lines) * (fs + 10) + 24
        box(d, bx0, y, bx1, y + hh, fill=PANEL if cur else BG, outline=CYAN if cur else PANEL2, width=2)
        d.ellipse([bx0 + 16, y + 22, bx0 + 28, y + 34], fill=ORANGE if cur else MUTED)
        for k, ln in enumerate(lines):
            d.text((bx0 + 42, y + 12 + k * (fs + 10)), ln, font=F(fs, "SemiBold" if cur else "Regular"), fill=TXT if cur else MUTED)
        y += hh + 16
    if has:
        DIAG[sc["diagram"]](d, 650, 160, 1240, 690, step)
    return im

def title_frame(ch):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 6], fill=CYAN)
    ctext(d, (W / 2, 230), ch["name"].upper(), F(30, "Bold"), CYAN)
    lines = wrap(d, ch["title"], F(64, "Bold"), 1100)
    for k, l in enumerate(lines): ctext(d, (W / 2, 320 + k * 80), l, F(64, "Bold"), TXT)
    yy = 320 + len(lines) * 80 + 10
    d.rectangle([W / 2 - 60, yy, W / 2 + 60, yy + 5], fill=ORANGE)
    ctext(d, (W / 2, yy + 55), ch["subtitle"], F(28), MUTED)
    ctext(d, (W / 2, 660), "Machine Learning · simplified course", F(20), PANEL2)
    return im

def end_frame(ch):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 6], fill=CYAN)
    ctext(d, (W / 2, 300), "End of " + ch["name"], F(56, "Bold"), TXT)
    ctext(d, (W / 2, 390), "Now take the quiz on your study page ✓", F(30, "SemiBold"), ORANGE)
    return im
