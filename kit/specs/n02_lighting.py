# N2 白熾燈、氣體放電燈、LED：光通量與照度｜格式：比較對決（選修：能量和能源的使用）
# 計算（Python 核對）：800 lm：白熾 60 W → 13 lm/W；慳電膽 13 W → 62 lm/W；LED 9 W → 89 lm/W ✓
#   點光源 800 lm、正下方 1.5 m：E = 800 ÷ (4π × 1.5²) = 28.3 lx ✓；3.0 m → 7.07 lx（¼）✓
#   斜照 60°、距離 2 m：E = 800 cos 60° ÷ (4π × 2²) = 7.96 lx ✓
import math
def bulb_icon(x, y, c, lab, sub):
    it = [{'t': 'dot', 'c': [x, y], 'r': 90, 'color': c}, {'t': 'line', 'pts': [[x - 40, y + 80], [x + 40, y + 80], [x + 40, y + 150], [x - 40, y + 150]], 'close': True, 'fill': '#AEB6C8', 'w': 5, 'color': INK}]
    return it + text(x, y + 210, lab, 42) + text(x, y + 262, sub, 40, '#A3271F')
BULBS = bulb_icon(150, 120, '#FFD27A', '白熾燈', '60 W') + bulb_icon(450, 120, '#FFF3B0', '慳電膽', '13 W') + bulb_icon(750, 120, '#E8F4FF', 'LED', '9 W')
INC = [{'t': 'dot', 'c': [150, 160], 'r': 120, 'color': '#FFE3A0'}, {'t': 'line', 'pts': [[90, 180], [110, 130], [130, 180], [150, 130], [170, 180], [190, 130], [210, 180]], 'w': 7, 'color': '#E2483D'}] + \
      text(150, 330, '燒熱鎢絲', 40) + text(150, 380, '大部分變熱', 36, '#A3271F')
CFL = [{'t': 'line', 'pts': [[340, 80], [560, 80], [560, 240], [340, 240]], 'close': True, 'fill': '#F4F0FF', 'w': 6, 'color': '#5B3FA8'},
       {'t': 'dot', 'c': [400, 160], 'r': 16, 'color': '#4A6FD8'}, {'t': 'arrow', 'a': [370, 120], 'b': [395, 150], 'color': '#4A6FD8', 'w': 4},
       {'t': 'arrow', 'a': [420, 160], 'b': [520, 100], 'color': '#7B3FD8', 'w': 5, 'dash': True}] + text(450, 330, '原子激發', 40) + text(450, 380, '紫外 → 熒光粉', 36, '#5B3FA8')
LEDI = [{'t': 'line', 'pts': [[660, 110], [840, 110]], 'w': 6, 'color': INK}, {'t': 'line', 'pts': [[660, 230], [840, 230]], 'w': 6, 'color': INK},
        {'t': 'arrow', 'a': [720, 112], 'b': [720, 226], 'color': '#E2483D', 'w': 6}, {'t': 'arrow', 'a': [730, 170], 'b': [840, 170], 'color': '#F2A600', 'w': 5, 'label': 'hf', 'lp': [0, -24], 'fs': 34}] + \
       text(750, 330, '電子跌能級', 40) + text(750, 380, '直接放光子', 36, '#1F6FA8')
def bars():
    it = [{'t': 'line', 'pts': [[100, 420], [860, 420]], 'w': 5, 'color': INK}]
    for x, v, c, lab in ((200, 13, '#E2483D', '白熾'), (450, 62, '#F2A600', '慳電膽'), (700, 89, '#3FAE6B', 'LED')):
        h = v * 4
        it += [{'t': 'line', 'pts': [[x - 70, 420], [x + 70, 420], [x + 70, 420 - h], [x - 70, 420 - h]], 'close': True, 'fill': c, 'w': 4, 'color': INK}]
        it += text(x, 400 - h, f'{v} lm/W', 40, c) + text(x, 470, lab, 40)
    return it
BARS = bars()
GEOM = [{'t': 'line', 'pts': [[100, 460], [820, 460]], 'w': 10, 'color': '#C98A4B'},
        {'t': 'dot', 'c': [300, 80], 'r': 34, 'color': '#FFD84D'},
        {'t': 'arrow', 'a': [300, 116], 'b': [300, 452], 'color': '#F2A600', 'w': 6, 'label': 'r = 1.5 m', 'lp': [-110, 0], 'fs': 36},
        {'t': 'arrow', 'a': [320, 110], 'b': [700, 452], 'color': '#E2483D', 'w': 6, 'dash': True},
        {'t': 'line', 'pts': [[700, 300], [700, 460]], 'w': 3, 'color': INK, 'dash': True},
        {'t': 'arc', 'c': [700, 460], 'r': 70, 'a0': 90, 'a1': 138, 'color': '#E2483D', 'label': 'θ', 'lp': [-30, -90]}] + text(460, 520, '枱面', 38, '#8A5A2B')
ER = dict(x=[0, 4], y=[0, 60], xt=[0, 1, 2, 3, 4], yt=[0, 20, 40, 60], xl='r / m', yl='E / lx')
ERC = {'pts': [[round(r, 2), round(800 / (4 * math.pi * r * r), 2)] for r in [1.05 + i * 0.05 for i in range(60)]], 'color': '#E2483D', 'w': 7}

