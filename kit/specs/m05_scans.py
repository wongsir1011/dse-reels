# M5 A 掃描 vs B 掃描｜格式：比較對決（選修：醫學物理）
# 計算（Python 核對）：軟組織 c = 1540 m s⁻¹；回波 65 μs → 深度 = ct/2 = 1540 × 65e-6 ÷ 2 = 0.050 m = 5.0 cm ✓
#   λ = c/f：3.5 MHz → 0.44 mm；7.5 MHz → 0.21 mm ✓
import math
def spikes():
    pk = [(0, 9), (20, 5), (65, 7), (90, 3)]
    pts = []
    for i in range(0, 1001):
        t = i * 0.1
        y = sum(h * math.exp(-((t - c) / 0.9) ** 2) for c, h in pk)
        pts.append([round(t, 1), round(y, 3)])
    return pts
AX = dict(x=[0, 100], y=[0, 10], xt=[0, 20, 40, 60, 80, 100], yt=[], xl='t / μs', yl='回波強度')
SP = {'pts': spikes(), 'color': '#4A6FD8', 'w': 5}
BODY = [{'t': 'line', 'pts': [[380, 30], [520, 30], [520, 120], [380, 120]], 'close': True, 'fill': '#AEB6C8', 'w': 5, 'color': INK},
        {'t': 'line', 'pts': [[40, 130], [860, 130], [860, 560], [40, 560]], 'close': True, 'fill': '#FFE3D8', 'w': 4, 'color': INK},
        {'t': 'line', 'pts': [[40, 220], [860, 220]], 'w': 4, 'color': '#A3271F', 'dash': True},
        {'t': 'line', 'pts': [[40, 420], [860, 420]], 'w': 5, 'color': '#A3271F'},
        {'t': 'arrow', 'a': [450, 125], 'b': [450, 545], 'color': '#7B3FD8', 'w': 8}] + \
       text(150, 205, '脂肪', 34, '#A3271F') + text(150, 405, '器官界面', 34, '#A3271F') + text(560, 330, '一條超聲波束', 36, '#5B3FA8', 'start')
def bscan():
    it = [{'t': 'line', 'pts': [[40, 30], [860, 30], [860, 600], [40, 600]], 'close': True, 'fill': '#1E1A2E', 'w': 0}]
    for a in range(-35, 36, 7):
        r = math.radians(a)
        it += [{'t': 'line', 'pts': [[450, 50], [round(450 + 520 * math.sin(r), 1), round(50 + 520 * math.cos(r), 1)]], 'w': 2, 'color': '#5A5F73'}]
    for k in range(36):
        t = 2 * math.pi * k / 36
        it += [{'t': 'dot', 'c': [round(450 + 170 * math.cos(t), 1), round(340 + 110 * math.sin(t), 1)], 'r': 9 if k % 3 else 13, 'color': '#FFFFFF' if k % 2 else '#C8C8C8'}]
    for k in range(14):
        t = 2 * math.pi * k / 14
        it += [{'t': 'dot', 'c': [round(470 + 60 * math.cos(t), 1), round(350 + 40 * math.sin(t), 1)], 'r': 7, 'color': '#9A9A9A'}]
    it += [{'t': 'line', 'pts': [[380, 20], [520, 20], [520, 60], [380, 60]], 'close': True, 'fill': '#AEB6C8', 'w': 4, 'color': INK}]
    it += [{'t': 'arrow', 'a': [280, 520], 'b': [620, 520], 'color': '#FFD84D', 'w': 5, 'label': '量大小', 'lp': [0, 40], 'fs': 36}]
    return it
BS = bscan()
TBL_HTML = THEAD('A 掃描', 'B 掃描', '#4A6FD8', '#E2483D') + TBL([('探頭', '一條光束', '一排探頭掃描'), ('顯示', '尖峰（t 對強度）', '<em>亮度</em> → 影像'), ('資料', '深度 = ct/2', '二維切面，量大小')])

