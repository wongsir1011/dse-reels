# N5 U 值與 OTTV｜格式：公式拆解（選修：能量和能源的使用）
# 計算（Python 核對）：磚牆 κ = 0.6 W m⁻¹ K⁻¹、d = 0.2 m → U = κ/d = 3.0 W m⁻² K⁻¹ ✓
#   A = 10 m²、室外 33 °C、室內 25 °C → P = UAΔT = 3.0 × 10 × 8 = 240 W ✓
#   OTTV：外殼 1000 m²、傳導 12 kW、太陽輻射 18 kW → (12 000 + 18 000) ÷ 1000 = 30 W m⁻² ✓
WALL = [{'t': 'line', 'pts': [[40, 40], [330, 40], [330, 460], [40, 460]], 'close': True, 'fill': '#FFE3D8', 'w': 0},
        {'t': 'line', 'pts': [[570, 40], [860, 40], [860, 460], [570, 460]], 'close': True, 'fill': '#DCF2FF', 'w': 0},
        {'t': 'line', 'pts': [[330, 40], [570, 40], [570, 460], [330, 460]], 'close': True, 'fill': '#C98A4B', 'w': 6, 'color': INK},
        {'t': 'arrow', 'a': [340, 500], 'b': [560, 500], 'color': INK, 'w': 5, 'label': 'd', 'lp': [0, 40], 'fs': 44},
        {'t': 'arrow', 'a': [560, 500], 'b': [340, 500], 'color': INK, 'w': 5}] + \
       text(185, 110, '熱面 Th', 44, '#A3271F') + text(185, 165, '室外 33 °C', 38, '#A3271F') + text(715, 110, '凍面 Tc', 44, '#1F6FA8') + text(715, 165, '室內 25 °C', 38, '#1F6FA8') + \
       text(450, 270, '面積 A', 42, '#fff')
HEAT = {'w': 900, 'h': 560, 'path': [[80, 330], [820, 330]], 'n': 9, 'speed': 160, 'color': '#E2483D', 'r': 12}
def building():
    it = [{'t': 'line', 'pts': [[260, 160], [640, 160], [640, 560], [260, 560]], 'close': True, 'fill': '#E7E2F4', 'w': 6, 'color': INK},
          {'t': 'line', 'pts': [[240, 160], [660, 160], [660, 130], [240, 130]], 'close': True, 'fill': '#8E96A8', 'w': 5, 'color': INK}]
    for r in range(3):
        for c in range(3):
            x, y = 300 + c * 115, 200 + r * 115
            it += [{'t': 'line', 'pts': [[x, y], [x + 80, y], [x + 80, y + 80], [x, y + 80]], 'close': True, 'fill': '#7FC8F8', 'w': 4, 'color': INK}]
    it += [{'t': 'dot', 'c': [100, 80], 'r': 50, 'color': '#FFC93C'}]
    it += [{'t': 'arrow', 'a': [150, 110], 'b': [290, 220], 'color': '#F2A600', 'w': 7, 'label': 'Ps 太陽輻射', 'lp': [-40, 60], 'fs': 34},
           {'t': 'arrow', 'a': [790, 360], 'b': [660, 360], 'color': '#E2483D', 'w': 7, 'label': 'Pc 傳導', 'lp': [20, -36], 'fs': 34}]
    it += text(450, 620, '外殼 AT：屋頂＋牆＋窗', 38)
    return it
BLD = building()

