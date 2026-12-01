# F11 力矩與重心｜格式：公式拆解（力和運動 → 力和運動）
# 計算（Python 核對）：扳手 30 × 0.25 = 7.5 N m ✓；斜 60°：30 × 0.25 × sin60° = 6.495 ≈ 6.50 N m ✓
#   米尺：支點 40 cm，0.5 N 喺 10 cm（距離 0.30 m，逆時針），重心 50 cm（距離 0.10 m，順時針）
#   0.5 × 0.30 = W × 0.10 → W = 1.5 N ✓
import math
BG = ['linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#2B7A4B', '#2C4594', '#A3271F']

# 扳手（diagram 900×560）：支點 P (150,210)，施力點 AP (750,210)，600 px = 0.25 m
P, AP = (150, 210), (750, 210)
NUT = {'t': 'line', 'pts': [[P[0] + 46 * math.cos(math.radians(a)), P[1] + 46 * math.sin(math.radians(a))] for a in range(0, 360, 60)], 'close': True, 'fill': '#B8BCC8', 'w': 6}
BAR = {'t': 'line', 'pts': [[P[0], P[1] - 22], [AP[0] + 30, AP[1] - 22], [AP[0] + 30, AP[1] + 22], [P[0], P[1] + 22]], 'close': True, 'fill': '#8E96A8', 'w': 6}
SPANNER = [BAR, NUT, {'t': 'dot', 'c': list(P), 'r': 12, 'color': '#2B2140', 'label': '支點', 'lp': [0, 70]}]
F_UP = {'t': 'arrow', 'a': list(AP), 'b': [AP[0], 30], 'color': '#E2483D', 'w': 12, 'label': 'F = 30 N', 'lp': [110, 0], 'fs': 40}
DIM = [{'t': 'line', 'pts': [[P[0], 300], [AP[0], 300]], 'color': '#2C4594', 'w': 5},
       {'t': 'line', 'pts': [[P[0], 280], [P[0], 320]], 'color': '#2C4594', 'w': 5}, {'t': 'line', 'pts': [[AP[0], 280], [AP[0], 320]], 'color': '#2C4594', 'w': 5},
       {'t': 'text', 'x': 450, 'y': 356, 'text': 'd = 0.25 m', 'fs': 42, 'color': '#2C4594'}]
# 斜 60° 推：方向 (cos60°, −sin60°)；垂足 F = AP + dir·((P−AP)·dir)
DX_, DY_ = math.cos(math.radians(60)), -math.sin(math.radians(60))
t = (P[0] - AP[0]) * DX_ + (P[1] - AP[1]) * DY_
FOOT = (AP[0] + DX_ * t, AP[1] + DY_ * t)                     # (600, 469.8) → |PF| = 519.6 px = 0.25 sin60° ✓
r1 = lambda v: [round(v[0], 1), round(v[1], 1)]
F_SLANT = [{'t': 'line', 'pts': [r1((FOOT[0] - DX_ * 60, FOOT[1] - DY_ * 60)), list(AP)], 'color': '#8E96A8', 'w': 4, 'dash': True},
           {'t': 'arrow', 'a': list(AP), 'b': r1((AP[0] + DX_ * 200, AP[1] + DY_ * 200)), 'color': '#E2483D', 'w': 12},
           {'t': 'text', 'x': 790, 'y': 40, 'text': '30 N', 'fs': 40, 'color': '#E2483D'},
           {'t': 'arc', 'c': list(AP), 'r': 80, 'a0': 0, 'a1': 60, 'label': '60°', 'fs': 36}]
PERP = [{'t': 'line', 'pts': [list(P), r1(FOOT)], 'color': '#2C4594', 'w': 6, 'dash': True},
        {'t': 'text', 'x': 330, 'y': 400, 'text': 'd = 0.25 sin 60°', 'fs': 38, 'color': '#2C4594'}]

# 米尺（diagram 900×420）：0–100 cm ↔ x 50–850（8 px/cm），尺面 y 150–186
X = lambda cm: 50 + 8 * cm
RULE = [{'t': 'line', 'pts': [[X(0), 150], [X(100), 150], [X(100), 186], [X(0), 186]], 'close': True, 'fill': '#F4D58A', 'w': 5}] + \
       [{'t': 'line', 'pts': [[X(c), 150], [X(c), 166 if c % 50 else 176]], 'w': 3} for c in range(0, 101, 10)] + \
       [{'t': 'text', 'x': X(c), 'y': 136, 'text': str(c), 'fs': 26} for c in (0, 10, 40, 50, 100)]
PIV = {'t': 'line', 'pts': [[X(40), 188], [X(40) - 36, 250], [X(40) + 36, 250]], 'close': True, 'fill': '#3FAE6B', 'w': 5}
HANG = [{'t': 'line', 'pts': [[X(10), 186], [X(10), 250]], 'w': 3}, {'t': 'box', 'c': [X(10), 280], 'w': 70, 'h': 60, 'color': '#8E96A8'},
        {'t': 'arrow', 'a': [X(10), 312], 'b': [X(10), 400], 'color': '#E2483D', 'w': 10}, {'t': 'text', 'x': X(10) + 80, 'y': 380, 'text': '0.5 N', 'fs': 38, 'color': '#E2483D'}]