V = dict(slug='n02_lighting', title='白熾燈、慳電膽、LED：光通量與照度', src='能量和能源的使用', badge='DSE 物理 選修',
         say_map={'lm/W': '流明每瓦', 'lm': '流明', 'lx': '勒克斯', 'Φ': 'phi', 'cos θ': 'cos theta', 'LED': 'L E D'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='一樣光，點解差咁多瓦？',
    cues=[{'id': 'a', 'text': '一樣咁光，點解有個燈用六十瓦，有個只用九瓦？'},
          {'id': 'b', 'text': '三種燈對決，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=420, bare=True, items=BULBS, to='c-0.15'),
        S('一樣 800 lm', 340, 900, 66, '#E2483D', '#fff', at='a@一樣', to='c-0.15', k='slam', r=-3),
        TEX(r'\text{光效}=\frac{\Phi}{P}', 300, 1030, 100, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='how', tag='點樣發光', short='發光', label='第一回合', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '白熾燈靠電流將鎢絲燒到好熱發光，大部分能量變咗熱。'},
        {'id': 'b', 'text': '氣體放電燈，例如慳電膽，電子撞擊氣體原子，原子被激發再放光，熒光粉將紫外光轉成可見光。'},
        {'id': 'c', 'text': 'LED 就係電子由高能級跌落低能級，直接放出光子。'}],
  beats=[
   ('a', [D(90, 400, 900, w=900, h=420, bare=True, items=INC),
          D(90, 400, 900, w=900, h=420, bare=True, items=CFL, at='b'),
          D(90, 400, 900, w=900, h=420, bare=True, items=LEDI, at='c'),
          S('熱 → 光 ／ 激發 → 光 ／ 能級 → 光', 110, 960, 50, '#2B2140', '#FFD84D', at='c@直接', k='slam')])],
  card=dict(hd='【點發光】', rows=[('白熾：', '燒熱鎢絲，<em>好多熱</em>'), ('放電燈：', '原子激發 → 熒光粉'), ('LED：', '電子<em>跌能級</em>放光子')])),

 dict(file='efficacy', tag='光通量同光效', short='光效', label='第二回合', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '光通量係光源每秒放出嘅光能，單位流明。'},
        {'id': 'b', 'text': '光效等於光通量除電功率。'},
        {'id': 'c', 'text': '同樣八百流明，白熾燈六十瓦，光效只有十三；慳電膽大約六十二；'},
        {'id': 'd', 'text': 'LED 大約八十九流明每瓦，最慳電。'}],
  beats=[
   ('a', [S('光通量 Φ：每秒光能（lm）', 160, 360, 58, '#4A6FD8', '#fff'),
          TEX(r'\text{光效}=\frac{\Phi}{P}\ \ (\mathrm{lm\,W^{-1}})', 160, 480, 84, at='b'),
          D(90, 720, 900, w=900, h=500, bare=True, items=BARS, at='c'),
          S('LED 最慳電', 380, 1250, 60, '#3FAE6B', '#fff', at='d', k='slam')])],
  card=dict(hd='【光效】', rows=[('光通量：', 'Φ，單位 <em>lm</em>'), ('光效：', '<em>Φ ÷ P</em>（lm/W）'), ('排名：', 'LED > 放電燈 > 白熾燈')])),

 dict(file='illum', tag='照度', short='照度', label='第三回合', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '照度係每單位面積收到嘅光通量，單位勒克斯。'},
        {'id': 'b', 'text': '點光源向四方八面發光，照度跟平方反比定律：'},
        {'id': 'c', 'text': '距離加倍，照度變四分之一。'},
        {'id': 'd', 'text': '光斜住照落去，要再乘 cos θ，即係蘭伯特餘弦定律。', 'say': '光斜住照落去，要再乘 cos theta，即係蘭伯特餘弦定律。'}],
  beats=[
   ('a', [TEX(r'E=\frac{\Phi}{A}=\frac{\Phi}{4\pi r^2}', 250, 340, 90),
          D(90, 560, 900, w=900, h=560, bare=True, items=GEOM, to='b-0.1'),
          G(80, 560, 920, **ER, curves=[ERC], draw=1.5, at='b', to='d-0.1', pts=[{'x': 1.5, 'y': 28.3, 'label': '28.3'}, {'x': 3, 'y': 7.07, 'label': '7.07'}]),
          S('r × 2 → E × ¼', 560, 700, 56, '#E2483D', '#fff', at='c', to='d-0.1', k='slam'),
          D(90, 560, 900, w=900, h=560, bare=True, items=GEOM, at='d'),
          TEX(r'E=\frac{\Phi\cos\theta}{4\pi r^2}', 260, 1150, 80, fg='#A3271F', at='d')])],
  card=dict(hd='【照度】', rows=[('定義：', 'E = Φ ÷ A（<em>lx</em>）'), ('平方反比：', '<em>E ∝ 1/r²</em>'), ('斜照：', '再乘 <em>cos θ</em>')])),
]

V['ending'] = dict(
    say=['一，白熾燈靠熱，LED 靠能級；', '二，光效等於流明除瓦；', '三，照度跟平方反比同餘弦定律。'],
    rows=[('白熾：<em>熱</em>；LED：<em>能級</em>', '放電燈：激發 + 熒光粉'),
          ('光效 = <em>Φ ÷ P</em>', 'LED 約 89 lm/W'),
          ('E = <em>Φcos θ ÷ 4πr²</em>', '距離加倍 → ¼')],
    els=[D(40, 1490, 470, w=900, h=500, bare=True, items=BARS), G(540, 1480, 470, **ER, curves=[ERC])])
