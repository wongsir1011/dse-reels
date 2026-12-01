# E12 載流導體受力 F = BIL｜格式：公式拆解（電和磁 → 電磁學）
# 計算（Python 核對）：B = 0.20 T，I = 3.0 A，L = 0.50 m
#   垂直：F = 0.20 × 3.0 × 0.50 = 0.30 N ✓；θ = 30°：F = 0.30 × sin 30° = 0.15 N ✓；平行：F = 0 ✓
# 方向示意：B 入紙（×），I 向右 → 左手定則：F 向上 ✓
ROD = [{'t': 'line', 'pts': [[60, 280], [840, 280]], 'w': 18, 'color': '#C98A4B'}] + arrow((560, 240), (720, 240), '#E2483D', 8, 'I', [0, -18], 44)
FIELD = [{'t': 'line', 'pts': [[40, 40], [860, 40], [860, 520], [40, 520]], 'close': True, 'fill': '#F3EEFF', 'w': 0}] + bfield(110, 100, 800, 480, 115)
FROD = [{'t': 'line', 'pts': [[80, 300], [820, 300]], 'w': 18, 'color': '#C98A4B'}] + arrow((500, 255), (700, 255), '#E2483D', 8, 'I', [0, -20], 44) + \
       arrow((300, 280), (300, 110), '#3FAE6B', 12, 'F', [40, 0], 52) + text(780, 500, 'B（入紙）', 40, '#5B3FA8')
def angle_rod(deg):
    import math
    a = math.radians(deg); L = 340
    return [{'t': 'line', 'pts': [[round(450 - L * math.cos(a), 1), round(300 + L * math.sin(a), 1)], [round(450 + L * math.cos(a), 1), round(300 - L * math.sin(a), 1)]], 'w': 16, 'color': '#C98A4B'}]
FLAT = [x for y in (120, 300, 480) for x in arrow((60, y), (840, y), '#C9B8E8', 5)] + text(130, 70, 'B', 48, '#5B3FA8')
PAR = [{'t': 'line', 'pts': [[260, 40], [260, 520]], 'w': 14, 'color': '#C98A4B'}, {'t': 'line', 'pts': [[640, 40], [640, 520]], 'w': 14, 'color': '#C98A4B'}] + \
      arrow((220, 420), (220, 300), '#E2483D', 7, 'I', [-30, 0], 40) + arrow((600, 420), (600, 300), '#E2483D', 7, 'I', [-30, 0], 40) + \
      arrow((290, 200), (400, 200), '#3FAE6B', 10, 'F', [0, -22], 44) + arrow((610, 200), (500, 200), '#3FAE6B', 10, 'F', [0, -22], 44) + text(450, 590, '同向電流：相吸', 54, '#2B7A4B')
PARX = [{'t': 'line', 'pts': [[260, 40], [260, 520]], 'w': 14, 'color': '#C98A4B'}, {'t': 'line', 'pts': [[640, 40], [640, 520]], 'w': 14, 'color': '#C98A4B'}] + \
       arrow((220, 420), (220, 300), '#E2483D', 7, 'I', [-30, 0], 40) + arrow((600, 300), (600, 420), '#E2483D', 7, 'I', [-30, 0], 40) + \
       arrow((230, 200), (120, 200), '#A3271F', 10, 'F', [0, -22], 44) + arrow((670, 200), (780, 200), '#A3271F', 10, 'F', [0, -22], 44) + text(450, 590, '反向電流：相斥', 54, '#A3271F')