WT = [{'t': 'arrow', 'a': [X(50), 168], 'b': [X(50), 330], 'color': '#4A6FD8', 'w': 12}, {'t': 'text', 'x': X(50) + 50, 'y': 320, 'text': 'W', 'fs': 48, 'color': '#4A6FD8'}]
RDIM = [{'t': 'line', 'pts': [[X(10), 70], [X(40), 70]], 'color': '#E2483D', 'w': 5}, {'t': 'text', 'x': X(25), 'y': 58, 'text': '0.30 m', 'fs': 34, 'color': '#E2483D'},
        {'t': 'line', 'pts': [[X(40), 100], [X(50), 100]], 'color': '#4A6FD8', 'w': 5}, {'t': 'text', 'x': X(45) + 60, 'y': 92, 'text': '0.10 m', 'fs': 34, 'color': '#4A6FD8'}]
CG = [{'t': 'dot', 'c': [X(50), 168], 'r': 14, 'color': '#E2483D', 'label': '重心', 'lp': [0, -40]}]

# 開場：門（俯視，diagram 900×420）：門鉸 (80,200) → 門邊 (820,200)
DOOR = [{'t': 'line', 'pts': [[60, 180], [840, 180], [840, 220], [60, 220]], 'close': True, 'fill': '#C98A4A', 'w': 6},
        {'t': 'dot', 'c': [70, 200], 'r': 18, 'color': '#2B2140', 'label': '門鉸', 'lp': [0, 64]}]

