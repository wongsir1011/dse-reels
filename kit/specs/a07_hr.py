# A7 光度、斯特藩定律與 H-R 圖｜格式：圖像判讀（選修：天文和航天科學）
# 計算（Python 核對）：太陽 L = 4π(6.96e8)²(5.67e-8)(5800)⁴ = 3.9 × 10²⁶ W ✓
#   L = 100 L☉，T = ½ T☉ → R/R☉ = √(L/L☉) ÷ (T/T☉)² = 10 × 4 = 40 ✓；T × 2 → L × 16 ✓
# 黑體曲線（普朗克形狀，任意單位）：T = 3000、5800、10000 K；課程冇維恩定律 → 只講「峰值向短波長」定性
import math
def planck(T, lam_nm):
    l = lam_nm * 1e-9; return 1 / (l ** 5 * (math.exp(1.4388e-2 / (l * T)) - 1))
REF = planck(10000, 290)
BB = dict(x=[0, 2000], y=[0, 1.05], xt=[0, 500, 1000, 1500, 2000], yt=[0, 0.5, 1], xl='λ / nm', yl='強度（相對）')
def curve(T):
    return [[l, round(planck(T, l) / REF, 4)] for l in range(60, 2001, 20)]
# H-R 圖：自己畫（log L 縱軸、T 橫軸左熱右冷），diagram 900×640
def hx(T): return 820 - (math.log10(T) - math.log10(2500)) / (math.log10(40000) - math.log10(2500)) * 700
def hy(L): return 560 - (math.log10(L) + 4) / 10 * 520
HR = [{'t': 'line', 'pts': [[110, 30], [110, 580], [860, 580]], 'w': 5, 'color': '#2B2140'}] + \
     text(130, 14, '光度（太陽 = 1）', 36, anchor='start') + text(480, 655, '表面溫度 / K（左熱 → 右冷）', 40) + \
     [x for L in (1e-4, 1e-2, 1, 1e2, 1e4, 1e6) for x in text(100, hy(L) + 12, {1e-4: '10⁻⁴', 1e-2: '10⁻²', 1: '1', 1e2: '10²', 1e4: '10⁴', 1e6: '10⁶'}[L], 34, anchor='end')] + \
     [x for T in (30000, 10000, 6000, 3000) for x in text(hx(T), 605, f'{T}', 32)]
MS = [[round(hx(T), 1), round(hy((T / 5800) ** 6.5), 1)] for T in range(3000, 33001, 1000)]
HRMS = [{'t': 'line', 'pts': MS, 'w': 34, 'color': '#C9D3E8'}] + [{'t': 'dot', 'c': p, 'r': 8, 'color': c} for p, c in zip(MS[::4], ('#FF6A4D', '#FF9F3D', '#FFE97A', '#FFFFFF', '#CFE3FF', '#9EC2FF', '#7FA8FF', '#6C95FF'))] + \
       text(hx(12000) + 60, hy(80) - 10, '主序帶', 40, '#5B3FA8', 'start')
SUN = [{'t': 'dot', 'c': [round(hx(5800), 1), round(hy(1), 1)], 'r': 16, 'color': '#FFC93C'}] + text(hx(5800) + 30, hy(1) + 40, '太陽', 34, '#A3271F', 'start')
GIANT = [{'t': 'dot', 'c': [round(hx(3500), 1), round(hy(1e3), 1)], 'r': 30, 'color': '#FF6A4D'}] + text(hx(3500), hy(1e3) - 46, '巨星：冷但光 → 大', 34, '#A3271F')
WD = [{'t': 'dot', 'c': [round(hx(15000), 1), round(hy(1e-3), 1)], 'r': 9, 'color': '#CFE3FF'}] + text(hx(15000) + 20, hy(1e-3) + 40, '白矮星：熱但暗 → 細', 34, '#1F6FA8', 'start')
EX = [{'t': 'dot', 'c': [round(hx(2900), 1), round(hy(100), 1)], 'r': 22, 'color': '#E2483D'}] + text(hx(2900) - 30, hy(100) + 50, 'L = 100，T = ½', 32, '#A3271F', 'end')
ORION = [{'t': 'line', 'pts': [[0, 0], [900, 0], [900, 560], [0, 560]], 'close': True, 'fill': '#1E1A2E', 'w': 0},
         {'t': 'dot', 'c': [260, 140], 'r': 30, 'color': '#FF7A4D'}, {'t': 'dot', 'c': [640, 420], 'r': 26, 'color': '#BFD8FF'}] + \
        [{'t': 'dot', 'c': [x, y], 'r': 9, 'color': '#FFFFFF'} for x, y in ((400, 290), (450, 270), (500, 250), (620, 130), (290, 440))] + \
        text(260, 210, '參宿四：紅', 40, '#FFB59C') + text(640, 500, '參宿七：藍白', 40, '#CFE3FF')

