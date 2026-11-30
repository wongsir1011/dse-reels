# F9 力的分解與斜面｜格式：60 秒例題（力和運動 → 力和運動）
# 題目：5 kg 箱，30° 光滑斜面，g = 9.81 m s⁻²
#   W = 5 × 9.81 = 49.05 N ✓
#   沿斜面：mg sin30° = 24.525 ≈ 24.5 N ✓；垂直斜面：mg cos30° = 42.48 ≈ 42.5 N ✓ → R = 42.5 N
#   光滑：a = g sin30° = 4.905 ≈ 4.91 m s⁻² ✓（亦 = 24.525 ÷ 5 ✓）
# 圖：斜面底 (80,560)→(880,560)，30° → 頂高 800·tan30° = 461.9 px；箭咀比例 7 px/N
import math
TH = math.radians(30)
DW, DH = 960, 640
B0 = (80, 560); B1 = (880, 560); TOP = (880, 560 - 800 * math.tan(TH))
UP = (math.cos(TH), -math.sin(TH))          # up the slope (screen coords)
NO = (-math.sin(TH), -math.cos(TH))         # outward normal
P = (B0[0] + 0.5 * 800, B0[1] - 0.5 * 800 * math.tan(TH))   # contact point at mid-slope
BW, BH = 180, 130
C = (P[0] + NO[0] * BH / 2, P[1] + NO[1] * BH / 2)            # box centre
K = 7
W = 49.05; WS = W * math.sin(TH); WC = W * math.cos(TH)
r = lambda v: [round(v[0], 1), round(v[1], 1)]
end = lambda d, n: r((C[0] + d[0] * n * K, C[1] + d[1] * n * K))

SLOPE = [{'t': 'line', 'pts': [list(B0), list(B1), r(TOP)], 'fill': '#E9D3A8', 'close': True, 'w': 7},
         {'t': 'arc', 'c': list(B0), 'r': 90, 'a0': 0, 'a1': 30, 'label': '30°', 'fs': 36}]
BOX = {'t': 'box', 'c': r(C), 'w': BW, 'h': BH, 'rot': 30, 'text': '5 kg', 'fs': 44}
def tip(d, n): return end(d, n)
def lab(pt, dx, dy, t, c, fs=40): return {'t': 'text', 'x': pt[0] + dx, 'y': pt[1] + dy, 'text': t, 'color': c, 'fs': fs}
TW, TS, TC, TR = tip((0, 1), W), tip((-UP[0], -UP[1]), WS), tip((-NO[0], -NO[1]), WC), tip(NO, WC)
AW = [{'t': 'arrow', 'a': r(C), 'b': TW, 'color': '#E2483D', 'w': 12}, lab(TW, -130, -10, 'W = 49.05 N', '#E2483D', 36)]
AS = [{'t': 'arrow', 'a': r(C), 'b': TS, 'color': '#F2A600', 'w': 10, 'dash': True}, lab(TS, -60, 60, 'mg sin θ', '#B37A00')]
AC = [{'t': 'arrow', 'a': r(C), 'b': TC, 'color': '#8A5FD0', 'w': 10, 'dash': True}, lab(TC, 110, 10, 'mg cos θ', '#6A3FB0')]
AR = [{'t': 'arrow', 'a': r(C), 'b': TR, 'color': '#4A6FD8', 'w': 12}, lab(TR, -50, 40, 'R', '#4A6FD8', 48)]
THETA = {'t': 'arc', 'c': r(C), 'r': 120, 'a0': -90, 'a1': -60, 'color': '#2B2140', 'label': 'θ', 'fs': 40, 'lp': [4, 6]}
DX, DY = 60, 340

V = dict(slug='f09_incline', title='力的分解與斜面', src='力和運動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='sin 定 cos？一條例題拆晒',
    cues=[{'id': 'a', 'text': '斜面題，沿斜面用 sin 定 cos？'},
          {'id': 'b', 'text': '今日用一條例題拆解。'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        D(DX, DY, DW, w=DW, h=DH, bare=True, items=SLOPE + [BOX], to='c-0.15'),
        S('sin？', 140, 1030, 90, '#F2A600', '#fff', at='a@sin', to='c-0.15', k='slam', r=-6),
        S('cos？', 600, 1030, 90, '#8A5FD0', '#fff', at='a@cos', to='c-0.15', k='slam', r=5),
        A('crate', 720, 1080, 220, opt={'text': '5 kg'}, at='c', keep=True, m=['bob']),
    ])])

QBOX = ('<h3>例題</h3><em>5 kg</em> 箱放喺 <em>30°</em> 光滑斜面上（g = 9.81 m s⁻²）。求：'
        '<br>(a) 重量沿斜面嘅分量　(b) 支持力　(c) 加速度')

