# M2 近視、遠視、老花與矯正｜格式：圖像判讀（選修：醫學物理）
# 計算（Python 核對）：P = 1/f（f 用 m）
#   近視遠點 2.0 m：凹透鏡令 ∞ 成虛像喺 2.0 m → f = −2.0 m → P = −0.5 D ✓
#   遠視近點 100 cm：25 cm 物體成虛像喺 100 cm：1/f = 1/0.25 + 1/(−1.0) = 3 → P = +3 D、f = 33 cm ✓（實正虛負）
import math
CX, CY, R = 560, 280, 210
LX, RX = CX - R + 40, CX + R - 10
def eyeball(stretch=0):
    it = [{'t': 'arc', 'c': [CX + stretch / 2, CY], 'r': R + stretch / 2, 'a0': 0, 'a1': 359.9, 'color': INK},
          {'t': 'arc', 'c': [CX + stretch / 2, CY], 'r': R + stretch / 2 - 10, 'a0': -55, 'a1': 55, 'color': '#E2483D'}]
    pts = [[round(LX + 26 * math.cos(math.radians(a)), 1), round(CY + 90 * math.sin(math.radians(a)), 1)] for a in range(0, 361, 15)]
    return it + [{'t': 'line', 'pts': pts, 'close': True, 'fill': '#BFE6FF', 'w': 5, 'color': INK}]
def rays(fx, retina, src='far', glasses=None):
    it = []
    for dy in (-70, 70):
        if glasses:
            k = 1.3 if glasses == 'concave' else 0.7
            p = [[10, CY + dy], [170, CY + dy], [LX, CY + dy * k], [retina, CY]] if src == 'far' else [[40, CY], [170, CY + dy * 0.55], [LX, CY + dy * k * 0.9], [retina, CY]]
        else:
            start = [[10, CY + dy], [LX, CY + dy]] if src == 'far' else [[40, CY], [LX, CY + dy]]
            if fx < retina:
                ex = retina; ey = CY + (CY + dy - CY) * (fx - ex) / (fx - LX) * -1
                ey = CY - dy * (ex - fx) / (fx - LX)
                p = start + [[fx, CY], [ex, round(ey, 1)]]
            else:
                ey = CY + dy * (1 - (retina - LX) / (fx - LX))
                p = start + [[retina, round(ey, 1)]]
        it += [{'t': 'line', 'pts': p, 'w': 5, 'color': '#F2A600'}]
    if src == 'near':
        it += [{'t': 'dot', 'c': [40, CY], 'r': 12, 'color': '#E2483D'}]
    if fx and not glasses:
        it += [{'t': 'dot', 'c': [fx, CY], 'r': 10, 'color': '#E2483D'}]
    return it
def glass(kind):
    if kind == 'concave':
        pts = [[150, 160], [190, 160], [176, 280], [190, 400], [150, 400], [164, 280]]
    else:
        pts = [[170, 160], [195, 280], [170, 400], [145, 280]]
    return [{'t': 'line', 'pts': pts, 'close': True, 'fill': '#CDEBFF', 'w': 5, 'color': '#1F6FA8'}]
MYO = eyeball(40) + rays(RX - 100, RX + 40) + text(560, 560, '近視：焦點喺視網膜前', 40, '#A3271F')
HYP = eyeball() + rays(RX + 160, RX, 'near') + text(560, 560, '遠視：焦點喺視網膜後', 40, '#1F6FA8')
MYO_C = eyeball(40) + glass('concave') + rays(None, RX + 40, 'far', 'concave') + text(560, 560, '近視 ＋ 凹透鏡', 40, '#A3271F')
HYP_C = eyeball() + glass('convex') + rays(None, RX, 'near', 'convex') + text(560, 560, '遠視 ＋ 凸透鏡', 40, '#1F6FA8')

