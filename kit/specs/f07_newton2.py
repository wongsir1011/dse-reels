# F7 牛頓第二定律 F = ma｜格式：公式拆解（力和運動 → 力和運動）
# 計算：W = mg = 2 × 9.81 = 19.62 ≈ 19.6 N ✓
#   快題：淨力 = 10 − 4 = 6 N；a = 6 ÷ 2 = 3 m s⁻² ✓（錯法 10 ÷ 2 = 5 m s⁻² ✗）
V = dict(slug='f07_newton2', title='牛頓第二定律', src='力和運動', badge='DSE 物理',
         say_map={'F = ma': 'F 等於 M A'})

# 快題力圖（px）：箱中心 (450,170)，5 px/N 太短 → 用 30 px/N
BOX = {'t': 'box', 'c': [450, 170], 'w': 200, 'h': 160, 'text': '2 kg', 'fs': 50}
FLOOR = {'t': 'line', 'pts': [[20, 252], [880, 252]], 'w': 8}
PULL = {'t': 'arrow', 'a': [550, 170], 'b': [550 + 300, 170], 'color': '#4A6FD8', 'w': 14, 'label': '拉力 10 N', 'lp': [0, -44], 'fs': 44}
FRIC = {'t': 'arrow', 'a': [350, 200], 'b': [350 - 120, 200], 'color': '#E2483D', 'w': 14, 'label': 'f = 4 N', 'lp': [-30, -48], 'fs': 44}
NET = {'t': 'arrow', 'a': [360, 340], 'b': [360 + 180, 340], 'color': '#3FAE6B', 'w': 18, 'label': '淨力 6 N', 'lp': [0, 64], 'fs': 44}

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='F = ma：F 係邊個力？',
    cues=[{'id': 'a', 'text': 'F = ma，個 F 係拉力，定係淨力？'},
          {'id': 'b', 'text': '答錯就失分！今日拆解清楚。'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        TEX(r'F=ma', 300, 380, 150, to='c-0.15', k='zoom'),
        S('拉力？', 140, 720, 70, '#4A6FD8', '#fff', at='a@拉力', to='c-0.15', k='slam', r=-5),
        S('淨力？', 600, 720, 70, '#3FAE6B', '#fff', at='a@淨力', to='c-0.15', k='slam', r=4),
        TX('？', 450, 880, 180, at='a@定係', to='c-0.15', m=['sway']),
        A('cross', 470, 1080, 140, at='b@失分', to='c-0.15', k='slam'),
        A('crate', 720, 1080, 220, opt={'text': '2 kg'}, at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg='linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', wipe='#2B7A4B',
  cues=[{'id': 'a', 'text': '第一步，公式。牛頓第二定律：淨力等於質量乘加速度。'},
        {'id': 'b', 'text': '一牛頓，就係令一千克物體，有一米每二次方秒加速度嘅力。'}],
  beats=[
   ('a', [TEX(r'F_{\text{net}}=ma', 200, 400, 130, k='zoom'),
          S('淨力', 160, 700, 60, '#3FAE6B', '#fff', at='a@淨力', r=-3),
          S('質量', 470, 700, 60, '#4A6FD8', '#fff', at='a@質量'),
          S('加速度', 730, 700, 60, '#F2A600', '#fff', at='a@加速度', r=3),
          TEX(r'1\ \mathrm{N}=1\ \mathrm{kg}\times1\ \mathrm{m\,s^{-2}}', 110, 900, 66, at='b@一牛頓'),
          D(100, 1080, 880, w=880, h=220, bare=True, at='b@一千克', items=[
              {'t': 'line', 'pts': [[20, 200], [860, 200]], 'w': 8},
              {'t': 'box', 'c': [330, 130], 'w': 150, 'h': 130, 'text': '1 kg', 'fs': 44},
              {'t': 'arrow', 'a': [410, 130], 'b': [640, 130], 'color': '#3FAE6B', 'w': 14, 'label': '1 N', 'lp': [0, -36]},
              {'t': 'text', 'x': 760, 'y': 140, 'text': 'a = 1 m s⁻²', 'fs': 36, 'color': '#F2A600'}])])],
  card=dict(hd='【F = ma】', rows=[('F：', '係<em>淨力</em>'), ('單位：', '1 N = 1 kg m s⁻²'),
                                  ('方向：', '加速度方向 ＝ <em>淨力方向</em>')])),

 dict(file='symbols', tag='每個符號', short='符號', label='第二步', bg='linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', wipe='#2C4594',
  cues=[{'id': 'a', 'text': '第二步，每個符號。F 係所有力加埋之後嘅淨力，單位牛頓；'},
        {'id': 'b', 'text': 'm 係質量，千克；a 係加速度，米每二次方秒。'},
        {'id': 'c', 'text': '重量都係用同一條式：W 等於 m g，'},
        {'id': 'd', 'text': '二千克嘅箱，重量大約係十九點六牛頓。'}],
  beats=[
   ('a', [BX('<div class="ln"><b style="color:#3FAE6B">F</b><span>淨力（所有力加埋）</span><span>N</span></div>', 80, 380, 920, style='font-size:54px;padding:8px 40px', at='a@淨力'),
          BX('<div class="ln"><b style="color:#4A6FD8">m</b><span>質量</span><span>kg</span></div>', 80, 530, 920, style='font-size:54px;padding:8px 40px', at='b@質量'),
          BX('<div class="ln"><b style="color:#F2A600">a</b><span>加速度</span><span>m s⁻²</span></div>', 80, 680, 920, style='font-size:54px;padding:8px 40px', at='b@加速度')]),
   ('c', [TEX(r'W=mg', 330, 380, 120, k='zoom'),
          D(80, 600, 500, w=500, h=560, bare=True, at='d', items=[
              {'t': 'line', 'pts': [[20, 230], [480, 230]], 'w': 8},
              {'t': 'box', 'c': [250, 150], 'w': 200, 'h': 150, 'text': '2 kg', 'fs': 52},
              {'t': 'arrow', 'a': [250, 150], 'b': [250, 480], 'color': '#E2483D', 'w': 14, 'label': 'W', 'lp': [50, 60], 'fs': 50}]),
          TEX(r'W=2\times9.81', 560, 760, 60, at='d@重量'),
          TEX(r'\approx19.6\ \mathrm{N}', 620, 900, 72, fg='#E2483D', at='d@十九點六')])],
  card=dict(hd='【符號】', rows=[('F：', '淨力（N）'), ('m：', '質量（kg）'), ('a：', '加速度（m s⁻²）'),
                               ('重量：', '<em>W = mg</em>（2 kg → 19.6 N）')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg='linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)', wipe='#A3271F',
  cues=[{'id': 'a', 'text': '第三步，快題。用十牛頓拉一個二千克嘅箱，摩擦力四牛頓。'},
        {'id': 'b', 'text': '淨力係十減四，六牛頓；'},
        {'id': 'c', 'text': '加速度等於六除二，三米每二次方秒。'},
        {'id': 'd', 'text': '陷阱：唔好直接用十除二！'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=420, items=[FLOOR, BOX]),
          D(90, 360, 900, w=900, h=420, bare=True, items=[PULL], at='a@十牛頓'),
          D(90, 360, 900, w=900, h=420, bare=True, items=[FRIC], at='a@摩擦力'),
          D(90, 360, 900, w=900, h=420, bare=True, items=[NET], at='b@淨力'),
          TEX(r'F_{\text{net}}=10-4=6\ \mathrm{N}', 160, 830, 64, at='b'),
          TEX(r'a=\frac{6}{2}=3\ \mathrm{m\,s^{-2}}', 220, 990, 70, fg='#2B7A4B', at='c'),
          S('10 ÷ 2 = 5 ？', 140, 1180, 60, '#2B2140', '#fff', at='d@十除二', r=-3),
          A('cross', 560, 1140, 140, at='d@唔好', k='slam')])],
  card=dict(hd='【快題陷阱】', rows=[('先計淨力：', '10 − 4 = <em>6 N</em>'), ('再除質量：', 'a = 6 ÷ 2 = <em>3 m s⁻²</em>'),
                                    ('錯法：', '10 ÷ 2 = 5 m s⁻² ✗')])),
]

V['ending'] = dict(
    say=['一，F 係淨力；', '二，加速度方向跟淨力；', '三，先減摩擦力，再除質量。'],
    rows=[('F ＝ <em>淨力</em>', 'F<sub>net</sub> = ma；1 N = 1 kg m s⁻²'),
          ('a 方向 ＝ <em>淨力方向</em>', '重量 W = mg'),
          ('先減摩擦力，<em>再除質量</em>', '(10 − 4) ÷ 2 = 3 m s⁻²')],
    els=[A('crate', 60, 1520, 200, opt={'text': '2 kg'}, m=['bob']),
         TEX(r'F=ma', 700, 1520, 80)])