V = dict(slug='f11_moments', title='力矩與重心', src='力和運動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='門柄點解唔裝喺門鉸隔籬？',
    cues=[{'id': 'a', 'text': '點解門柄唔會裝喺門鉸隔籬？'},
          {'id': 'b', 'text': '因為推門靠嘅係力矩！'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=420, items=DOOR, to='c-0.15'),
        D(90, 380, 900, w=900, h=420, bare=True, items=[{'t': 'arrow', 'a': [170, 380], 'b': [170, 230], 'color': '#8E96A8', 'w': 12}], at='a@門鉸', to='c-0.15'),
        A('cross', 160, 830, 140, at='a@隔籬', to='c-0.15', k='slam'),
        D(90, 380, 900, w=900, h=420, bare=True, items=[{'t': 'arrow', 'a': [780, 400], 'b': [780, 230], 'color': '#E2483D', 'w': 14}], at='b', to='c-0.15'),
        A('tick', 800, 830, 140, at='b@力矩', to='c-0.15', k='slam'),
        S('力矩！', 380, 1060, 90, '#E2483D', '#fff', at='b@力矩', to='c-0.15', k='slam', r=-3),
        A('coin', 760, 1080, 200, opt={'text': '矩', 'color': '#3FAE6B', 'glow': '#A8E6C0'}, at='c', keep=True, m=['float']),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，公式。力矩，moment，等於力乘垂直距離，單位係牛頓米。'},
        {'id': 'b', 'text': '用三十牛頓推一個零點二五米長嘅扳手，力矩就係七點五牛頓米。'},
        {'id': 'c', 'text': '平衡嘅時候，順時針力矩總和，等於逆時針力矩總和，呢個叫力矩原理。'}],
  beats=[
   ('a', [TEX(r'\text{moment}=F\times d', 140, 380, 96, k='zoom'),
          S('力', 220, 560, 56, '#E2483D', '#fff', at='a@力乘'), S('垂直距離', 520, 560, 56, '#2C4594', '#fff', at='a@垂直距離'),
          S('單位：N m', 330, 700, 62, '#2B2140', '#FFD84D', at='a@牛頓米', k='slam', r=-2),
          D(90, 820, 900, w=900, h=420, bare=True, items=SPANNER + [F_UP] + DIM, at='b@扳手'),
          TEX(r'30\times0.25=7.5\ \mathrm{N\,m}', 230, 1240, 60, at='b@七點五', to='c')]),
   ('c', [D(90, 360, 900, w=900, h=420, bare=True, items=[
              {'t': 'line', 'pts': [[100, 230], [800, 230]], 'w': 18, 'color': '#C98A4A'},
              {'t': 'line', 'pts': [[450, 240], [400, 330], [500, 330]], 'close': True, 'fill': '#3FAE6B', 'w': 5},
              {'t': 'box', 'c': [170, 170], 'w': 110, 'h': 100, 'text': '2 N', 'fs': 36},
              {'t': 'box', 'c': [730, 170], 'w': 110, 'h': 100, 'text': '2 N', 'fs': 36},
              {'t': 'arc', 'c': [450, 230], 'r': 190, 'a0': 150, 'a1': 175, 'color': '#4A6FD8'},
              {'t': 'arc', 'c': [450, 230], 'r': 190, 'a0': 5, 'a1': 30, 'color': '#E2483D'},
              {'t': 'text', 'x': 170, 'y': 380, 'text': '逆時針', 'fs': 40, 'color': '#4A6FD8'},
              {'t': 'text', 'x': 730, 'y': 380, 'text': '順時針', 'fs': 40, 'color': '#E2483D'}]),
          S('Σ 順時針力矩 ＝ Σ 逆時針力矩', 60, 880, 58, '#2B2140', '#FFD84D', at='c@等於', k='slam', r=-1),
          S('力矩原理', 360, 1060, 70, '#3FAE6B', '#fff', at='c@力矩原理', k='slam', r=2)])],
  card=dict(hd='【力矩】', rows=[('力矩：', 'F × <em>垂直距離</em>'), ('單位：', 'N m（唔係 J）'), ('平衡：', '順時針 ＝ 逆時針')])),

 dict(file='symbols', tag='每個符號', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，每個符號。d 一定要係支點去力嘅作用線嘅垂直距離。'},
        {'id': 'b', 'text': '如果力斜住六十度推，垂直距離就係零點二五乘 sin 六十度，力矩跌到六點五零牛頓米。'},
        {'id': 'c', 'text': '重心就係重量嘅作用點，均勻米尺喺正中間。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=560, bare=True, items=SPANNER),
          D(90, 360, 900, w=900, h=560, bare=True, items=F_SLANT, at='a@作用線'),
          D(90, 360, 900, w=900, h=560, bare=True, items=PERP, at='a@垂直距離'),
          S('支點 → 作用線：垂直距離', 150, 960, 56, '#2C4594', '#fff', at='a@垂直距離', to='b@sin', k='slam', r=-2),
          TEX(r'd=0.25\sin60^\circ', 270, 960, 66, at='b@sin'),
          TEX(r'30\times0.25\sin60^\circ\approx6.50\ \mathrm{N\,m}', 120, 1120, 60, fg='#A3271F', at='b@六點五零')]),
   ('c', [D(90, 420, 900, w=900, h=420, bare=True, items=RULE + CG + WT),
          S('重心 ＝ 重量作用點', 220, 900, 66, '#E2483D', '#fff', at='c@重心', k='slam', r=-2),
          S('均勻米尺：50 cm', 300, 1060, 58, '#2B2140', '#FFD84D', at='c@正中間')])],
  card=dict(hd='【符號】', rows=[('d：', '支點到作用線嘅<em>垂直</em>距離'), ('斜住推：', 'd = r sin θ（6.50 N m）'),
                                 ('重心：', '重量作用點（均勻米尺喺中間）')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，快題。均勻米尺喺四十厘米平衡，十厘米位掛住零點五牛頓。'},
        {'id': 'b', 'text': '米尺自己嘅重量，作用喺五十厘米。'},
        {'id': 'c', 'text': '逆時針力矩係零點五乘零點三，順時針力矩係 W 乘零點一，兩邊相等，W 等於一點五牛頓。'},
        {'id': 'd', 'text': '陷阱：距離要由支點度起！'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=420, bare=True, items=RULE + [PIV]),
          D(90, 360, 900, w=900, h=420, bare=True, items=HANG, at='a@十厘米'),
          D(90, 360, 900, w=900, h=420, bare=True, items=WT, at='b@五十厘米'),
          D(90, 360, 900, w=900, h=420, bare=True, items=RDIM, at='c'),
          TEX(r'0.5\times0.30=W\times0.10', 180, 840, 66, at='c@兩邊相等'),
          TEX(r'W=1.5\ \mathrm{N}', 330, 990, 84, fg='#2B7A4B', at='c@一點五'),
          S('距離由支點度！', 290, 1170, 66, '#E2483D', '#fff', at='d@支點', k='slam', r=-3)])],
  card=dict(hd='【快題】', rows=[('距離：', '由<em>支點</em>度（0.30 m、0.10 m）'), ('米尺重量：', '作用喺重心（50 cm）'),
                                ('答案：', '0.5 × 0.30 = W × 0.10 → <em>W = 1.5 N</em>')])),
]

V['ending'] = dict(
    say=['一，力矩等於力乘垂直距離；', '二，平衡時順時針等於逆時針；', '三，距離由支點度，重量作用喺重心。'],
    rows=[('力矩 ＝ F × <em>垂直距離</em>', '單位 N m；斜住推 d = r sin θ'),
          ('平衡：<em>順時針 ＝ 逆時針</em>', '力矩原理'),
          ('距離由<em>支點</em>度', '重量作用喺重心；均勻米尺喺中間')],
    els=[D(40, 1480, 420, w=900, h=420, bare=True, items=RULE + [PIV]),
         A('coin', 820, 1520, 180, opt={'text': '矩', 'color': '#3FAE6B', 'glow': '#A8E6C0'}, m=['float'])])
