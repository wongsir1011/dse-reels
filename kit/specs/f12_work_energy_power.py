# F12 功、能量與功率｜格式：公式拆解（力和運動 → 功、能量和功率）
# 計算（Python 核對）：拖喼 50 N、60°、10 m → W = 50 × 10 × cos60° = 250 J ✓
#   60 kg 行上 9 m，12 s → ΔPE = 60 × 9.81 × 9 = 5297.4 J ≈ 5.30 × 10³ J ✓；P = 5297.4 ÷ 12 = 441.45 ≈ 441 W ✓
import math
BG = ['linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#2B7A4B', '#2C4594', '#A3271F']

# 喼（diagram 900×520）：箱中心 (330,330)，拉力由手柄 (420,250) 斜 60°
FLOOR = {'t': 'line', 'pts': [[20, 410], [880, 410]], 'w': 8}
CASE = [{'t': 'box', 'c': [330, 330], 'w': 220, 'h': 150, 'color': '#4A6FD8'},
        {'t': 'line', 'pts': [[250, 420], [250, 405]], 'w': 10}, {'t': 'dot', 'c': [262, 410], 'r': 14, 'color': '#3B3F52'},
        {'t': 'dot', 'c': [398, 410], 'r': 14, 'color': '#3B3F52'}]
H0 = (440, 255); L = 260
FEND = [round(H0[0] + L * math.cos(math.radians(60)), 1), round(H0[1] - L * math.sin(math.radians(60)), 1)]
PULL = [{'t': 'line', 'pts': [[420, 258], list(H0)], 'w': 8},
        {'t': 'arrow', 'a': list(H0), 'b': FEND, 'color': '#E2483D', 'w': 12},
        {'t': 'text', 'x': FEND[0] + 90, 'y': FEND[1] + 20, 'text': 'F = 50 N', 'fs': 40, 'color': '#E2483D'},
        {'t': 'line', 'pts': [list(H0), [H0[0] + 200, H0[1]]], 'color': '#8E96A8', 'w': 4, 'dash': True},
        {'t': 'arc', 'c': list(H0), 'r': 80, 'a0': 0, 'a1': 60, 'label': '60°', 'fs': 36}]
COMP = [{'t': 'arrow', 'a': list(H0), 'b': [FEND[0], H0[1]], 'color': '#3FAE6B', 'w': 10, 'dash': True},
        {'t': 'text', 'x': 630, 'y': 300, 'text': 'F cos 60°（做功）', 'fs': 34, 'color': '#2B7A4B'},
        {'t': 'arrow', 'a': [FEND[0], H0[1]], 'b': FEND, 'color': '#8E96A8', 'w': 8, 'dash': True}]
DISP = [{'t': 'arrow', 'a': [220, 470], 'b': [700, 470], 'color': '#2C4594', 'w': 10}, {'t': 'text', 'x': 790, 'y': 482, 'text': 's = 10 m', 'fs': 38, 'color': '#2C4594'}]

# 樓梯（diagram 900×640）：底 (80,600) 至頂 (720,120)，九級
STEPS = [[80, 600]]
for i in range(9):
    x, y = STEPS[-1]; STEPS += [[x, y - 480 / 9], [x + 640 / 9, y - 480 / 9]]
STAIR = [{'t': 'line', 'pts': STEPS + [[720, 600]], 'close': True, 'fill': '#D9CBB0', 'w': 6}]
HDIM = [{'t': 'line', 'pts': [[800, 120], [800, 600]], 'color': '#E2483D', 'w': 6},
        {'t': 'line', 'pts': [[775, 120], [825, 120]], 'color': '#E2483D', 'w': 6}, {'t': 'line', 'pts': [[775, 600], [825, 600]], 'color': '#E2483D', 'w': 6},
        {'t': 'text', 'x': 845, 'y': 375, 'text': 'h = 9 m', 'fs': 40, 'color': '#E2483D', 'anchor': 'start'}]