V = dict(slug='a07_hr', title='光度、斯特藩定律與 H-R 圖', src='天文和航天科學', badge='DSE 物理 選修',
         say_map={'H-R': 'H R ', 'σ': 'sigma', '4πR²σT⁴': '四 pi R 平方 sigma T 四次方', 'OBAFGKM': 'O B A F G K M'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='星嘅顏色話俾你知乜嘢？',
    cues=[{'id': 'a', 'text': '星有紅有藍，顏色話俾你知乜嘢？'},
          {'id': 'b', 'text': '顏色、光度、H-R 圖，三招，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=560, bare=True, items=ORION, to='c-0.15'),
        TEX(r'L=4\pi R^2\sigma T^4', 272, 1040, 97, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='colour', tag='睇顏色', short='顏色', label='第一招', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一招，恆星好似黑體。表面溫度越高，輻射曲線越高，峰值越向短波長，'},
        {'id': 'b', 'text': '所以熱星偏藍白，冷星偏紅。'},
        {'id': 'c', 'text': '恆星光譜有吸收線，按溫度分成 O、B、A、F、G、K、M 七類，O 最熱，M 最冷，太陽係 G 類。'}],
  beats=[
   ('a', [G(90, 340, 900, **BB, curves=[{'pts': curve(10000), 'color': '#4A7DFF'}, {'pts': curve(5800), 'color': '#F2A600'}, {'pts': curve(3000), 'color': '#E2483D'}], draw=1.6,
            labels=[{'x': 560, 'y': 0.95, 'text': '10 000 K'}, {'x': 900, 'y': 0.2, 'text': '5800 K'}, {'x': 1500, 'y': 0.08, 'text': '3000 K'}]),
          S('越熱：越藍白、越光', 240, 1030, 56, '#4A7DFF', '#fff', at='b@熱星'),
          S('O B A F G K M', 300, 1150, 62, '#2B2140', '#FFD84D', at='c@七類', k='slam'),
          S('熱 → 冷；太陽 = G', 290, 1260, 52, '#E2483D', '#fff', at='c@太陽')])],
  card=dict(hd='【睇顏色】', rows=[('越熱：', '越<em>藍白</em>、越光'), ('越冷：', '越紅'), ('光譜類型：', '<em>O B A F G K M</em>（熱 → 冷）')])),

 dict(file='stefan', tag='斯特藩定律', short='斯特藩', label='第二招', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二招，光度係恆星每秒輻射出嘅總能量。'},
        {'id': 'b', 'text': '斯特藩定律：L 等於 4πR² σ T 四次方，4πR² 係表面積。', 'say': '斯特藩定律：L 等於四 pi R 平方，sigma T 四次方，四 pi R 平方係表面積。'},
        {'id': 'c', 'text': '溫度影響好大：同樣大小，溫度加倍，光度係十六倍。'},
        {'id': 'd', 'text': '代太陽數字，光度大約三點九乘十嘅二十六次方瓦特。'}],
  beats=[
   ('a', [S('光度 L：每秒總輻射能量', 200, 360, 56, '#2B2140', '#FFD84D'),
          TEX(r'L=4\pi R^2\sigma T^4', 268, 520, 100, at='b'),
          S('表面積 × 每單位面積 σT⁴', 190, 720, 52, '#5B3FA8', '#fff', at='b@表面積'),
          S('T × 2 → L × 16', 340, 850, 62, '#E2483D', '#fff', at='c@十六倍', k='slam'),
          TEX(r'L_\odot=4\pi(6.96\times10^8)^2\sigma(5800)^4', 130, 990, 56, at='d'),
          TEX(r'L_\odot\approx3.9\times10^{26}\ \mathrm{W}', 260, 1130, 72, fg='#A3271F', at='d@三點九')])],
  card=dict(hd='【斯特藩定律】', rows=[('公式：', 'L = 4πR²σT⁴'), ('每單位面積：', 'σT⁴'), ('溫度：', 'T × 2 → <em>L × 16</em>'), ('太陽：', 'L ≈ 3.9 × 10²⁶ W')])),

 dict(file='hr', tag='H-R 圖', short='H-R 圖', label='第三招', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三招，H-R 圖：縱軸係光度，以太陽做一；橫軸係表面溫度，留意左邊熱右邊冷。'},
        {'id': 'b', 'text': '大部分星喺主序帶。'},
        {'id': 'c', 'text': '右上角又冷又光，一定好大，係巨星；左下角又熱又暗，一定好細，係白矮星。'},
        {'id': 'd', 'text': '例如光度係太陽一百倍、溫度得一半，用斯特藩定律計，半徑係太陽四十倍。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=660, bare=True, items=HR + SUN),
          D(90, 340, 900, w=900, h=660, bare=True, items=HRMS, at='b'),
          D(90, 340, 900, w=900, h=660, bare=True, items=GIANT, at='c@巨星'),
          D(90, 340, 900, w=900, h=660, bare=True, items=WD, at='c@白矮星'),
          S('左熱右冷！', 380, 1040, 56, '#E2483D', '#fff', at='a@左邊熱', to='d-0.1', k='slam'),
          D(90, 340, 900, w=900, h=660, bare=True, items=EX, at='d'),
          TEX(r'\frac{R}{R_\odot}=\frac{\sqrt{L/L_\odot}}{(T/T_\odot)^2}=\frac{\sqrt{100}}{(1/2)^2}=40', 120, 1040, 52, fg='#A3271F', at='d@四十倍')])],
  card=dict(hd='【H-R 圖】', rows=[('軸：', 'y 光度（太陽 = 1）；x 溫度（<em>左熱右冷</em>）'), ('右上：', '冷但光 → <em>巨星</em>'), ('左下：', '熱但暗 → <em>白矮星</em>'), ('大細：', 'R/R☉ = √(L/L☉) ÷ (T/T☉)²')])),
]

V['ending'] = dict(
    say=['一，越熱越藍白，光譜 OBAFGKM；', '二，L 等於 4πR²σT⁴；', '三，H-R 圖溫度左熱右冷，右上大、左下細。'],
    rows=[('越熱越<em>藍白</em>', 'O B A F G K M'),
          ('L = <em>4πR²σT⁴</em>', 'T × 2 → L × 16'),
          ('H-R：<em>左熱右冷</em>', '右上巨星，左下白矮星')],
    els=[D(40, 1470, 480, w=900, h=660, bare=True, items=HR + HRMS + SUN), TEX(r'L=4\pi R^2\sigma T^4', 536, 1520, 62)])
