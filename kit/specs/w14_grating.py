# W14 衍射光柵｜格式：60 秒例題（波動 → 光）
# 計算（Python 核對）：每 mm 500 條線 → d = 1 ÷ 500 mm = 2.0 × 10⁻⁶ m ✓；λ = 600 nm
#   n = 1：sin θ = 0.30 → 17.5° ✓；n = 2：0.60 → 36.9° ✓；n = 3：0.90 → 64.2° ✓；n = 4：1.20 > 1 ✗
#   最高級數 d ÷ λ = 3.33 → 3 ✓；光點總數 2 × 3 + 1 = 7 ✓
# 光點圖按真實角度畫（半徑 420 px）
import math
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
GX, GY, R = 450, 540, 420
TH = {n: math.degrees(math.asin(n * 600e-9 / 2.0e-6)) for n in (1, 2, 3)}
BASE = [{'t': 'arc', 'c': [GX, GY], 'r': R, 'a0': 0, 'a1': 180, 'color': '#8E96A8'},
        {'t': 'line', 'pts': [[GX - 90, GY], [GX + 90, GY]], 'w': 14, 'color': '#2B2140'},
        {'t': 'arrow', 'a': [GX, 600], 'b': [GX, GY + 8], 'color': '#E2483D', 'w': 10},
        {'t': 'text', 'x': GX + 180, 'y': GY + 46, 'text': '光柵', 'fs': 40}]
def spot(n, lab=True):
    out = []
    for sg in ((1, -1) if n else (1,)):
        a = math.radians(sg * (TH[n] if n else 0))
        x, y = GX + R * math.sin(a), GY - R * math.cos(a)
        out += [{'t': 'line', 'pts': [[GX, GY], [round(x, 1), round(y, 1)]], 'w': 4, 'color': '#E2483D', 'dash': True},
                {'t': 'dot', 'c': [round(x, 1), round(y, 1)], 'r': 22, 'color': '#FF5A4D'}]
        if lab:
            lx, ly = GX + (R + 52) * math.sin(a), GY - (R + 52) * math.cos(a)
            out.append({'t': 'text', 'x': round(lx, 1), 'y': round(ly + 14, 1), 'text': f'n = {sg * n}' if n else '0', 'fs': 36})
    return out
ANG = [{'t': 'line', 'pts': [[GX, GY], [GX, GY - R]], 'w': 3, 'color': '#2B2140', 'dash': True},
       {'t': 'arc', 'c': [GX, GY], 'r': 140, 'a0': 90 - TH[1], 'a1': 90, 'color': '#A3271F'}]
# CD（開場）
CD = [{'t': 'dot', 'c': [450, 300], 'r': 260, 'color': '#E8EBF4'}] + \
     [{'t': 'arc', 'c': [450, 300], 'r': r, 'a0': 20, 'a1': 75, 'color': c} for r, c in
      zip(range(110, 250, 18), ['#6C63FF', '#4A7DFF', '#3FCF9B', '#7BD63F', '#FFD84D', '#FF9F3D', '#FF4D3D', '#C23FAE'])] + \
     [{'t': 'dot', 'c': [450, 300], 'r': 40, 'color': '#FFFFFF'}]

V = dict(slug='w14_grating', title='衍射光柵', src='波動', badge='DSE 物理',
         say_map={'d sin θ = nλ': 'D sine theta 等於 N lambda', 'sin θ': 'sine theta', 'λ': 'lambda'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='CD 點解反出彩虹？',
    cues=[{'id': 'a', 'text': '一隻 CD，點解會反出彩虹色？'},
          {'id': 'b', 'text': '題目、列式、答案，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=600, bare=True, items=CD, to='c-0.15', m=['spin']),
        S('彩虹？', 600, 960, 66, '#E2483D', '#fff', at='a@彩虹', to='c-0.15', k='slam', r=-3),
        TEX(r'd\sin\theta=n\lambda', 330, 1060, 80, at='c', keep=True),
    ])])

QBOX = '<h3>例題</h3>光柵每 mm 有 <em>500 條線</em>，用 <em>600 nm</em> 嘅光垂直照射。<br>(a) 求一級光點嘅角度 (b) 最多見到幾多個光點？'