SLANT = [{'t': 'line', 'pts': [[80, 600], [720, 120]], 'color': '#8E96A8', 'w': 5, 'dash': True},
         {'t': 'text', 'x': 330, 'y': 330, 'text': '樓梯長度 ✗', 'fs': 40, 'color': '#8E96A8'}]

V = dict(slug='f12_work_energy_power', title='功、能量與功率', src='力和運動', badge='DSE 物理', say_map={'θ': 'theta'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='拖喼、行樓梯，計晒功同功率',
    cues=[{'id': 'a', 'text': '拖喼行咗十米，做咗幾多功？'},
          {'id': 'b', 'text': '行樓梯上三樓，功率又有幾大？'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=520, bare=True, items=[FLOOR] + CASE + PULL[:2], mv=[[300, 0, 'a', 2.4]], to='b'),
        S('W = ？', 640, 380, 80, '#E2483D', '#fff', at='a@幾多功', to='b', k='slam', r=4),
        D(90, 360, 900, w=900, h=640, bare=True, items=STAIR, at='b', to='c-0.15'),
        PER(110, 640, 200, hat='short', robe='#3FAE6B', mv=[[480, -360, 'b', 2.4]], m=['bob'], at='b', to='c-0.15'),
        S('P = ？', 120, 420, 80, '#4A6FD8', '#fff', at='b@功率', to='c-0.15', k='slam', r=-4),
        A('coin', 760, 1080, 200, opt={'text': 'W', 'color': '#E2483D', 'glow': '#FFB3AA'}, at='c', keep=True, m=['float']),
    ])])

