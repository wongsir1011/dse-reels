# F13 能量守恆｜格式：60 秒例題（力和運動 → 功、能量和功率）
# 題目：30 kg 小朋友由 5.0 m 高滑梯頂由靜止滑落（g = 9.81 m s⁻²）
#   光滑：mgh = ½mv² → v = √(2 × 9.81 × 5) = 9.905 ≈ 9.90 m s⁻¹ ✓（同 m 無關）
#   實際 v = 8.0：PE = 30 × 9.81 × 5 = 1471.5 J；KE = ½ × 30 × 8² = 960 J；損失 511.5 ≈ 512 J ✓
# 能量條：1471.5 J ↔ 600 px（0.4077 px/J）：960 → 391 px，511.5 → 209 px ✓
import math
BG = ['linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#2B7A4B', '#2C4594', '#A3271F']

def slide(x0, x1, top, bot, curved=True, n=24):
    pts = []
    for i in range(n + 1):
        u = i / n
        y = top + (bot - top) * ((1 - math.cos(math.pi * u)) / 2 if curved else u)
        pts.append([round(x0 + (x1 - x0) * u, 1), round(y, 1)])
    return pts

TOP, BOT = 120, 560                                   # 5.0 m ↔ 440 px
CURVE = slide(160, 780, TOP, BOT)
SLIDE = [{'t': 'line', 'pts': [[60, 600], [880, 600]], 'w': 8},
         {'t': 'line', 'pts': [[100, TOP], [160, TOP]], 'w': 14, 'color': '#E2483D'},
         {'t': 'line', 'pts': [[110, TOP], [110, 600]], 'w': 8, 'color': '#8E96A8'}, {'t': 'line', 'pts': [[150, TOP], [150, 600]], 'w': 8, 'color': '#8E96A8'}] + \
        [{'t': 'line', 'pts': [[110, y], [150, y]], 'w': 5, 'color': '#8E96A8'} for y in range(170, 600, 60)] + \
        [{'t': 'line', 'pts': CURVE + [[860, BOT]], 'w': 14, 'color': '#E2483D'}]
HDIM = [{'t': 'line', 'pts': [[40, TOP], [40, BOT]], 'color': '#2C4594', 'w': 5},
        {'t': 'text', 'x': 30, 'y': (TOP + BOT) / 2, 'text': '5.0 m', 'fs': 40, 'color': '#2C4594', 'anchor': 'end'}]
KID0 = {'t': 'dot', 'c': [150, TOP - 26], 'r': 26, 'color': '#FFD84D'}
LABELS = [{'t': 'text', 'x': 330, 'y': 90, 'text': 'PE = mgh，KE = 0', 'fs': 38, 'color': '#3FAE6B'},
          {'t': 'text', 'x': 620, 'y': 650, 'text': 'PE = 0，KE = ½mv²', 'fs': 38, 'color': '#E2483D'}]
# 波沿曲線滑：分四段 mv（每段由 CURVE 點計）
segs = [CURVE[0], CURVE[8], CURVE[13], CURVE[18], CURVE[24]]
def slide_mv(start, total):
    out, t = [], 0
    for i in range(4):
        dx, dy = segs[i + 1][0] - segs[i][0], segs[i + 1][1] - segs[i][1]
        out.append([round(dx), round(dy), f'{start}+{t:.2f}', total / 4]); t += total / 4
    return out

K = 600 / 1471.5
BARS = lambda: [{'t': 'line', 'pts': [[40, 80], [40 + 600, 80], [40 + 600, 160], [40, 160]], 'close': True, 'fill': '#3FAE6B', 'w': 5},
                {'t': 'text', 'x': 680, 'y': 132, 'text': 'PE 1471.5 J', 'fs': 38, 'color': '#2B7A4B', 'anchor': 'start'}]
BARS2 = [{'t': 'line', 'pts': [[40, 240], [40 + 960 * K, 240], [40 + 960 * K, 320], [40, 320]], 'close': True, 'fill': '#4A6FD8', 'w': 5},
         {'t': 'text', 'x': 40 + 960 * K / 2, 'y': 294, 'text': 'KE 960 J', 'fs': 40, 'color': '#fff'}]
BARS3 = [{'t': 'line', 'pts': [[40 + 960 * K, 240], [640, 240], [640, 320], [40 + 960 * K, 320]], 'close': True, 'fill': '#E2483D', 'w': 5},
         {'t': 'text', 'x': 680, 'y': 294, 'text': '熱同聲 512 J', 'fs': 38, 'color': '#A3271F', 'anchor': 'start'}]

V = dict(slug='f13_energy_conservation', title='能量守恆', src='力和運動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='滑梯例題：勢能變動能',
    cues=[{'id': 'a', 'text': '滑梯彎定直，去到底部個速率會唔會唔同？'},
          {'id': 'b', 'text': '今日用一條例題，講清楚能量守恆。'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 360, 900, w=900, h=620, bare=True, items=SLIDE, to='c-0.15'),
        D(90, 360, 900, w=900, h=620, bare=True, items=[KID0], mv=slide_mv('a', 2.2), to='c-0.15'),
        TX('？', 820, 340, 160, at='a@唔同', to='c-0.15', m=['sway']),
        S('能量守恆', 300, 1060, 84, '#3FAE6B', '#fff', at='b@能量守恆', to='c-0.15', k='slam', r=-3),
        A('coin', 760, 1080, 200, opt={'text': 'E', 'color': '#3FAE6B', 'glow': '#A8E6C0'}, at='c', keep=True, m=['float']),
    ])])