V['acts'] = [
 dict(file='question', tag='題目', short='題目', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，題目。衍射光柵，diffraction grating，就係好多條等距嘅縫。'},
        {'id': 'b', 'text': '每毫米五百條線，用六百納米嘅光垂直照射。'},
        {'id': 'c', 'text': '求一級光點嘅角度，同埋總共見到幾多個光點。'}],
  beats=[
   ('a', [BX(QBOX, 50, 340, 980, style='font-size:44px'),
          D(90, 690, 900, w=900, h=600, bare=True, items=BASE, at='a@好多條'),
          D(90, 690, 900, w=900, h=600, bare=True, items=spot(0, False) + spot(1, False) + spot(2, False) + spot(3, False), at='c@光點')])]),

 dict(file='solve', tag='畫圖列式', short='列式', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，公式係 d sin θ 等於 n λ。'},
        {'id': 'b', 'text': 'd 係相鄰兩條縫嘅距離，一除五百毫米，即係二乘十嘅負六次方米。'},
        {'id': 'c', 'text': '一級光點，sin θ 等於六百納米除 d，零點三，角度十七點五度。'},
        {'id': 'd', 'text': '二級係三十六點九度，三級係六十四點二度。'}],
  beats=[
   ('a', [TEX(r'd\sin\theta=n\lambda', 330, 350, 84),
          TEX(r'd=\frac{1}{500}\ \mathrm{mm}=2.0\times10^{-6}\ \mathrm{m}', 120, 500, 60, at='b'),
          D(90, 600, 900, w=900, h=600, bare=True, items=BASE + spot(0), at='c'),
          D(90, 600, 900, w=900, h=600, bare=True, items=spot(1) + ANG, at='c@十七點五'),
          TEX(r'\theta_1=17.5^\circ', 90, 1215, 54, fg='#A3271F', at='c@十七點五'),
          D(90, 600, 900, w=900, h=600, bare=True, items=spot(2), at='d@二級'),
          D(90, 600, 900, w=900, h=600, bare=True, items=spot(3), at='d@三級'),
          S('θ₂ = 36.9°｜θ₃ = 64.2°', 470, 1225, 48, '#5B3FA8', '#fff', at='d@三級')])],
  card=dict(hd='【列式】', rows=[('公式：', 'd sin θ = nλ'), ('d：', '1 ÷ 500 mm = <em>2.0 × 10⁻⁶ m</em>'), ('角度：', 'θ₁ = 17.5°，θ₂ = 36.9°，θ₃ = 64.2°')])),

 dict(file='answer', tag='陷阱＋答案', short='答案', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '去到四級，sin θ 等於一點二，大過一，冇可能，所以最高係三級。'},
        {'id': 'b', 'text': '陷阱一：每毫米五百條線唔係 d，要倒轉計。'},
        {'id': 'c', 'text': '陷阱二：數光點要計埋中央同兩邊，三加三加一，總共七個。'},
        {'id': 'd', 'text': 'CD 嘅細坑就好似光柵，唔同顏色波長唔同，角度唔同，所以散成彩虹。'}],
  beats=[
   ('a', [TEX(r'n=4:\ \sin\theta=1.2>1\ \times', 160, 350, 64, fg='#A3271F'),
          TEX(r'n\le\frac{d}{\lambda}=3.33\Rightarrow n_{\max}=3', 150, 480, 62, at='a@最高'),
          D(90, 600, 900, w=900, h=600, bare=True, items=BASE + spot(0) + spot(1) + spot(2) + spot(3)),
          S('d = 1 ÷ 線數', 330, 1225, 54, '#E2483D', '#fff', at='b@倒轉', to='c-0.1', k='slam'),
          S('2 × 3 + 1 = 7 個', 300, 1225, 60, '#2B2140', '#FFD84D', at='c@總共七個', to='d-0.1', k='slam'),
          S('唔同 λ → 唔同角度 → 彩虹', 140, 1225, 54, '#5B3FA8', '#fff', at='d@角度唔同', k='slam')])],
  card=dict(hd='【答案】', rows=[('(a)', 'θ₁ = <em>17.5°</em>'), ('最高級數：', 'n ≤ d ÷ λ = 3.33 → 3'), ('(b)', '2 × 3 + 1 = <em>7 個</em>'), ('陷阱：', 'd = 1 ÷ 線數')])),
]

V['ending'] = dict(
    say=['一，d sin θ 等於 n λ；', '二，d 等於線數倒數，記得轉米；', '三，sin θ 唔可以大過一，光點數要乘二再加一。'],
    rows=[('d sin θ = <em>nλ</em>', '每級光點嘅角度'),
          ('d = <em>1 ÷ 線數</em>', '記得轉做米'),
          ('sin θ ≤ 1；光點 = <em>2n + 1</em>', '呢題：7 個')],
    els=[D(40, 1470, 520, w=900, h=600, bare=True, items=BASE[:2] + spot(0, False) + spot(1, False) + spot(2, False) + spot(3, False)),
         TEX(r'd\sin\theta=n\lambda', 590, 1520, 54)])