V['acts'] = [
 dict(file='formulas', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，公式。功，work，等於力乘喺力方向上嘅位移，單位焦耳。'},
        {'id': 'b', 'text': '動能等於半 m v 二次方；重力勢能等於 m g h。'},
        {'id': 'c', 'text': '功率，power，就係做功嘅快慢，等於功除時間，單位瓦特。'}],
  beats=[
   ('a', [TEX(r'W=Fs\cos\theta', 120, 380, 84, k='zoom'), S('功 · J', 760, 400, 56, '#E2483D', '#fff', at='a@焦耳'),
          TEX(r'KE=\tfrac{1}{2}mv^2', 120, 580, 78, at='b@動能'), S('動能 · J', 700, 600, 52, '#4A6FD8', '#fff', at='b@動能'),
          TEX(r'PE=mgh', 120, 770, 78, at='b@重力勢能'), S('勢能 · J', 700, 790, 52, '#3FAE6B', '#fff', at='b@重力勢能'),
          TEX(r'P=\frac{W}{t}', 120, 950, 84, at='c@功除時間'), S('功率 · W', 700, 990, 52, '#F2A600', '#fff', at='c@瓦特')])],
  card=dict(hd='【四條式】', rows=[('功：', 'W = Fs cos θ'), ('動能：', 'KE = ½mv²'), ('勢能：', 'PE = mgh'), ('功率：', 'P = W ÷ t')])),

 dict(file='symbols', tag='每個符號', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，每個符號。θ 係力同位移之間嘅夾角。'},
        {'id': 'b', 'text': '用五十牛頓、斜六十度拉個喼行十米，只有水平分量做功，功係五十乘十乘 cos 六十度，即係二百五十焦耳。'},
        {'id': 'c', 'text': '力同位移成直角，例如手挽住袋水平行，就完全冇做功。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=520, bare=True, items=[FLOOR] + CASE + PULL),
          D(90, 360, 900, w=900, h=520, bare=True, items=DISP, at='a@位移'),
          S('θ ＝ 力同位移嘅夾角', 160, 940, 62, '#2C4594', '#fff', at='a@夾角', to='b@水平分量', k='slam', r=-2),
          D(90, 360, 900, w=900, h=520, bare=True, items=COMP, at='b@水平分量'),
          TEX(r'W=50\times10\times\cos60^\circ=250\ \mathrm{J}', 70, 960, 58, at='b@cos', to='c')]),
   ('c', [D(140, 380, 800, w=800, h=520, bare=True, items=[
              {'t': 'line', 'pts': [[20, 480], [780, 480]], 'w': 8},
              {'t': 'box', 'c': [300, 260], 'w': 150, 'h': 130, 'color': '#F2A600'},
              {'t': 'arrow', 'a': [300, 195], 'b': [300, 40], 'color': '#E2483D', 'w': 12, 'label': '手嘅力 ↑', 'lp': [110, 0], 'fs': 40},
              {'t': 'arrow', 'a': [400, 400], 'b': [700, 400], 'color': '#2C4594', 'w': 12, 'label': '位移 →', 'lp': [0, 56], 'fs': 40}]),
          S('力 ⊥ 位移 → W = 0', 210, 960, 72, '#E2483D', '#fff', at='c@直角', k='slam', r=-2),
          S('冇做功', 400, 1120, 62, '#2B2140', '#FFD84D', at='c@冇做功')])],
  card=dict(hd='【符號】', rows=[('θ：', '力同位移嘅夾角'), ('呢題：', '50 × 10 × cos 60° = <em>250 J</em>'),
                                ('力 ⊥ 位移：', '<em>冇做功</em>'), ('1 W：', '= 1 J s⁻¹')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，快題。六十千克學生，十二秒行上九米高嘅樓梯。'},
        {'id': 'b', 'text': '增加嘅重力勢能係六十乘九點八一乘九，大約五千三百焦耳；'},
        {'id': 'c', 'text': '功率係五千二百九十七除十二，大約四百四十一瓦特。'},
        {'id': 'd', 'text': '陷阱：h 係垂直高度，唔係樓梯長度！'}],
  beats=[
   ('a', [D(40, 330, 900, w=900, h=640, bare=True, items=STAIR + HDIM),
          PER(70, 610, 200, hat='short', robe='#3FAE6B', mv=[[580, -470, 'a@行上', 3.2]], m=['bob']),
          DYN('counter', 120, 990, 600, 110, {'from': 0, 'to': 5297, 'dur': 2.4, 'unit': 'J'}, at='b@勢能',
              style='font-family:HKBlack;font-size:96px;color:#3FAE6B;white-space:nowrap', to='b.e'),
          TEX(r'\Delta PE=60\times9.81\times9\approx5.30\times10^3\ \mathrm{J}', 40, 990, 54, at='b.e'),
          TEX(r'P=\frac{5297}{12}\approx441\ \mathrm{W}', 230, 1140, 64, fg='#A3271F', at='c'),
          D(40, 330, 900, w=900, h=640, bare=True, items=SLANT, at='d@樓梯長度')])],
  card=dict(hd='【快題】', rows=[('h：', '<em>垂直</em>高度（9 m）'), ('ΔPE：', '60 × 9.81 × 9 ≈ <em>5.30 × 10³ J</em>'),
                                ('P：', '5297 ÷ 12 ≈ <em>441 W</em>')])),
]

V['ending'] = dict(
    say=['一，功等於 F s cos θ，力同位移成直角就冇做功；', '二，動能半 m v 二次方，勢能 m g h；', '三，功率等於功除時間。'],
    rows=[('功 W = <em>Fs cos θ</em>', '力 ⊥ 位移 → 冇做功'),
          ('KE = ½mv²；PE = <em>mgh</em>', 'h 係垂直高度'),
          ('功率 P = <em>W ÷ t</em>', '單位 W（= J s⁻¹）')],
    els=[D(40, 1480, 420, w=900, h=640, bare=True, items=STAIR),
         A('coin', 820, 1520, 180, opt={'text': 'W', 'color': '#E2483D', 'glow': '#FFB3AA'}, m=['float'])])