QBOX = ('<h3>例題</h3><em>30 kg</em> 小朋友由 <em>5.0 m</em> 高滑梯頂由靜止滑落（g = 9.81 m s⁻²）。'
        '<br>(a) 滑梯光滑，底部速率？<br>(b) 實際底部速率 8.0 m s⁻¹，摩擦損失幾多能量？')

V['acts'] = [
 dict(file='question', tag='題目', short='題目', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，題目。一個三十千克嘅小朋友，由五米高嘅滑梯頂由靜止滑落。'},
        {'id': 'b', 'text': '第一問：如果滑梯光滑，去到底部速率係幾多？'},
        {'id': 'c', 'text': '第二問：實際底部速率只係八米每秒，有幾多能量因為摩擦而損失？'}],
  beats=[
   ('a', [BX(QBOX, 50, 340, 980, style='font-size:44px'),
          D(160, 830, 700, w=900, h=620, bare=True, items=SLIDE + HDIM + [KID0], at='a@滑梯'),
          S('光滑：v = ？', 620, 840, 50, '#4A6FD8', '#fff', at='b@光滑', r=3),
          S('摩擦損失 = ？', 620, 950, 50, '#E2483D', '#fff', at='c@摩擦', r=-3)])]),

 dict(file='solve', tag='畫圖列式', short='列式', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，畫圖列式。光滑即係冇能量損失，頂部嘅重力勢能全部變成底部嘅動能。'},
        {'id': 'b', 'text': 'm g h 等於半 m v 二次方，兩邊個 m 消咗，'},
        {'id': 'c', 'text': 'v 等於開方二 g h，代入數字，大約九點九零米每秒。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=620, bare=True, items=SLIDE + HDIM),
          D(90, 340, 900, w=900, h=620, bare=True, items=LABELS[:1], at='a@勢能'),
          D(90, 340, 900, w=900, h=620, bare=True, items=[KID0], mv=slide_mv('a@全部', 2.0)),
          D(90, 340, 900, w=900, h=620, bare=True, items=LABELS[1:], at='a@動能'),
          TEX(r'mgh=\tfrac{1}{2}mv^2', 260, 990, 76, at='b'),
          TEX(r'v=\sqrt{2gh}=\sqrt{2(9.81)(5)}\approx9.90\ \mathrm{m\,s^{-1}}', 40, 1150, 54, fg='#2C4594', at='c')])]),

 dict(file='answer', tag='陷阱＋答案', short='答案', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，陷阱同答案。第一個陷阱：答案同質量無關，亦都同滑梯係彎定直無關，只睇垂直高度。'},
        {'id': 'b', 'text': '第二問：勢能損失係一千四百七十一點五焦耳，底部動能只得九百六十焦耳，'},
        {'id': 'c', 'text': '相差大約五百一十二焦耳，就係摩擦變成嘅熱同聲。'}],
  beats=[
   ('a', [D(40, 360, 500, w=900, h=620, bare=True, items=SLIDE),
          D(540, 360, 500, w=900, h=620, bare=True, items=[{'t': 'line', 'pts': [[60, 600], [880, 600]], 'w': 8},
                                                           {'t': 'line', 'pts': slide(160, 780, TOP, BOT, curved=False) + [[860, BOT]], 'w': 14, 'color': '#4A6FD8'},
                                                           {'t': 'line', 'pts': [[110, TOP], [110, 600]], 'w': 8, 'color': '#8E96A8'}, {'t': 'line', 'pts': [[150, TOP], [150, 600]], 'w': 8, 'color': '#8E96A8'}]),
          S('同質量無關', 80, 740, 58, '#2B2140', '#FFD84D', at='a@質量', r=-3),
          S('彎定直都一樣', 560, 740, 58, '#2B2140', '#FFD84D', at='a@彎定直', r=3),
          S('只睇垂直高度 h', 230, 880, 70, '#E2483D', '#fff', at='a@垂直高度', k='slam', to='b'),
          D(60, 860, 960, w=960, h=360, bare=True, items=BARS(), at='b@勢能'),
          D(60, 860, 960, w=960, h=360, bare=True, items=BARS2, at='b@動能'),
          D(60, 860, 960, w=960, h=360, bare=True, items=BARS3, at='c@相差'),
          TEX(r'1471.5-960\approx512\ \mathrm{J}', 230, 1210, 58, fg='#A3271F', at='c@五百一十二')])],
  card=dict(hd='【能量守恆】', rows=[('光滑：', 'mgh = ½mv²'), ('(a)：', 'v = √(2gh) ≈ <em>9.90 m s⁻¹</em>'),
                                    ('陷阱：', '同質量、路徑形狀<em>無關</em>'), ('(b)：', '1471.5 − 960 ≈ <em>512 J</em>')])),
]

V['ending'] = dict(
    say=['一，光滑時勢能全部變動能；', '二，到底速率只睇垂直高度，同質量無關；', '三，有摩擦就計勢能減動能，就係損失咗嘅能量。'],
    rows=[('光滑：<em>PE 全部變 KE</em>', 'mgh = ½mv² → v = √(2gh)'),
          ('只睇<em>垂直高度</em>', '同質量、滑梯彎定直無關'),
          ('損失 ＝ <em>PE − KE</em>', '1471.5 − 960 ≈ 512 J（熱同聲）')],
    els=[D(40, 1480, 420, w=900, h=620, bare=True, items=SLIDE),
         A('coin', 820, 1520, 180, opt={'text': 'E', 'color': '#3FAE6B', 'glow': '#A8E6C0'}, m=['float'])])
