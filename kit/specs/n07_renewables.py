# N7 太陽能、風能、水力｜格式：60 秒例題（選修：能量和能源的使用）
# 計算（Python 核對）：太陽常數 ≈ 1.37 kW m⁻²（大氣層外，垂直照射，地日平均距離）
#   地面 800 W m⁻² × 2 m² × 20% = 320 W ✓
#   風力 P = ½ρAv³η：ρ = 1.2 kg m⁻³、r = 40 m → A = π × 40² = 5027 m²、v = 10 m s⁻¹、η = 0.35 → 1.06 × 10⁶ W ✓；v 加倍 → × 8 ✓
#   水力 P = η(m/t)gh：2 × 10⁴ kg s⁻¹、h = 50 m、η = 0.8 → 7.85 × 10⁶ W ✓
def panel():
    it = [{'t': 'dot', 'c': [110, 90], 'r': 60, 'color': '#FFC93C'}]
    it += [{'t': 'arrow', 'a': [170 + i * 40, 120 + i * 10], 'b': [330 + i * 60, 300], 'color': '#F2A600', 'w': 6} for i in range(4)]
    it += [{'t': 'line', 'pts': [[300, 300], [720, 300], [780, 420], [360, 420]], 'close': True, 'fill': '#2C4594', 'w': 6, 'color': INK}]
    for k in range(1, 4):
        it += [{'t': 'line', 'pts': [[300 + k * 105, 300], [360 + k * 105, 420]], 'w': 3, 'color': '#9DB6FF'}]
    it += text(540, 480, '太陽能板 2 m²，效率 20%', 38)
    return it
PANEL = panel()
def turbine():
    it = [{'t': 'line', 'pts': [[440, 230], [460, 230], [480, 620], [420, 620]], 'close': True, 'fill': '#FFFFFF', 'w': 5, 'color': INK}]
    it += [{'t': 'arc', 'c': [450, 220], 'r': 190, 'a0': 0, 'a1': 359.9, 'color': '#8E96A8'}]
    it += [{'t': 'arrow', 'a': [450, 220], 'b': [632, 220], 'color': '#E2483D', 'w': 5, 'label': 'r = 40 m', 'lp': [0, -34], 'fs': 36}]
    it += [{'t': 'arrow', 'a': [30, 120 + i * 70], 'b': [200, 120 + i * 70], 'color': '#7FC8F8', 'w': 6} for i in range(4)]
    it += text(110, 90, 'v', 44, '#1F6FA8')
    return it
TUR = turbine()
BLADES = [{'t': 'line', 'pts': [[200, 200], [200, 30], [230, 180]], 'close': True, 'fill': '#FFFFFF', 'w': 5, 'color': INK},
          {'t': 'line', 'pts': [[200, 200], [347, 285], [190, 235]], 'close': True, 'fill': '#FFFFFF', 'w': 5, 'color': INK},
          {'t': 'line', 'pts': [[200, 200], [53, 285], [180, 185]], 'close': True, 'fill': '#FFFFFF', 'w': 5, 'color': INK},
          {'t': 'dot', 'c': [200, 200], 'r': 22, 'color': '#AEB6C8'}]
DAM = [{'t': 'line', 'pts': [[40, 80], [380, 80], [380, 520], [40, 520]], 'close': True, 'fill': '#7FC8F8', 'w': 0},
       {'t': 'line', 'pts': [[380, 40], [470, 40], [560, 520], [380, 520]], 'close': True, 'fill': '#AEB6C8', 'w': 6, 'color': INK},
       {'t': 'line', 'pts': [[400, 440], [640, 440], [640, 500], [400, 500]], 'close': True, 'fill': '#4A6FD8', 'w': 4, 'color': INK},
       {'t': 'dot', 'c': [700, 470], 'r': 60, 'color': '#3FAE6B'},
       {'t': 'arrow', 'a': [20, 90], 'b': [20, 510], 'color': '#E2483D', 'w': 6, 'label': 'h = 50 m', 'lp': [90, 0], 'fs': 36},
       {'t': 'arrow', 'a': [20, 510], 'b': [20, 90], 'color': '#E2483D', 'w': 6}] + text(700, 485, '發電機', 32, '#fff') + text(210, 300, '勢能', 44, '#1F6FA8')

