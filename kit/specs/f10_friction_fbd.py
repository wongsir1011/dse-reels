# F10 摩擦力與自由體圖｜格式：概念三幕（力和運動 → 力和運動）
# 物理要點：推 20 N 推唔郁 → 靜摩擦 20 N（淨力 0）；推 30 N 勻速 → 動摩擦 30 N（淨力 0）
#   自由體圖只畫作用於該物體嘅力；勻速唔需要「向前嘅力」
V = dict(slug='f10_friction_fbd', title='摩擦力與自由體圖', src='力和運動', badge='DSE 物理',
         say_map={'free-body diagram': 'free body diagram'})

C = [450, 260]          # box centre in diagram px (diagram 900×560)
FLOOR = {'t': 'line', 'pts': [[20, 340], [880, 340]], 'w': 8}
BOX = {'t': 'box', 'c': C, 'w': 200, 'h': 160}
W_ = {'t': 'arrow', 'a': C, 'b': [450, 520], 'color': '#E2483D', 'w': 14, 'label': 'W（重量）', 'lp': [130, 70], 'fs': 42}
R_ = {'t': 'arrow', 'a': C, 'b': [450, 30], 'color': '#4A6FD8', 'w': 14, 'label': 'R（支持力）', 'lp': [150, -50], 'fs': 42}
def push(n, f):
    return [{'t': 'arrow', 'a': [550, 250], 'b': [550 + n * 8, 250], 'color': '#3FAE6B', 'w': 14, 'label': f'推力 {n} N', 'lp': [0, -44], 'fs': 42},
            {'t': 'arrow', 'a': [350, 320], 'b': [350 - f * 8, 320], 'color': '#F2A600', 'w': 14, 'label': f'f = {f} N', 'lp': [-10, 60], 'fs': 42}]

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='自由體圖點畫先唔失分',
    cues=[{'id': 'a', 'text': '推個箱推唔郁，摩擦力有幾大？'},
          {'id': 'b', 'text': '自由體圖點畫，先唔會失分？'},
          {'id': 'c', 'text': '三幕，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 420, 900, w=900, h=560, bare=True, items=[FLOOR, BOX], to='c-0.15'),
        PER(140, 470, 260, hat='short', robe='#E2483D', face='flat', sweat=True, arm='.p-arm', armA=-80, to='c-0.15', m=['shake']),
        TX('？', 820, 380, 160, at='a@幾大', to='c-0.15', m=['sway']),
        D(90, 420, 900, w=900, h=560, bare=True, items=[W_, R_], at='b@自由體圖', to='c-0.15'),
        S('失分？', 380, 1100, 70, '#E2483D', '#fff', at='b@失分', to='c-0.15', k='slam', r=-3),
        A('crate', 720, 1080, 220, opt={'text': '箱'}, at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='fbd', tag='點畫自由體圖', short='畫圖', label='第一幕', bg='linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', wipe='#2B7A4B',
  cues=[{'id': 'a', 'text': '第一幕，點畫自由體圖。自由體圖，free-body diagram，只畫作用喺嗰件物體上嘅力，'},
        {'id': 'b', 'text': '每條箭咀由物體出發，寫埋名。'},
        {'id': 'c', 'text': '箱放喺地上，就只有重量同支持力。'}],
  beats=[
   ('a', [D(90, 380, 900, w=900, h=560, items=[FLOOR, BOX]),
          S('只畫作用喺箱上嘅力', 190, 1000, 62, '#2B7A4B', '#fff', at='a@只畫', k='slam', r=-2),
          D(90, 380, 900, w=900, h=560, bare=True, items=[{'t': 'dot', 'c': C, 'r': 16, 'label': '由物體出發', 'lp': [0, -36]}], at='b@出發', to='c'),
          S('寫埋名', 400, 1150, 58, '#F2A600', '#fff', at='b@寫埋名', k='slam', r=3),
          D(90, 380, 900, w=900, h=560, bare=True, items=[W_], at='c@重量'),
          D(90, 380, 900, w=900, h=560, bare=True, items=[R_], at='c@支持力')])],
  card=dict(hd='【自由體圖】', rows=[('只畫：', '作用於<em>該物體</em>嘅力'), ('箭咀：', '由物體出發'), ('每個力：', '寫名（W、R、f…）')])),

 dict(file='friction', tag='摩擦力', short='摩擦', label='第二幕', bg='linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', wipe='#2C4594',
  cues=[{'id': 'a', 'text': '第二幕，摩擦力。摩擦力方向，同相對運動或者運動趨勢相反。'},
        {'id': 'b', 'text': '推二十牛頓推唔郁，靜摩擦力就係二十牛頓，會跟住推力變。'},
        {'id': 'c', 'text': '勻速推動嘅時候，淨力係零，推力等於摩擦力。'}],
  beats=[
   ('a', [D(90, 380, 900, w=900, h=560, items=[FLOOR, BOX]),
          D(90, 380, 900, w=900, h=560, bare=True, at='a@相對運動', items=[
              {'t': 'arrow', 'a': [560, 120], 'b': [820, 120], 'color': '#8E96A8', 'w': 12, 'dash': True, 'label': '運動（趨勢）', 'lp': [0, -40], 'fs': 40},
              {'t': 'arrow', 'a': [350, 320], 'b': [140, 320], 'color': '#F2A600', 'w': 14, 'label': 'f', 'lp': [0, -36], 'fs': 48}]),
          S('f 同運動（趨勢）相反', 170, 1000, 62, '#F2A600', '#fff', at='a@相反', k='slam', r=-2)]),
   ('b', [D(90, 380, 900, w=900, h=560, items=[FLOOR, BOX]),
          D(90, 380, 900, w=900, h=560, bare=True, items=push(20, 20)[:1], at='b@二十牛頓'),
          D(90, 380, 900, w=900, h=560, bare=True, items=push(20, 20)[1:], at='b@靜摩擦'),
          S('推唔郁：f = 推力 = 20 N', 120, 1000, 60, '#4A6FD8', '#fff', at='b@靜摩擦', k='slam', r=-2),
          S('淨力 ＝ 0', 380, 1150, 58, '#2B2140', '#FFD84D', at='b@跟住')]),
   ('c', [D(90, 380, 900, w=900, h=560, items=[FLOOR]),
          D(90, 380, 900, w=900, h=560, bare=True, items=[BOX] + push(30, 30), mv=[[-120, 0, 'c', 0.01], [240, 0, 'c+0.1', 3.6]]),
          S('勻速：推力 = f = 30 N', 140, 1000, 60, '#3FAE6B', '#fff', at='c@等於', k='slam', r=2),
          S('淨力 ＝ 0', 380, 1150, 58, '#2B2140', '#FFD84D', at='c@淨力')])],
  card=dict(hd='【摩擦力】', rows=[('方向：', '與相對運動（趨勢）<em>相反</em>'), ('推唔郁：', '靜摩擦 ＝ 推力（20 N）'),
                                ('勻速：', '推力 ＝ 摩擦力（30 N）')])),

 dict(file='mistakes', tag='常犯錯誤', short='錯誤', label='第三幕', bg='linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)', wipe='#A3271F',
  cues=[{'id': 'a', 'text': '第三幕，常犯三錯。第一，畫咗一個「向前嘅力」，其實勻速唔需要向前淨力；'},
        {'id': 'b', 'text': '第二，畫咗物體施落其他物體嘅力；'},
        {'id': 'c', 'text': '第三，以為淨力係零，即係冇力。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=560, items=[FLOOR, BOX, W_, R_]),
          D(90, 360, 900, w=900, h=560, bare=True, items=[{'t': 'arrow', 'a': [550, 200], 'b': [820, 200], 'color': '#8E96A8', 'w': 14, 'label': '「向前嘅力」', 'lp': [0, -40]}], at='a@向前'),
          A('cross', 880, 420, 150, at='a@其實', k='slam'),
          S('勻速唔使向前淨力', 190, 1000, 62, '#E2483D', '#fff', at='a@勻速', k='slam', r=-2)]),
   ('b', [D(90, 360, 900, w=900, h=560, items=[FLOOR, BOX, W_, R_]),
          D(90, 360, 900, w=900, h=560, bare=True, items=[{'t': 'arrow', 'a': [300, 340], 'b': [300, 520], 'color': '#8E96A8', 'w': 14, 'label': '箱壓地面', 'lp': [-150, 0], 'fs': 42}], at='b@其他物體'),
          A('cross', 330, 720, 120, at='b@其他物體+0.3', k='slam'),
          S('唔係作用喺箱上', 240, 1000, 62, '#E2483D', '#fff', at='b@其他物體+0.3', k='slam', r=2)]),
   ('c', [D(90, 360, 900, w=900, h=560, items=[FLOOR, BOX, W_, R_]),
          S('淨力 0 ≠ 冇力', 240, 1000, 76, '#E2483D', '#fff', at='c@冇力', k='slam', r=-3),
          S('W 同 R 平衡咗', 330, 1160, 54, '#2B2140', '#FFD84D', at='c@冇力+0.4')])],
  card=dict(hd='【唔好畫】', rows=[('✗', '「運動方向嘅力」'), ('✗', '物體對<em>其他物體</em>嘅力'),
                                ('記住：', '淨力 0 ≠ 冇力')])),
]

V['ending'] = dict(
    say=['一，自由體圖只畫作用喺物體上嘅力；', '二，摩擦力同相對運動相反，推唔郁時等於推力；', '三，勻速時淨力係零。'],
    rows=[('自由體圖：<em>只畫物體受嘅力</em>', '箭咀由物體出發，每個力寫名'),
          ('摩擦力：<em>同相對運動相反</em>', '推唔郁：靜摩擦 ＝ 推力'),
          ('勻速：<em>淨力 ＝ 0</em>', '推力 ＝ 摩擦力；淨力 0 ≠ 冇力')],
    els=[A('crate', 60, 1530, 200, opt={'text': '箱'}, m=['bob']),
         D(640, 1480, 380, w=900, h=560, bare=True, items=[FLOOR, BOX, W_, R_])])
