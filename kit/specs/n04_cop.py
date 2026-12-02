# N4 冷氣機與 COP｜格式：公式拆解（選修：能量和能源的使用）
# 計算（Python 核對）：製冷量 3.5 kW、輸入 1.0 kW → COP = 3.5 ✓；室外排熱 = 3.5 + 1.0 = 4.5 kW（能量守恆）✓
#   每日 8 h × 30 日 × 1.0 kW = 240 kWh → × $1.5 = $360 ✓（每度 $1.5 示意）
LOOP = [[200, 140], [700, 140], [700, 460], [200, 460]]
def cycle():
    it = [{'t': 'line', 'pts': [[40, 40], [430, 40], [430, 560], [40, 560]], 'close': True, 'fill': '#DCF2FF', 'w': 5, 'color': '#1F6FA8'},
          {'t': 'line', 'pts': [[470, 40], [860, 40], [860, 560], [470, 560]], 'close': True, 'fill': '#FFE3D8', 'w': 5, 'color': '#A3271F'}]
    it += [{'t': 'line', 'pts': LOOP, 'close': True, 'w': 10, 'color': '#8E96A8'}]
    it += [{'t': 'line', 'pts': [[150, 250], [250, 250], [250, 350], [150, 350]], 'close': True, 'fill': '#7FC8F8', 'w': 5, 'color': INK},
           {'t': 'line', 'pts': [[650, 250], [750, 250], [750, 350], [650, 350]], 'close': True, 'fill': '#FF9C8F', 'w': 5, 'color': INK},
           {'t': 'dot', 'c': [450, 140], 'r': 40, 'color': '#5A5F73'}, {'t': 'line', 'pts': [[425, 445], [475, 475]], 'w': 12, 'color': INK}]
    it += [{'t': 'arrow', 'a': [60, 300], 'b': [140, 300], 'color': '#E2483D', 'w': 8, 'label': '房間嘅熱', 'lp': [0, -40], 'fs': 34},
           {'t': 'arrow', 'a': [760, 300], 'b': [850, 300], 'color': '#E2483D', 'w': 8, 'label': '放熱', 'lp': [0, -40], 'fs': 34}]
    it += text(200, 405, '蒸發器', 42, '#1F6FA8') + text(220, 452, '雪種蒸發吸熱', 36, '#1F6FA8') + text(700, 405, '冷凝器', 42, '#A3271F') + text(680, 452, '雪種凝結放熱', 36, '#A3271F') + \
          text(450, 96, '壓縮機', 40) + text(450, 532, '膨脹閥', 40) + text(235, 85, '室內', 40, '#1F6FA8') + text(665, 85, '室外', 40, '#A3271F')
    return it
CYC = cycle()
REF = {'w': 900, 'h': 600, 'path': LOOP, 'closed': True, 'n': 14, 'speed': 150, 'color': '#4A6FD8', 'r': 10}
def energy():
    it = [{'t': 'line', 'pts': [[40, 60], [500, 60], [500, 160], [40, 160]], 'close': True, 'fill': '#4A6FD8', 'w': 5, 'color': INK}] + text(270, 124, '房間移走 3.5 kW', 40, '#fff')
    it += [{'t': 'line', 'pts': [[500, 60], [632, 60], [632, 160], [500, 160]], 'close': True, 'fill': '#F2A600', 'w': 5, 'color': INK}] + text(566, 124, '電 1.0', 36, '#fff')
    it += [{'t': 'arrow', 'a': [336, 170], 'b': [336, 250], 'color': INK, 'w': 6}]
    it += [{'t': 'line', 'pts': [[40, 260], [632, 260], [632, 360], [40, 360]], 'close': True, 'fill': '#E2483D', 'w': 5, 'color': INK}] + text(336, 324, '室外排熱 4.5 kW', 40, '#fff')
    return it
EN = energy()