V = dict(slug='m02_defects', title='近視、遠視、老花與矯正', src='醫學物理', badge='DSE 物理 選修',
         say_map={'−0.5 D': '負零點五 D', '+3 D': '正三 D', '−0.50 D': '負零點五 D'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='−0.5 D 係咩意思？',
    cues=[{'id': 'a', 'text': '眼鏡度數負零點五 D 係咩意思？'},
          {'id': 'b', 'text': '近視、遠視、老花，'},
          {'id': 'c', 'text': '一條片幫你睇明。'}],
    beats=[('a', [
        D(90, 420, 900, w=900, h=600, bare=True, items=MYO, to='c-0.15'),
        S('−0.50 D？', 380, 1060, 66, '#E2483D', '#fff', at='a@負零點五', to='c-0.15', k='slam', r=-3),
        TEX(r'P=\frac{1}{f}', 400, 1030, 110, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='defect', tag='睇光線圖', short='缺陷', label='第一招', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '近視眼，眼球太長或者晶狀體太凸，遠處嘅光聚焦喺視網膜前面，遠點變近。'},
        {'id': 'b', 'text': '遠視眼啱啱相反，近處嘅光聚焦喺視網膜後面，近點變遠。'},
        {'id': 'c', 'text': '老花係年紀大，晶狀體變硬，調節能力下降，近點慢慢後退。'}],
  beats=[
   ('a', [D(90, 350, 900, w=900, h=600, bare=True, items=MYO, to='b-0.1'),
          D(90, 350, 900, w=900, h=600, bare=True, items=HYP, at='b', to='c-0.1'),
          S('近視：遠點近咗', 320, 1000, 58, '#A3271F', '#fff', at='a@遠點', to='c-0.1'),
          S('遠視：近點遠咗', 320, 1110, 58, '#1F6FA8', '#fff', at='b@近點', to='c-0.1'),
          S('老花：晶狀體變硬', 290, 500, 62, '#5B3FA8', '#fff', at='c'),
          S('調節力下降，近點後退', 250, 640, 58, '#2B2140', '#FFD84D', at='c@近點', k='slam')])],
  card=dict(hd='【缺陷】', rows=[('近視：', '焦點喺<em>前</em>，遠點近咗'), ('遠視：', '焦點喺<em>後</em>，近點遠咗'), ('老花：', '調節力下降，<em>近點後退</em>')])),

 dict(file='correct', tag='睇矯正', short='矯正', label='第二招', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '近視用凹透鏡，令光先發散，焦點後移到視網膜；'},
        {'id': 'b', 'text': '遠視用凸透鏡，令光先會聚。'},
        {'id': 'c', 'text': '鏡片光焦度等於一除焦距，焦距用米，單位係屈光度 D。凸透鏡係正，凹透鏡係負。'},
        {'id': 'd', 'text': '兩塊薄透鏡貼埋，光焦度大約可以相加。'}],
  beats=[
   ('a', [D(90, 350, 900, w=900, h=600, bare=True, items=MYO_C, to='b-0.1'),
          D(90, 350, 900, w=900, h=600, bare=True, items=HYP_C, at='b'),
          TEX(r'P=\frac{1}{f}\ \ (\mathrm{D})', 330, 990, 90, at='c'),
          S('凸 +｜凹 −', 400, 1140, 58, '#E2483D', '#fff', at='c@凸透鏡'),
          S('薄透鏡貼埋：P 相加', 290, 1250, 50, '#2B2140', '#FFD84D', at='d')])],
  card=dict(hd='【矯正】', rows=[('近視：', '<em>凹透鏡</em>（P < 0）'), ('遠視：', '<em>凸透鏡</em>（P > 0）'), ('光焦度：', '<em>P = 1/f</em>，單位 D')])),

 dict(file='calc', tag='計度數', short='度數', label='第三招', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '近視遠點兩米，眼鏡要將無限遠嘅物體成像喺兩米，所以焦距係負二米，光焦度負零點五 D。'},
        {'id': 'b', 'text': '遠視近點一百厘米，要將二十五厘米嘅書成虛像喺一百厘米，'},
        {'id': 'c', 'text': '一除焦距等於四減一，即係正三 D。'}],
  beats=[
   ('a', [S('近視：遠點 2.0 m', 300, 360, 58, '#A3271F', '#fff'),
          TEX(r'f=-2.0\ \mathrm{m}\ \Rightarrow\ P=\frac{1}{-2.0}=-0.5\ \mathrm{D}', 70, 480, 60),
          S('遠視：近點 100 cm', 300, 760, 58, '#1F6FA8', '#fff', at='b'),
          TEX(r'\frac{1}{f}=\frac{1}{0.25}+\frac{1}{-1.0}=3', 210, 880, 80, at='b@虛像'),
          TEX(r'P=+3\ \mathrm{D},\ \ f=33\ \mathrm{cm}', 200, 1090, 70, fg='#A3271F', at='c')])],
  card=dict(hd='【計度數】', rows=[('近視：', '<em>f = −遠點</em>'), ('遠視：', '<em>1/f = 1/0.25 − 1/近點</em>'), ('例：', '−0.5 D、+3 D')])),
]

V['ending'] = dict(
    say=['一，近視焦點喺前，遠視焦點喺後；', '二，近視凹透鏡，遠視凸透鏡；', '三，光焦度等於一除焦距，單位屈光度。'],
    rows=[('近視焦點喺<em>前</em>', '遠視焦點喺<em>後</em>'),
          ('近視<em>凹</em>，遠視<em>凸</em>', '老花：近點後退'),
          ('<em>P = 1/f</em>（D）', 'f 用米')],
    els=[D(40, 1490, 470, w=900, h=600, bare=True, items=MYO_C), D(540, 1490, 470, w=900, h=600, bare=True, items=HYP_C)])
