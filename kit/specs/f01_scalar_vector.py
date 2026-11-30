# F1 標量與向量｜格式：比較對決（力和運動 → 位置和移動）
# 計算（Python 核對）：
#   位移 = √(3² + 4²) = 5 m ✓；方向 = atan(3/4) = 36.87° → 北偏東 36.9° ✓
#   10 s 行完：平均速率 = 7/10 = 0.7 m s⁻¹ ✓；平均速度 = 5/10 = 0.5 m s⁻¹ ✓
# 向量圖：比例 120 px / m；起點 O (200,660) → 東 3 m (560,660) → 北 4 m (560,180)；合向量長 600 px = 5 m ✓
import math
K = 120
O = (200, 660); E = (O[0] + 3 * K, O[1]); N = (E[0], E[1] - 4 * K)
ANG = math.degrees(math.atan2(3, 4))           # 36.87° from north towards east
GRID = [{'t': 'line', 'pts': [[x, 120], [x, 720]], 'color': '#E4DCF0', 'w': 3} for x in range(80, 900, K)] + \
       [{'t': 'line', 'pts': [[40, y], [860, y]], 'color': '#E4DCF0', 'w': 3} for y in range(180, 721, K)]
BASE = GRID + [{'t': 'dot', 'c': list(O), 'r': 16, 'color': '#3FAE6B', 'label': '起點', 'lp': [-10, 52]},
               {'t': 'text', 'x': 790, 'y': 110, 'text': 'N ↑', 'fs': 44}]
DW, DH = 900, 760
DX, DY = 90, 330
VE = {'t': 'arrow', 'a': list(O), 'b': list(E), 'color': '#4A6FD8', 'label': '3 m 東', 'lp': [0, 56]}
VN = {'t': 'arrow', 'a': list(E), 'b': list(N), 'color': '#F2A600', 'label': '4 m 北', 'lp': [100, 0]}
VR = {'t': 'arrow', 'a': list(O), 'b': list(N), 'color': '#E2483D', 'w': 12, 'label': '位移 5 m', 'lp': [-110, -10]}
ARC = {'t': 'arc', 'c': list(O), 'r': 110, 'a0': 90 - ANG, 'a1': 90, 'color': '#E2483D', 'label': '36.9°', 'lp': [10, -6]}
NLINE = {'t': 'line', 'pts': [list(O), [O[0], O[1] - 300]], 'color': '#8E96A8', 'w': 4, 'dash': True}