V = dict(slug='e12_bil', title='載流導體受力 F = BIL', src='電和磁', badge='DSE 物理',
         say_map={'BIL sin θ': 'B I L sine theta', 'sin θ': 'sine theta', 'BIL': 'B I L', 'F = BIL': 'F 等於 B I L'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='銅棒一通電點解會郁？',
    cues=[{'id': 'a', 'text': '一條銅棒放喺磁鐵中間，一通電點解會自己郁？'},
          {'id': 'b', 'text': '公式、方向、快題，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=560, bare=True, items=FIELD, to='c-0.15'),
        D(90, 400, 900, w=900, h=560, bare=True, items=ROD, to='c-0.15', mv=[[0, -170, 'a@通電', 0.5]]),
        S('自己郁？', 380, 1010, 66, '#E2483D', '#fff', at='a@自己郁', to='c-0.15', k='slam', r=-3),
        TEX(r'F=BIL\sin\theta', 330, 1080, 80, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，載流導體喺磁場入面受力，F 等於 BIL sin θ，'},
        {'id': 'b', 'text': 'θ 係電流同磁場之間嘅角度。', 'say': 'theta 係電流同磁場之間嘅角度。'},
        {'id': 'c', 'text': '垂直時力最大；電流同磁場平行，就完全冇力。'}],
  beats=[
   ('a', [TEX(r'F=BIL\sin\theta', 330, 350, 86, k='zoom'),
          D(90, 520, 900, w=900, h=600, bare=True, items=FLAT, at='b'),
          D(90, 520, 900, w=900, h=600, bare=True, items=angle_rod(30) + [{'t': 'arc', 'c': [450, 300], 'r': 120, 'a0': 0, 'a1': 30, 'label': 'θ', 'fs': 46}], at='b', to='c-0.1'),
          D(90, 520, 900, w=900, h=600, bare=True, items=angle_rod(90), at='c', to='c@平行'),
          S('垂直：最大', 360, 1170, 58, '#3FAE6B', '#fff', at='c', to='c@平行'),
          D(90, 520, 900, w=900, h=600, bare=True, items=angle_rod(0), at='c@平行'),
          S('平行：F = 0', 340, 1170, 58, '#E2483D', '#fff', at='c@平行', k='slam')])],
  card=dict(hd='【公式】', rows=[('公式：', 'F = BIL sin θ'), ('垂直：', 'F = BIL（<em>最大</em>）'), ('平行：', '<em>F = 0</em>')])),

 dict(file='direction', tag='方向', short='方向', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，方向用弗林明左手定則：食指指磁場，中指指電流，拇指就係力。'},
        {'id': 'b', 'text': '兩條平行導線，電流同方向會互相吸引，'},
        {'id': 'c', 'text': '反方向會互相排斥，記住同磁極嘅同極相斥剛好倒轉。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=560, bare=True, items=FIELD + FROD),
          S('左手：食指 B｜中指 I｜拇指 F', 110, 950, 54, '#2B2140', '#FFD84D', at='a@食指')]),
   ('b', [D(90, 340, 900, w=900, h=620, bare=True, items=PAR, to='c-0.1'),
          D(90, 340, 900, w=900, h=620, bare=True, items=PARX, at='c'),
          S('同向相吸｜反向相斥', 250, 1030, 58, '#5B3FA8', '#fff', at='c@剛好倒轉', k='slam', r=-2)])],
  card=dict(hd='【方向】', rows=[('左手定則：', '食指 B、中指 I、<em>拇指 F</em>'), ('平行導線：', '<em>同向相吸</em>'), ('', '反向相斥')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。垂直時，F 等於零點二乘三乘零點五，零點三牛頓。'},
        {'id': 'b', 'text': '成三十度，再乘 sin 三十度，即係零點一五牛頓。', 'say': '成三十度，再乘 sine 三十度，即係零點一五牛頓。'},
        {'id': 'c', 'text': '陷阱：L 係喺磁場入面嗰段長度，唔係成條電線。'}],
  beats=[
   ('a', [BX('<h3>快題</h3>0.50 m 導線，電流 <em>3.0 A</em>，放喺 <em>0.20 T</em> 磁場。<br>求垂直同成 30° 時嘅力。', 50, 350, 980, style='font-size:44px'),
          TEX(r'F=(0.20)(3.0)(0.50)=0.30\ \mathrm{N}', 150, 660, 62, at='a@零點二'),
          TEX(r'F=0.30\times\sin30^\circ=0.15\ \mathrm{N}', 160, 810, 62, fg='#A3271F', at='b'),
          S('L = 喺磁場入面嗰段', 270, 1000, 60, '#E2483D', '#fff', at='c@磁場入面', k='slam', r=-2)])],
  card=dict(hd='【快題】', rows=[('垂直：', 'F = <em>0.30 N</em>'), ('30°：', 'F = 0.15 N'), ('陷阱：', 'L = <em>喺磁場入面</em>嗰段')])),
]

V['ending'] = dict(
    say=['一，F 等於 BIL sin θ，平行冇力；', '二，左手定則：食指 B、中指 I、拇指 F；', '三，平行導線同向相吸。'],
    rows=[('F = <em>BIL sin θ</em>', '平行：F = 0'),
          ('左手：<em>食指 B、中指 I、拇指 F</em>', '電動機、喇叭都靠佢'),
          ('平行導線：<em>同向相吸</em>', '反向相斥')],
    els=[D(40, 1480, 460, w=900, h=560, bare=True, items=FIELD + FROD), TEX(r'F=BIL', 620, 1510, 66)])