V = dict(slug='n07_renewables', title='太陽能、風能與水力發電', src='能量和能源的使用', badge='DSE 物理 選修',
         say_map={'ρAv': 'rho A V', 'ρ': 'rho', 'η': 'eta', 'πr²': 'pi r 平方', 'MW': '兆瓦', 'PN': 'P N'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='風速加倍，發電多八倍？',
    cues=[{'id': 'a', 'text': '風速加倍，風車發電點解多八倍？'},
          {'id': 'b', 'text': '太陽、風、水三條快計，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=640, bare=True, items=TUR, to='c-0.15'),
        D(340, 400, 400, w=400, h=400, bare=True, items=BLADES, m=['spin'], to='c-0.15'),
        S('× 8？', 430, 1060, 70, '#E2483D', '#fff', at='a@八倍', to='c-0.15', k='slam', r=-3),
        TEX(r'P=\tfrac12\rho Av^3\eta', 290, 1060, 100, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='solar', tag='太陽能', short='太陽', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '太陽常數係喺地日平均距離、大氣層外面，垂直照射每平方米每秒收到嘅輻射能，大約一點三七千瓦。'},
        {'id': 'b', 'text': '經過大氣層，地面大約剩八百瓦每平方米。'},
        {'id': 'c', 'text': '兩平方米、效率百分之二十嘅太陽能板，輸出三百二十瓦。'},
        {'id': 'd', 'text': '太陽能電池靠光子打出電子，PN 結嘅電場推動電流。'}],
  beats=[
   ('a', [S('太陽常數 ≈ 1.37 kW m⁻²（大氣層外）', 90, 350, 52, '#F2A600', '#2B2140'),
          D(90, 470, 900, w=900, h=520, bare=True, items=PANEL, at='b'),
          TEX(r'P=800\times2\times20\%=320\ \mathrm{W}', 150, 1020, 66, fg='#A3271F', at='c'),
          S('光子 → 電子 → PN 結推動電流', 190, 1200, 52, '#2C4594', '#fff', at='d@PN')])],
  card=dict(hd='【太陽能】', rows=[('太陽常數：', '<em>≈ 1.37 kW m⁻²</em>（大氣層外）'), ('輸出：', '強度 × 面積 × 效率'), ('電池：', '光子打出電子，<em>PN 結</em>推動電流')])),

 dict(file='wind', tag='風能', short='風能', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '每秒穿過風車嘅空氣質量係 ρ A v，', 'say': '每秒穿過風車嘅空氣質量係 rho A V，'},
        {'id': 'b', 'text': '動能係一半乘質量乘 v 平方，所以功率等於一半 ρ A v 立方，再乘效率。', 'say': '動能係一半乘質量乘 V 平方，所以功率等於一半 rho A V 立方，再乘效率。'},
        {'id': 'c', 'text': '葉半徑四十米，風速每秒十米，效率百分之三十五，輸出大約一點零六兆瓦。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=640, bare=True, items=TUR),
          D(340, 360, 400, w=400, h=400, bare=True, items=BLADES, m=['spin']),
          TEX(r'\frac{m}{t}=\rho Av', 660, 860, 70),
          TEX(r'P=\tfrac12\Big(\frac{m}{t}\Big)v^2\eta=\tfrac12\rho Av^3\eta', 110, 1000, 74, at='b'),
          TEX(r'P=\tfrac12(1.2)(\pi\times40^2)(10)^3(0.35)', 120, 1140, 58, at='c'),
          TEX(r'=1.06\times10^6\ \mathrm{W}', 330, 1250, 60, fg='#A3271F', at='c@一點零六')])],
  card=dict(hd='【風能】', rows=[('公式：', '<em>P = ½ρAv³η</em>'), ('面積：', '<em>A = πr²</em>（葉掃過）'), ('例：', '約 <em>1.06 MW</em>')])),

 dict(file='hydro', tag='陷阱＋水力', short='水力', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '陷阱：風速加倍，功率多八倍，因為係 v 立方；', 'say': '陷阱：風速加倍，功率多八倍，因為係 V 立方；'},
        {'id': 'b', 'text': '面積記住用 π r 平方。', 'say': '面積記住用 pi r 平方。'},
        {'id': 'c', 'text': '水力發電就係水嘅勢能變電能：每秒兩萬千克水由五十米落下，效率百分之八十，大約七點八五兆瓦。'}],
  beats=[
   ('a', [S('v × 2 → P × 2³ = 8', 290, 360, 62, '#E2483D', '#fff', k='slam'),
          S('A = πr²，唔好漏 π', 300, 480, 58, '#2B2140', '#FFD84D', at='b'),
          D(140, 590, 800, w=900, h=560, bare=True, items=DAM, at='c'),
          TEX(r'P=0.8\times(2\times10^4)\times9.81\times50', 100, 1150, 58, at='c@五十米'),
          TEX(r'=7.85\times10^6\ \mathrm{W}', 330, 1250, 60, fg='#A3271F', at='c@七點八五')])],
  card=dict(hd='【陷阱】', rows=[('風速：', 'v 加倍 → <em>P × 8</em>'), ('面積：', '<em>A = πr²</em>'), ('水力：', '<em>P = η(m/t)gh</em>')])),
]

V['ending'] = dict(
    say=['一，太陽常數大約一點三七千瓦每平方米；', '二，風力功率等於一半 ρAv 立方乘效率；', '三，水力靠勢能，P 等於效率乘每秒質量乘 g h。'],
    rows=[('太陽常數 <em>≈ 1.37 kW m⁻²</em>', '大氣層外'),
          ('<em>P = ½ρAv³η</em>', 'v 加倍 → × 8'),
          ('<em>P = η(m/t)gh</em>', '勢能 → 電能')],
    els=[D(40, 1480, 400, w=900, h=640, bare=True, items=TUR), TEX(r'P=\tfrac12\rho Av^3\eta', 520, 1520, 66)])