V = dict(slug='f01_scalar_vector', title='標量與向量', src='力和運動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='90 秒分清標量同向量',
    cues=[{'id': 'a', 'text': '跑完一個圈番到原位，位移係幾多？'},
          {'id': 'b', 'text': '答案係零！今日用比較對決，分清標量同向量。'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('track', 90, 360, 900, 500, {'w': 900, 'h': 500, 'dur': 2.6}, to='c-0.15'),
        TX('？', 840, 330, 160, at='a@位移', to='b', r=12, m=['sway']),
        S('位移 ＝ 0', 120, 960, 80, '#E2483D', '#fff', at='b@零', to='c-0.15', k='slam', r=-4),
        S('距離 ＝ 400 m', 520, 970, 60, '#2B2140', '#FFD84D', at='b@零+0.5', to='c-0.15', k='slam', r=3),
        S('標量', 160, 1130, 64, '#4A6FD8', '#fff', at='b@標量', to='c-0.15', k='pop', r=-3),
        TX('VS', 450, 1120, 110, '#E2483D', at='b@標量+0.3', to='c-0.15', k='slam'),
        S('向量', 680, 1130, 64, '#3FAE6B', '#fff', at='b@向量', to='c-0.15', k='pop', r=3),
        PER(400, 1040, 280, hat='short', robe='#4A7BC8', face='grin', at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='scalar', tag='標量', short='標量', label='第一回合', bg='linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', wipe='#2C4594',
  cues=[{'id': 'a', 'text': '第一回合，標量。標量，scalar，只有大小，冇方向。'},
        {'id': 'b', 'text': '距離、速率、質量、時間、能量，都係標量，'},
        {'id': 'c', 'text': '講一個數字加單位就夠。'}],
  beats=[
   ('a', [A('coin', 340, 360, 400, opt={'text': '標', 'color': '#4A6FD8', 'glow': '#9DB6FF'}, m=['float']),
          S('scalar', 380, 810, 70, '#fff', '#4A6FD8', at='a@scalar', k='slam', r=-3),
          S('只有大小', 120, 1010, 72, '#4A6FD8', '#fff', at='a@只有', k='slam', r=-3),
          S('冇方向', 640, 1010, 72, '#2B2140', '#FFD84D', at='a@冇方向', k='slam', r=4)]),
   ('b', [BX('<h3>距離</h3>5 m', 60, 360, 300, at='b@距離'),
          BX('<h3>速率</h3>2 m s⁻¹', 390, 360, 300, at='b@速率'),
          BX('<h3>質量</h3>3 kg', 720, 360, 300, at='b@質量'),
          BX('<h3>時間</h3>10 s', 220, 640, 300, at='b@時間'),
          BX('<h3>能量</h3>50 J', 560, 640, 300, at='b@能量'),
          S('全部都係標量', 260, 960, 72, '#4A6FD8', '#fff', at='b@都係', k='slam', r=-2),
          TX('數字 ＋ 單位', 230, 1120, 104, '#E2483D', at='c@數字', k='zoom'),
          A('tick', 820, 1100, 160, at='c@就夠', k='slam')])],
  card=dict(hd='【標量】', rows=[('定義：', '只有<em>大小</em>，冇方向'), ('例子：', '距離、速率、質量、時間、能量'),
                               ('表示：', '一個數字 ＋ 單位')])),

 dict(file='vector', tag='向量', short='向量', label='第二回合', bg='linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', wipe='#2B7A4B',
  cues=[{'id': 'a', 'text': '第二回合，向量。向量，vector，有大小又有方向。'},
        {'id': 'b', 'text': '位移、速度、加速度、力、動量都係向量。'},
        {'id': 'c', 'text': '例如向東行三米，再向北行四米：'},
        {'id': 'd', 'text': '行咗七米，係距離；'},
        {'id': 'e', 'text': '但係由起點指去終點，只係五米，呢個先係位移。'}],
  beats=[
   ('a', [D(90, 380, 900, w=900, h=300, bare=True, items=[{'t': 'arrow', 'a': [60, 170], 'b': [800, 170], 'color': '#3FAE6B', 'w': 26}]),
          S('vector', 380, 400, 70, '#fff', '#3FAE6B', at='a@vector', k='slam', r=3),
          S('大小 ＋ 方向', 250, 740, 84, '#3FAE6B', '#fff', at='a@有大小', k='slam', r=-3)]),
   ('b', [S('位移', 70, 380, 64, '#fff', at='b@位移'), S('速度', 330, 380, 64, '#fff', at='b@速度'),
          S('加速度', 590, 380, 64, '#fff', at='b@加速度'), S('力', 230, 560, 64, '#fff', at='b@力'),
          S('動量', 480, 560, 64, '#fff', at='b@動量'),
          D(140, 760, 800, w=800, h=200, bare=True, items=[{'t': 'arrow', 'a': [40, 100], 'b': [760, 100], 'color': '#3FAE6B', 'w': 22}], at='b@向量'),
          S('全部有方向', 300, 1010, 72, '#3FAE6B', '#fff', at='b@向量', k='slam', r=-2)]),
   ('c', [D(DX, DY, DW, w=DW, h=DH, items=BASE),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=[VE], at='c@東'),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=[VN], at='c@北'),
          S('距離 ＝ 3 ＋ 4 ＝ 7 m', 200, 1130, 64, '#4A6FD8', '#fff', at='d@七米', to='e@起點', k='slam', r=-2),
          D(DX, DY, DW, w=DW, h=DH, bare=True, items=[NLINE, VR, ARC], at='e@指去'),
          TEX(r's=\sqrt{3^2+4^2}=5\ \mathrm{m}', 70, 1110, 68, at='e@五米'),
          S('北偏東 36.9°', 680, 1130, 46, '#E2483D', '#fff', at='e@位移', r=4)])],
  card=dict(hd='【向量】', rows=[('定義：', '<em>大小 ＋ 方向</em>'), ('例子：', '位移、速度、加速度、力、動量'),
                               ('相加：', '頭尾相接（三角形法）'), ('呢題：', '位移 <em>5 m</em>，北偏東 36.9°')])),

 dict(file='duel', tag='對決表', short='對決', label='第三回合', bg='linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)', wipe='#A3271F',
  cues=[{'id': 'a', 'text': '第三回合，對決表。記住兩對：距離對位移，速率對速度。'},
        {'id': 'b', 'text': '如果用十秒行完頭先段路，'},
        {'id': 'c', 'text': '平均速率係總距離除時間，七除十，零點七米每秒；'},
        {'id': 'd', 'text': '平均速度係位移除時間，五除十，只係零點五米每秒。'}],
  beats=[
   ('a', [BX('<div class="ln" style="font-family:HKBlack"><span style="color:#4A6FD8">標量</span><span>vs</span><span style="color:#3FAE6B">向量</span></div>'
             '<div class="ln"><span>距離</span><span>↔</span><span>位移</span></div>'
             '<div class="ln" style="border:0"><span>速率</span><span>↔</span><span>速度</span></div>', 120, 380, 840, style='font-size:72px;'),
          TX('VS', 430, 840, 130, '#E2483D', at='a@兩對', k='slam', m=['pulse'], to='b'),
          S('用 10 s 行完', 330, 870, 66, '#2B2140', '#FFD84D', at='b@十秒', k='slam', r=-3, to='c-0.1'),
          TEX(r'\frac{7\ \mathrm{m}}{10\ \mathrm{s}}=0.7\ \mathrm{m\,s^{-1}}', 380, 860, 66, at='c@七除十'),
          S('平均速率', 60, 890, 52, '#4A6FD8', '#fff', at='c@平均速率', r=-3),
          TEX(r'\frac{5\ \mathrm{m}}{10\ \mathrm{s}}=0.5\ \mathrm{m\,s^{-1}}', 380, 1080, 66, at='d@五除十'),
          S('平均速度', 60, 1110, 52, '#3FAE6B', '#fff', at='d@平均速度', r=3)])],
  card=dict(hd='【對決表】', rows=[('距離 vs 位移：', '標量 vs <em>向量</em>'), ('速率 vs 速度：', '標量 vs <em>向量</em>'),
                                 ('平均速率：', '總距離 ÷ 時間'), ('平均速度：', '<em>位移</em> ÷ 時間')])),
]

V['ending'] = dict(
    say=['一，標量只有大小；', '二，向量有大小同方向；', '三，距離同位移、速率同速度，唔好撈亂。'],
    rows=[('標量：只有<em>大小</em>', '距離、速率、質量、時間、能量'),
          ('向量：<em>大小 ＋ 方向</em>', '位移、速度、加速度、力、動量'),
          ('距離 ≠ <em>位移</em>', '東 3 m ＋ 北 4 m：距離 7 m，位移 5 m')],
    els=[PER(60, 1520, 220, hat='short', robe='#4A7BC8', face='grin', m=['bob']),
         D(700, 1500, 300, w=DW, h=DH, items=BASE[-2:] + [VE, VN, VR])])
