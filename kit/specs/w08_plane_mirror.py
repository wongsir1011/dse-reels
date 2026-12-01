# W8 光的反射與平面鏡成像｜格式：概念三幕（波動 → 光）
# 計算（Python 核對）：物距 1.5 m → 像距 1.5 m，人同像 3.0 m ✓；行前 0.5 m → 2 × 1.0 = 2.0 m ✓；全身鏡 1.70 ÷ 2 = 0.85 m ✓
import math
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
ray = lambda cx, cy, ang, L: [round(cx + L * math.cos(math.radians(ang)), 1), round(cy + L * math.sin(math.radians(ang)), 1)]
LAW = [{'t': 'line', 'pts': [[60, 440], [840, 440]], 'w': 12, 'color': '#8E96A8'},
       {'t': 'line', 'pts': [[450, 440], [450, 80]], 'w': 4, 'dash': True, 'color': '#2B2140'}, {'t': 'text', 'x': 450, 'y': 60, 'text': '法線', 'fs': 38},
       {'t': 'arrow', 'a': ray(450, 440, 235, 340), 'b': [450, 440], 'color': '#E2483D', 'w': 10},
       {'t': 'arrow', 'a': [450, 440], 'b': ray(450, 440, 305, 340), 'color': '#E2483D', 'w': 10},
       {'t': 'arc', 'c': [450, 440], 'r': 120, 'a0': 90, 'a1': 125, 'label': 'i', 'fs': 44},
       {'t': 'arc', 'c': [450, 440], 'r': 120, 'a0': 55, 'a1': 90, 'label': 'r', 'fs': 44}]
# 成像（diagram 900×560）：鏡 x = 450；物 O (250, 300)；像 I (650, 300)；眼 E (150, 120)
O, I, E = (250, 320), (650, 320), (140, 110)
MIR = [{'t': 'line', 'pts': [[450, 40], [450, 540]], 'w': 12, 'color': '#8E96A8'}, {'t': 'line', 'pts': [[462, 40], [462, 540]], 'w': 6, 'color': '#5A5F73', 'dash': True}]
OBJ = [{'t': 'arrow', 'a': [O[0], 420], 'b': [O[0], 220], 'color': '#E2483D', 'w': 12}, {'t': 'text', 'x': O[0] - 60, 'y': 330, 'text': '物', 'fs': 50}]
IMG = [{'t': 'arrow', 'a': [I[0], 420], 'b': [I[0], 220], 'color': '#E2483D', 'w': 10, 'dash': True}, {'t': 'text', 'x': I[0] + 60, 'y': 330, 'text': '像', 'fs': 50, 'color': '#A3271F'}]
# 由物頂 (250,220) 經鏡上兩點反射去眼附近
def refl_ray(yhit, eye):
    return [{'t': 'line', 'pts': [[250, 220], [450, yhit]], 'w': 5, 'color': '#F2A600'},
            {'t': 'arrow', 'a': [450, yhit], 'b': eye, 'color': '#F2A600', 'w': 6},
            {'t': 'line', 'pts': [[450, yhit], [650, 220]], 'w': 4, 'color': '#F2A600', 'dash': True}]
# 反射線方向：像頂 (650,220) → 鏡點 → 延長；兩條
def eye_pt(yhit, L=260):
    dx, dy = 450 - 650, yhit - 220; n = math.hypot(dx, dy); return [round(450 + dx / n * L, 1), round(yhit + dy / n * L, 1)]
RAYS = refl_ray(160, eye_pt(160)) + refl_ray(300, eye_pt(300))
DIST = [{'t': 'line', 'pts': [[250, 500], [450, 500]], 'w': 5, 'color': '#1F6FA8'}, {'t': 'text', 'x': 350, 'y': 490, 'text': '1.5 m', 'fs': 46, 'color': '#1F6FA8'},
        {'t': 'line', 'pts': [[450, 500], [650, 500]], 'w': 5, 'color': '#A3271F'}, {'t': 'text', 'x': 550, 'y': 490, 'text': '1.5 m', 'fs': 46, 'color': '#A3271F'}]

V = dict(slug='w08_plane_mirror', title='光的反射與平面鏡', src='波動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='救護車啲字點解倒轉寫？',
    cues=[{'id': 'a', 'text': '點解救護車車頭啲字要倒轉寫？'},
          {'id': 'b', 'text': '答案喺平面鏡！'},
          {'id': 'c', 'text': '三幕，一條片幫你睇明！'}],
    beats=[('a', [
        BX('<div style="font-family:HKBlack;font-size:110px;color:#E2483D;transform:scaleX(-1);text-align:center">AMBULANCE</div>', 60, 420, 960, to='b'),
        S('倒轉寫？', 400, 700, 66, '#2B2140', '#fff', at='a@倒轉', to='b', k='slam', r=-3),
        BX('<div style="font-family:HKBlack;font-size:110px;color:#E2483D;text-align:center">AMBULANCE</div>', 60, 420, 960, at='b', to='c-0.15', k='zoom'),
        S('倒後鏡入面變番正常', 230, 700, 62, '#1F6FA8', '#fff', at='b@平面鏡', to='c-0.15', k='slam', r=2),
    ])])

