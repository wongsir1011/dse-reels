# E15 法拉第電磁感應定律｜格式：公式拆解（電和磁 → 電磁感應）
# 計算（Python 核對）：N = 200，A = 4.0 × 10⁻³ m²，B：0.50 T → 0，Δt = 0.10 s
#   ΔΦ = 0.50 × 4.0 × 10⁻³ = 2.0 × 10⁻³ Wb ✓；ε = NΔΦ ÷ Δt = 200 × 2.0 × 10⁻³ ÷ 0.10 = 4.0 V ✓
#   導體棒 ε = BLv = 0.50 × 0.20 × 3.0 = 0.30 V ✓
import math
def galvo(ang):
    a = math.radians(ang)
    return [{'t': 'arc', 'c': [700, 200], 'r': 110, 'a0': 30, 'a1': 150, 'color': '#2B2140'}, {'t': 'dot', 'c': [700, 200], 'r': 14, 'color': '#2B2140'},
            {'t': 'line', 'pts': [[700, 200], [round(700 + 100 * math.sin(a), 1), round(200 - 100 * math.cos(a), 1)]], 'w': 8, 'color': '#E2483D'},
            {'t': 'line', 'pts': [[560, 60], [840, 60], [840, 260], [560, 260]], 'close': True, 'w': 6, 'color': '#2B2140'}] + text(700, 300, '電流計', 38)
COIL = coil(120, 420, 380, 160, 6) + wire((120, 460), (120, 520), (700, 520), (700, 260)) + wire((420, 460), (420, 490), (660, 490), (660, 260))
MAG = magnet(-100, 380, 300, 90)
LOOP = [{'t': 'line', 'pts': [[150, 40], [750, 40], [750, 440], [150, 440]], 'close': True, 'fill': '#F3EEFF', 'w': 10, 'color': '#C98A4B'}] + \
       bfield(230, 110, 680, 380, 112) + text(450, 520, 'Φ = BA', 60, '#5B3FA8') + text(790, 250, 'A', 56, '#A3271F', 'start')
ROD = [{'t': 'line', 'pts': [[40, 60], [860, 60], [860, 500], [40, 500]], 'close': True, 'fill': '#F3EEFF', 'w': 0}] + bfield(100, 110, 800, 460, 115) + \
      [{'t': 'line', 'pts': [[60, 120], [820, 120]], 'w': 8, 'color': '#5A5F73'}, {'t': 'line', 'pts': [[60, 440], [820, 440]], 'w': 8, 'color': '#5A5F73'}]
RODBAR = [{'t': 'line', 'pts': [[300, 100], [300, 460]], 'w': 18, 'color': '#C98A4B'}] + arrow((320, 280), (440, 280), '#E2483D', 9, 'v', [0, -24], 46) + \
         text(260, 290, 'L', 48, '#2B7A4B', 'end')