V = dict(slug='m05_scans', title='A 掃描 vs B 掃描', src='醫學物理', badge='DSE 物理 選修',
         say_map={'ct/2': 'C T 除二', 'μs': '微秒', 'MHz': '兆赫'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='尖峰定影像？',
    cues=[{'id': 'a', 'text': '同樣係超聲波，點解一個係尖峰，一個係影像？'},
          {'id': 'b', 'text': 'A 掃描對 B 掃描，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        G(80, 400, 440, **AX, curves=[SP], draw=1.2, to='c-0.15'),
        D(560, 400, 440, w=900, h=640, bare=True, items=BS, at='a@影像', to='c-0.15'),
        S('尖峰？影像？', 330, 900, 66, '#E2483D', '#fff', at='a@影像', to='c-0.15', k='slam', r=-3),
        TEX(r'd=\frac{ct}{2}', 400, 1030, 110, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='ascan', tag='A 掃描', short='A 掃描', label='第一回合', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': 'A 掃描用一條超聲波束直射入身體。每遇到一個界面就有回波，喺顯示器上變成一個尖峰。'},
        {'id': 'b', 'text': '橫軸係時間，縱軸係回波強度。'},
        {'id': 'c', 'text': '深度等於聲速乘時間除二，因為一去一返。'},
        {'id': 'd', 'text': '例如回波六十五微秒，深度就係五厘米。'}],
  beats=[
   ('a', [D(140, 340, 800, w=900, h=580, bare=True, items=BODY, to='b-0.1'),
          G(80, 340, 920, **AX, curves=[SP], draw=1.4, at='b', pts=[{'x': 65, 'y': 7, 'label': '65 μs'}]),
          TEX(r'd=\frac{ct}{2}', 410, 1030, 80, at='c'),
          TEX(r'=\frac{1540\times65\times10^{-6}}{2}=5.0\ \mathrm{cm}', 150, 1180, 58, fg='#A3271F', at='d')])],
  card=dict(hd='【A 掃描】', rows=[('探頭：', '一條光束，顯示<em>尖峰</em>'), ('深度：', '<em>d = ct/2</em>（一去一返）'), ('例：', '65 μs → 5.0 cm')])),

 dict(file='bscan', tag='B 掃描', short='B 掃描', label='第二回合', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': 'B 掃描用一排探頭，喺唔同方向發射，'},
        {'id': 'b', 'text': '將每點嘅回波強度變成亮度，回波越強越光，砌成一幅二維切面影像。'},
        {'id': 'c', 'text': '可以喺影像上量度胎兒或者器官嘅大小。'}],
  beats=[
   ('a', [D(90, 350, 900, w=900, h=640, bare=True, items=BS),
          S('回波強 → 越光', 340, 1050, 60, '#E2483D', '#fff', at='b@越光'),
          S('二維切面，可量大小', 290, 1170, 58, '#2B2140', '#FFD84D', at='c', k='slam')])],
  card=dict(hd='【B 掃描】', rows=[('探頭：', '多個方向掃描'), ('顯示：', '回波強度 → <em>亮度</em>'), ('用途：', '<em>二維切面</em>，可量大小')])),

 dict(file='table', tag='對決表＋頻率', short='對決', label='第三回合', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '揀頻率要取捨：頻率越高，波長越短，解像度越好，但衰減大，穿透淺；'},
        {'id': 'b', 'text': '照深層器官用低頻，淺層用高頻。'},
        {'id': 'c', 'text': '超聲波冇電離輻射，適合孕婦，但係穿唔過骨頭同肺入面嘅空氣。'}],
  beats=[
   ('a', [BX(TBL_HTML, 50, 350, 980, style='font-size:44px'),
          S('高頻：清但淺', 160, 760, 58, '#E2483D', '#fff', at='a@解像度'),
          S('低頻：深但矇', 560, 760, 58, '#4A6FD8', '#fff', at='a@穿透淺'),
          TEX(r'3.5\ \mathrm{MHz}:\ \lambda=0.44\ \mathrm{mm}', 220, 880, 56, at='b'),
          TEX(r'7.5\ \mathrm{MHz}:\ \lambda=0.21\ \mathrm{mm}', 220, 970, 56, at='b'),
          S('冇電離輻射 ✓｜穿唔過骨同空氣 ✗', 120, 1090, 52, '#2B2140', '#FFD84D', at='c', k='slam')])],
  card=dict(hd='【對決】', rows=[('A：', '尖峰，<em>量深度</em>'), ('B：', '亮度，<em>二維影像</em>'), ('頻率：', '高頻清但淺；低頻深但矇')])),
]

V['ending'] = dict(
    say=['一，A 掃描用尖峰，深度等於 ct 除二；', '二，B 掃描將回波變亮度，砌成影像；', '三，高頻清但淺，低頻深但矇。'],
    rows=[('A：<em>尖峰</em>', 'd = ct/2'),
          ('B：<em>亮度</em> → 影像', '二維切面'),
          ('高頻<em>清但淺</em>', '低頻深但矇')],
    els=[G(40, 1490, 470, **AX, curves=[SP]), D(540, 1480, 470, w=900, h=640, bare=True, items=BS)])