V['acts'] = [
 dict(file='law', tag='反射定律', short='定律', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一幕，反射定律有兩條：第一，入射角等於反射角；'},
        {'id': 'b', 'text': '第二，入射光線、反射光線同法線，喺同一個平面上。'},
        {'id': 'c', 'text': '記住，角度係由法線度起，唔係由鏡面度。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=520, bare=True, items=LAW),
          S('i = r', 420, 920, 80, '#E2483D', '#fff', at='a@入射角', k='slam'),
          S('入射線、反射線、法線：同一平面', 90, 1060, 54, '#1F6FA8', '#fff', at='b@同一個平面', k='slam', r=-2, to='c'),
          S('由法線度，唔係由鏡面度', 160, 1060, 58, '#2B2140', '#FFD84D', at='c@法線', k='slam')])],
  card=dict(hd='【反射定律】', rows=[('一：', '<em>i = r</em>'), ('二：', '入射線、反射線、法線同一平面'), ('角度：', '由<em>法線</em>度')])),

 dict(file='image', tag='平面鏡成像', short='成像', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二幕，由物體發出嘅光反射後散開，眼睛將光線延長，好似由鏡後一點發出，所以見到像。'},
        {'id': 'b', 'text': '平面鏡嘅像係虛像、正立、同物體一樣大，像距等於物距，仲係左右倒轉。'},
        {'id': 'c', 'text': '救護車嘅字倒轉寫，喺前面車嘅倒後鏡入面就變番正常。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=560, bare=True, items=MIR + OBJ),
          D(90, 360, 900, w=900, h=560, bare=True, items=RAYS, at='a@反射後'),
          D(90, 360, 900, w=900, h=560, bare=True, items=IMG, at='a@鏡後'),
          S('虛像', 80, 960, 54, '#5B3FA8', '#fff', at='b@虛像'), S('正立', 280, 960, 54, '#5B3FA8', '#fff', at='b@正立'),
          S('同大', 480, 960, 54, '#5B3FA8', '#fff', at='b@一樣大'), S('左右倒轉', 680, 960, 54, '#E2483D', '#fff', at='b@左右倒轉'),
          D(90, 360, 900, w=900, h=560, bare=True, items=DIST, at='b@像距'),
          S('救護車：倒轉寫 → 鏡入面正常', 110, 1110, 54, '#2B2140', '#FFD84D', at='c@救護車')])],
  card=dict(hd='【平面鏡嘅像】', rows=[('性質：', '虛像、正立、同大'), ('位置：', '<em>像距 = 物距</em>'), ('方向：', '左右倒轉（救護車字倒寫）')])),

 dict(file='quiz', tag='快題', short='快題', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三幕，快題。你企喺鏡前一點五米，像喺鏡後一點五米，你同個像相距三米。'},
        {'id': 'b', 'text': '行前零點五米，你距離鏡一米，同像相距就係二米。陷阱：人同像嘅距離係物距嘅兩倍。'},
        {'id': 'c', 'text': '另外，想喺鏡入面見到全身，鏡最少要有身高一半咁高，一米七高嘅人，要零點八五米。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=560, bare=True, items=MIR + DIST),
          PER(210, 470, 180, hat='short', robe='#1F6FA8', mv=[[60, 0, 'b@行前', 1.0]]),
          PER(610, 470, 180, hat='short', robe='#1F6FA8', flip=True, mv=[[-60, 0, 'b@行前', 1.0]]),
          S('人 ↔ 像 ＝ 3.0 m', 300, 960, 62, '#1F6FA8', '#fff', at='a@三米', k='slam', to='b@行前'),
          S('行前 0.5 m → 2 × 1.0 ＝ 2.0 m', 140, 960, 58, '#E2483D', '#fff', at='b@二米', k='slam', to='c'),
          TEX(r'h_{\min}=\frac{1.70}{2}=0.85\ \mathrm{m}', 220, 960, 66, at='c@零點八五'),
          S('全身鏡最少 ＝ 身高 ÷ 2', 220, 1120, 58, '#2B2140', '#FFD84D', at='c@一半')])],
  card=dict(hd='【快題】', rows=[('人同像：', '= 2 × 物距'), ('行前 0.5 m：', '3.0 m → <em>2.0 m</em>'), ('全身鏡：', '最少 = 身高 ÷ 2（0.85 m）')])),
]

V['ending'] = dict(
    say=['一，入射角等於反射角，由法線度；', '二，平面鏡像係虛像、正立、同大、左右倒轉；', '三，像距等於物距。'],
    rows=[('<em>i = r</em>，由法線度', '入射線、反射線、法線同一平面'),
          ('虛像、正立、同大、<em>左右倒轉</em>', '救護車字倒轉寫'),
          ('<em>像距 ＝ 物距</em>', '人同像距離 = 2 × 物距')],
    els=[D(40, 1480, 400, w=900, h=560, bare=True, items=MIR + OBJ + IMG)])