V = dict(slug='e15_faraday', title='法拉第電磁感應定律', src='電和磁', badge='DSE 物理',
         say_map={'NΔΦ': 'N delta phi', 'ΔΦ': 'delta phi', 'Φ': 'phi', 'BLv': 'B L V', 'BA': 'B A', 'ε': 'epsilon'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='磁鐵停咗，點解冇電？',
    cues=[{'id': 'a', 'text': '磁鐵插入線圈會有電流，'},
          {'id': 'b', 'text': '但係停咗唔郁就冇，點解？'},
          {'id': 'c', 'text': '公式、符號、快題，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=560, bare=True, items=COIL + galvo(0), to='a@插入'),
        D(90, 380, 900, w=900, h=560, bare=True, items=COIL + galvo(45), at='a@插入', to='b@停咗'),
        D(90, 380, 900, w=900, h=560, bare=True, items=COIL + galvo(0), at='b@停咗', to='c-0.15'),
        D(90, 380, 900, w=900, h=560, bare=True, items=MAG, to='c-0.15', mv=[[330, 0, 'a', 1.0]]),
        S('停咗 → 冇電？', 330, 1010, 64, '#E2483D', '#fff', at='b@冇', to='c-0.15', k='slam', r=-3),
        TEX(r'\varepsilon=N\frac{\Delta\Phi}{\Delta t}', 360, 1060, 84, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，磁通量 Φ 等於 B 乘面積 A，單位韋伯。', 'say': '第一步，磁通量 phi 等於 B 乘面積 A，單位韋伯。'},
        {'id': 'b', 'text': '法拉第定律：感應電動勢等於匝數乘磁通量嘅變化率。'},
        {'id': 'c', 'text': '重點係變化：磁通量唔變，就冇感應電動勢。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=520, bare=True, items=LOOP),
          S('單位：韋伯 Wb', 340, 900, 56, '#2B2140', '#FFD84D', at='a@韋伯'),
          TEX(r'\varepsilon=N\frac{\Delta\Phi}{\Delta t}', 360, 1000, 90, at='b'),
          S('要「變」先有！', 340, 1200, 64, '#E2483D', '#fff', at='c@變化', k='slam', r=-2)])],
  card=dict(hd='【法拉第定律】', rows=[('磁通量：', 'Φ = BA（Wb）'), ('公式：', 'ε = NΔΦ ÷ Δt'), ('重點：', '磁通量要<em>變</em>先有')])),

 dict(file='symbols', tag='點樣加大', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，點樣令感應電動勢大啲？磁鐵郁快啲、線圈匝數多啲、磁鐵強啲。'},
        {'id': 'b', 'text': '另一個情況：一條導體棒切割磁場線，ε 等於 BLv。', 'say': '另一個情況：一條導體棒切割磁場線，epsilon 等於 B L V。'},
        {'id': 'c', 'text': '零點五特斯拉、二十厘米長、三米每秒，就係零點三伏特。'}],
  beats=[
   ('a', [S('郁快啲：Δt ↓', 150, 370, 56, '#E2483D', '#fff', at='a@郁快', k='slam'),
          S('匝數多', 640, 370, 56, '#1F6FA8', '#fff', at='a@匝數', k='slam'),
          S('磁鐵強', 400, 480, 56, '#5B3FA8', '#fff', at='a@強啲', k='slam'),
          D(90, 600, 900, w=900, h=560, bare=True, items=ROD, at='b'),
          D(90, 600, 900, w=900, h=560, bare=True, items=RODBAR, at='b', mv=[[260, 0, 'b', 2.5]]),
          TEX(r'\varepsilon=BLv=(0.50)(0.20)(3.0)=0.30\ \mathrm{V}', 90, 1210, 56, fg='#A3271F', at='c')])],
  card=dict(hd='【點樣加大】', rows=[('速度：', '郁快啲（Δt ↓）'), ('線圈：', '匝數多、磁場強'), ('導體棒：', '<em>ε = BLv</em>')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。磁通量變化等於零點五乘四乘十嘅負三次方，二乘十嘅負三次方韋伯。'},
        {'id': 'b', 'text': 'ε 等於二百乘二乘十嘅負三次方，除零點一秒，四伏特。', 'say': 'epsilon 等於二百乘二乘十嘅負三次方，除零點一秒，四伏特。'},
        {'id': 'c', 'text': '陷阱：唔好漏咗乘匝數 N。'}],
  beats=[
   ('a', [BX('<h3>快題</h3><em>200 匝</em>線圈，面積 4.0 × 10⁻³ m²，B 喺 <em>0.10 s</em> 內由 0.50 T 跌到 0。求 ε。', 50, 350, 980, style='font-size:44px'),
          TEX(r'\Delta\Phi=(0.50)(4.0\times10^{-3})=2.0\times10^{-3}\ \mathrm{Wb}', 60, 660, 48, at='a@磁通量'),
          TEX(r'\varepsilon=\frac{200\times2.0\times10^{-3}}{0.10}=4.0\ \mathrm{V}', 170, 800, 64, fg='#A3271F', at='b'),
          S('唔好漏 N！', 380, 1020, 66, '#E2483D', '#fff', at='c@匝數', k='slam', r=-2)])],
  card=dict(hd='【快題】', rows=[('磁通量變化：', 'ΔΦ = 2.0 × 10⁻³ Wb'), ('答案：', 'ε = <em>4.0 V</em>'), ('陷阱：', '<em>唔好漏 N</em>')])),
]

V['ending'] = dict(
    say=['一，磁通量 Φ 等於 BA；', '二，ε 等於 N 乘磁通量變化率，冇變化就冇電；', '三，導體棒切割磁場，ε 等於 BLv。'],
    rows=[('Φ = <em>BA</em>', '單位 Wb'),
          ('ε = <em>NΔΦ ÷ Δt</em>', '冇變化就冇電'),
          ('導體棒：<em>ε = BLv</em>', '切割磁場線')],
    els=[D(40, 1480, 460, w=900, h=520, bare=True, items=LOOP), TEX(r'\varepsilon=N\frac{\Delta\Phi}{\Delta t}', 600, 1490, 58)])