V['acts'] = [
 dict(file='question', tag='題目', short='題目', label='第一步', bg='linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', wipe='#2B7A4B',
  cues=[{'id': 'a', 'text': '第一步，題目。五千克嘅箱，放喺三十度光滑斜面，g 取九點八一。'},
        {'id': 'b', 'text': '求重量沿斜面嘅分量、支持力，同埋箱嘅加速度。'}],
  beats=[
   ('a', [BX(QBOX, 50, 340, 980, style='font-size:46px'),
          D(DX, 660, DW, w=DW, h=DH, bare=True, items=SLOPE + [BOX], at='a@箱'),
          S('光滑：冇摩擦', 560, 1180, 50, '#3FAE6B', '#fff', at='a@光滑', r=3)])]),

 dict(file='solve', tag='畫圖列式', short='列式', label='第二步', bg='linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', wipe='#2C4594',
  cues=[{'id': 'a', 'text': '第二步，畫圖列式。重量係五乘九點八一，四十九點零五牛頓。'},
        {'id': 'b', 'text': '沿斜面分量係 m g sin 三十度，大約二十四點五牛頓；'},
        {'id': 'c', 'text': '垂直斜面分量係 m g cos 三十度，大約四十二點五牛頓，'},
        {'id': 'd', 'text': '支持力同佢平衡，所以都係四十二點五牛頓。'}],
  beats=[
   ('a', [D(DX, DY, DW, w=DW, h=DH, bare=True, items=SLOPE + [BOX]),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=AW, at='a@重量'),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=AS, at='b@沿斜面'),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=AC, at='c@垂直'),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=AR, at='d@支持力'),
          TEX(r'W=mg=5(9.81)=49.05\ \mathrm{N}', 80, 1010, 58, at='a@四十九', to='b'),
          TEX(r'mg\sin30^\circ\approx24.5\ \mathrm{N}', 160, 1010, 62, fg='#B37A00', at='b@二十四'),
          TEX(r'mg\cos30^\circ\approx42.5\ \mathrm{N}', 160, 1160, 62, fg='#6A3FB0', at='c@四十二', to='d@支持力'),
          TEX(r'R=mg\cos30^\circ\approx42.5\ \mathrm{N}', 110, 1160, 62, fg='#2C4594', at='d@支持力')])]),

 dict(file='answer', tag='陷阱＋答案', short='答案', label='第三步', bg='linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)', wipe='#A3271F',
  cues=[{'id': 'a', 'text': '第三步，陷阱同答案。記法：沿斜面用 sin，垂直斜面用 cos，'},
        {'id': 'b', 'text': '因為重量同垂直斜面方向嘅夾角，正正等於斜面角。'},
        {'id': 'c', 'text': '光滑斜面，淨力就係二十四點五牛頓，加速度等於 g sin 三十度，大約四點九一米每二次方秒。'},
        {'id': 'd', 'text': '陷阱：支持力唔等於 m g！'}],
  beats=[
   ('a', [D(DX, DY, DW, w=DW, h=DH, bare=True, items=SLOPE + [BOX] + AW + AS + AC),
          S('沿斜面 → sin', 60, 1000, 58, '#F2A600', '#fff', at='a@sin', r=-3),
          S('垂直斜面 → cos', 540, 1000, 58, '#8A5FD0', '#fff', at='a@cos', r=3),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=[THETA], at='b@夾角'),
          S('夾角 θ ＝ 斜面角 30°', 200, 1160, 58, '#2B2140', '#FFD84D', at='b@斜面角', k='slam', to='c')]),
   ('c', [D(DX, DY, DW, w=DW, h=DH, bare=True, items=SLOPE),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=[BOX], mv=[[-round(UP[0] * 300), -round(UP[1] * 300), 'c@加速度', 2.4]]),
          TEX(r'a=g\sin30^\circ\approx4.91\ \mathrm{m\,s^{-2}}', 110, 1010, 64, fg='#2B7A4B', at='c@加速度'),
          S('R ≠ mg', 380, 1170, 72, '#E2483D', '#fff', at='d@唔等於', k='slam', r=-3),
          A('cross', 700, 1150, 120, at='d@唔等於+0.2', k='slam')])],
  card=dict(hd='【斜面題】', rows=[('沿斜面：', '<em>mg sin θ</em>（24.5 N）'), ('垂直斜面：', '<em>mg cos θ</em>（42.5 N）'),
                                 ('支持力：', 'R = mg cos θ（≠ mg）'), ('光滑斜面：', 'a = g sin θ ≈ <em>4.91 m s⁻²</em>')])),
]

V['ending'] = dict(
    say=['一，重量分解做沿斜面同垂直斜面；', '二，沿斜面用 sin，垂直斜面用 cos；', '三，支持力唔等於 m g。'],
    rows=[('重量<em>分解</em>', '沿斜面 ＋ 垂直斜面兩個分量'),
          ('沿斜面 <em>sin</em>，垂直 <em>cos</em>', 'W 同斜面法線夾角 ＝ 斜面角'),
          ('R ≠ mg', 'R = mg cos θ；光滑時 a = g sin θ')],
    els=[D(40, 1500, 420, w=DW, h=DH, bare=True, items=SLOPE[:1] + [BOX]),
         A('crate', 820, 1540, 180, opt={'text': '5 kg'}, m=['bob'])])