V = dict(slug='n04_cop', title='冷氣機與 COP', src='能量和能源的使用', badge='DSE 物理 選修',
         say_map={'COP': 'C O P', 'kWh': '千瓦小時', 'kW': '千瓦'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='用 1 kW 電搬走 3.5 kW 熱？',
    cues=[{'id': 'a', 'text': '冷氣機用一千瓦電，就搬走三點五千瓦嘅熱？'},
          {'id': 'b', 'text': '由熱泵到 COP，'},
          {'id': 'c', 'text': '一條片幫你睇明。'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=600, bare=True, items=CYC, to='c-0.15'),
        DYN('flow', 90, 400, 900, 600, REF, to='c-0.15'),
        S('1 kW → 3.5 kW？', 330, 1060, 66, '#E2483D', '#fff', at='a@三點五', to='c-0.15', k='slam', r=-3),
        TEX(r'\mathrm{COP}=\frac{\text{製冷量}}{P_{\text{in}}}', 270, 1030, 96, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='pump', tag='熱泵原理', short='熱泵', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '熱本來由熱嘅地方流去凍嘅地方。'},
        {'id': 'b', 'text': '冷氣機係熱泵，逆住呢個方向搬熱。'},
        {'id': 'c', 'text': '雪種喺室內蒸發，吸收房間嘅熱；'},
        {'id': 'd', 'text': '壓縮機將佢壓縮，去到室外凝結，將熱放出去。'}],
  beats=[
   ('a', [S('熱 → 凍：自然方向', 280, 360, 58, '#2B2140', '#FFD84D', to='b-0.1'),
          D(90, 340, 900, w=900, h=600, bare=True, items=CYC, at='b'),
          DYN('flow', 90, 340, 900, 600, REF, at='b'),
          S('熱泵：逆向搬熱', 320, 1000, 60, '#E2483D', '#fff', at='b@逆住'),
          S('室內蒸發吸熱｜室外凝結放熱', 160, 1120, 52, '#5B3FA8', '#fff', at='d@凝結')])],
  card=dict(hd='【熱泵】', rows=[('作用：', '<em>逆住自然方向</em>搬熱'), ('室內：', '雪種<em>蒸發吸熱</em>'), ('室外：', '雪種<em>凝結放熱</em>')])),

 dict(file='formula', tag='公式', short='COP', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '製冷量係每秒由房間移走嘅熱，單位千瓦。'},
        {'id': 'b', 'text': '性能係數 COP，等於製冷量除輸入電功率。'},
        {'id': 'c', 'text': 'COP 可以大過一，因為冷氣機唔係將電變成冷，而係用電去搬熱。'},
        {'id': 'd', 'text': 'COP 越高越慳電。'}],
  beats=[
   ('a', [S('製冷量：每秒移走嘅熱（kW）', 160, 360, 56, '#4A6FD8', '#fff'),
          TEX(r'\mathrm{COP}=\frac{\text{製冷量}}{P_{\text{in}}}', 250, 500, 100, at='b'),
          S('COP > 1：用電搬熱，唔係變冷', 150, 800, 54, '#E2483D', '#fff', at='c'),
          S('COP 越高越慳電', 320, 920, 60, '#3FAE6B', '#fff', at='d', k='slam')])],
  card=dict(hd='【COP】', rows=[('製冷量：', '每秒移走嘅熱（kW）'), ('公式：', '<em>COP = 製冷量 ÷ 輸入功率</em>'), ('特點：', '可以 > 1，<em>越高越慳電</em>')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '一部冷氣機製冷量三點五千瓦，輸入一千瓦。COP 等於三點五。'},
        {'id': 'b', 'text': '每日開八個鐘，一個月三十日，用二百四十度電，電費三百六十蚊。'},
        {'id': 'c', 'text': '陷阱：室外機排出去嘅熱係三點五加一，即係四點五千瓦。'}],
  beats=[
   ('a', [BX('<h3>快題</h3>製冷量 <em>3.5 kW</em>，輸入 <em>1.0 kW</em>；每日 8 小時、30 日，每度 $1.5。', 50, 340, 980, style='font-size:44px'),
          TEX(r'\mathrm{COP}=\frac{3.5}{1.0}=3.5', 300, 620, 80),
          TEX(r'1.0\times8\times30=240\ \mathrm{kWh}\ \to\ \$360', 80, 790, 60, at='b'),
          D(200, 920, 680, w=680, h=400, bare=True, items=EN, at='c'),
          ])],
  card=dict(hd='【答案】', rows=[('COP：', '<em>3.5</em>'), ('電費：', '240 kWh × $1.5 = <em>$360</em>'), ('排熱：', '3.5 + 1.0 = <em>4.5 kW</em>')])),
]

V['ending'] = dict(
    say=['一，冷氣機係熱泵，逆向搬熱；', '二，COP 等於製冷量除輸入功率；', '三，室外排熱等於製冷量加輸入功率。'],
    rows=[('熱泵：<em>逆向搬熱</em>', '室內吸熱，室外放熱'),
          ('<em>COP = 製冷量 ÷ 輸入</em>', '越高越慳電'),
          ('排熱 = <em>製冷量 + 輸入</em>', '3.5 + 1.0 = 4.5 kW')],
    els=[D(40, 1480, 470, w=900, h=600, bare=True, items=CYC), D(540, 1500, 470, w=680, h=400, bare=True, items=EN)])