V = dict(slug='n05_uvalue', title='U 值與 OTTV', src='能量和能源的使用', badge='DSE 物理 選修',
         say_map={'OTTV': 'O T T V', 'κAΔT': 'kappa A delta T', 'κ': 'kappa', 'ΔT': 'delta T'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='玻璃幕牆點解特別食電？',
    cues=[{'id': 'a', 'text': '同樣開冷氣，點解玻璃幕牆大廈特別食電？'},
          {'id': 'b', 'text': '由 U 值到 OTTV，'},
          {'id': 'c', 'text': '一條片幫你睇明。'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=660, bare=True, items=BLD, to='c-0.15'),
        S('特別食電？', 360, 1080, 66, '#E2483D', '#fff', at='a@食電', to='c-0.15', k='slam', r=-3),
        TEX(r'\frac{Q}{t}=UA\Delta T', 330, 1030, 100, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='conduct', tag='傳導公式', short='傳導', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '熱經牆壁傳導，每秒傳過嘅熱，'},
        {'id': 'b', 'text': '等於導熱率 κ 乘面積乘溫差，再除厚度。', 'say': '等於導熱率 kappa 乘面積乘溫差，再除厚度。'},
        {'id': 'c', 'text': '面積越大、溫差越大、牆越薄，傳熱越快。'}],
  beats=[
   ('a', [D(90, 350, 900, w=900, h=560, bare=True, items=WALL),
          DYN('flow', 90, 350, 900, 560, HEAT),
          TEX(r'\frac{Q}{t}=\frac{\kappa A(T_h-T_c)}{d}', 220, 980, 92, at='b'),
          S('A ↑、ΔT ↑、d ↓ → 傳熱快', 230, 1210, 54, '#E2483D', '#fff', at='c', k='slam')])],
  card=dict(hd='【傳導】', rows=[('公式：', '<em>Q/t = κA(Th − Tc)/d</em>'), ('快：', 'A ↑、ΔT ↑'), ('慢：', '<em>d ↑</em>（牆厚）')])),

 dict(file='u', tag='U 值', short='U 值', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '將 κ 除 d 合埋，就係 U 值，單位瓦特每平方米每開爾文。', 'say': '將 kappa 除 d 合埋，就係 U 值，單位瓦特每平方米每開爾文。'},
        {'id': 'b', 'text': 'U 值越細，隔熱越好。'},
        {'id': 'c', 'text': '例如一幅磚牆，U 值三點零，面積十平方米，室外三十三度、室內二十五度，'},
        {'id': 'd', 'text': '每秒傳入二百四十焦耳。'}],
  beats=[
   ('a', [TEX(r'U=\frac{\kappa}{d}\ \ (\mathrm{W\,m^{-2}\,K^{-1}})', 150, 350, 84),
          TEX(r'\frac{Q}{t}=UA\Delta T', 320, 560, 90),
          S('U 越細，隔熱越好', 310, 790, 60, '#3FAE6B', '#fff', at='b'),
          TEX(r'U=\frac{0.6}{0.2}=3.0', 320, 920, 80, at='c'),
          TEX(r'P=3.0\times10\times8=240\ \mathrm{W}', 150, 1110, 70, fg='#A3271F', at='d')])],
  card=dict(hd='【U 值】', rows=[('定義：', '<em>U = κ/d</em>（W m⁻² K⁻¹）'), ('公式：', '<em>Q/t = UAΔT</em>'), ('判斷：', 'U 越細，隔熱越好')])),

 dict(file='ottv', tag='OTTV', short='OTTV', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '整幢大廈就用 OTTV，總熱傳遞值：'},
        {'id': 'b', 'text': '即係經外殼，包括屋頂、牆同窗，每單位面積嘅平均吸熱率，等於傳導吸熱加太陽輻射吸熱，再除外殼面積。'},
        {'id': 'c', 'text': 'OTTV 越低越慳電。'},
        {'id': 'd', 'text': '玻璃窗可以貼太陽控制膜，反射紅外線，減少太陽輻射吸熱。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=660, bare=True, items=BLD),
          TEX(r'\mathrm{OTTV}=\frac{P_c+P_s}{A_T}', 250, 1000, 90, at='b'),
          TEX(r'=\frac{12\,000+18\,000}{1000}=30\ \mathrm{W\,m^{-2}}', 130, 1170, 66, fg='#A3271F', at='c'),
          S('太陽控制膜：反射紅外線', 330, 345, 48, '#2B2140', '#FFD84D', at='d@太陽控制膜', k='slam')])],
  card=dict(hd='【OTTV】', rows=[('公式：', '<em>OTTV = (Pc + Ps) ÷ AT</em>'), ('外殼：', '屋頂、牆、窗'), ('改善：', '越低越好；<em>太陽控制膜</em>減 Ps')])),
]

V['ending'] = dict(
    say=['一，傳熱率等於 κAΔT 除 d；', '二，U 值等於 κ 除 d，越細越隔熱；', '三，OTTV 等於傳導加輻射吸熱除外殼面積。'],
    rows=[('<em>Q/t = κAΔT/d</em>', '牆厚傳熱慢'),
          ('<em>U = κ/d</em>', 'U 越細越隔熱'),
          ('<em>OTTV = (Pc + Ps)/AT</em>', '越低越慳電')],
    els=[D(40, 1490, 470, w=900, h=560, bare=True, items=WALL), D(560, 1470, 430, w=900, h=660, bare=True, items=BLD)])
