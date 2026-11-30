# F6 牛頓第一定律與慣性｜格式：生活解謎（力和運動 → 力和運動）
# 冇計算題；物理要點：淨力為零 → 靜止或勻速直線運動；慣性大小取決於質量。
V = dict(slug='f06_inertia', title='牛頓第一定律與慣性', src='力和運動', badge='DSE 物理', say_map={})


V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='巴士急煞，點解向前衝？',
    cues=[{'id': 'a', 'text': '巴士急煞，點解企喺度嘅乘客會向前衝？'},
          {'id': 'b', 'text': '答案係慣性！'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        A('bus', -620, 400, 640, mv=[[860, 0, 'a', 1.6]], to='c-0.15'),
        S('急煞！', 660, 360, 80, '#E2483D', '#fff', at='a@急煞', to='c-0.15', k='slam', r=6),
        PER(200, 860, 250, hat='short', robe='#3FAE6B', face='o', sweat=True, r=22, at='a@向前衝', to='c-0.15', mv=[[60, 0, 'a@向前衝', 0.4]]),
        TX('慣性！', 560, 1020, 140, '#E2483D', at='b@慣性', to='c-0.15', k='slam'),
        PER(400, 1040, 280, hat='short', robe='#3FAE6B', face='grin', at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='bus', tag='香港現象', short='現象', label='第一步', bg='linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', wipe='#2B7A4B',
  cues=[{'id': 'a', 'text': '第一步，香港現象。搭巴士企喺度，巴士急煞，你會向前衝；'},
        {'id': 'b', 'text': '巴士突然開車，你又會向後傾。'},
        {'id': 'c', 'text': '唔係有人推你，而係你嘅身體，想保持原本嘅運動狀態。'}],
  beats=[
   ('a', [A('bus', 40, 360, 560, m=['bob']),
          D(620, 420, 420, w=420, h=200, bare=True, items=[{'t': 'arrow', 'a': [20, 100], 'b': [380, 100], 'color': '#3FAE6B', 'w': 16, 'label': '巴士行駛', 'lp': [0, -40]}]),
          PER(380, 850, 300, hat='short', robe='#3FAE6B', face='o', r=24, at='a@急煞', to='b', mv=[[50, 0, 'a@急煞', 0.35]]),
          PER(380, 850, 300, hat='short', robe='#3FAE6B', face='smile', to='a@急煞'),
          S('急煞 → 向前衝', 580, 750, 56, '#E2483D', '#fff', at='a@向前衝', to='b', k='slam', r=3),
          PER(380, 850, 300, hat='short', robe='#3FAE6B', face='o', sweat=True, r=-22, at='b@向後傾', mv=[[-50, 0, 'b@向後傾', 0.35]], to='c'),
          S('開車 → 向後傾', 40, 750, 56, '#4A6FD8', '#fff', at='b@向後傾', to='c', k='slam', r=-3),
          PER(380, 850, 300, hat='short', robe='#3FAE6B', face='flat', at='c'),
          BUB('冇人推我㗎！', 600, 860, 46, at='c@推你'),
          S('保持原本運動狀態', 180, 1170, 66, '#2B2140', '#FFD84D', at='c@保持', k='slam', r=-2)])],
  card=dict(hd='【香港現象】', rows=[('急煞：', '乘客<em>向前衝</em>'), ('開車：', '乘客<em>向後傾</em>'),
                                    ('原因：', '身體保持原本運動狀態')])),

 dict(file='law', tag='背後原理', short='原理', label='第二步', bg='linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', wipe='#2C4594',
  cues=[{'id': 'a', 'text': '第二步，背後原理。牛頓第一定律：如果冇淨力，'},
        {'id': 'b', 'text': '靜止嘅物體會保持靜止，運動嘅物體會保持勻速直線運動。'},
        {'id': 'c', 'text': '呢種保持原本狀態嘅特性，叫慣性，inertia；質量越大，慣性越大。'}],
  beats=[
   ('a', [BX('<h3>牛頓第一定律</h3>淨力 ＝ 0 →<br>靜止 → <em>保持靜止</em><br>運動 → <em>保持勻速直線</em>', 120, 350, 840, style='font-size:54px;text-align:center'),
          D(0, 830, 1080, w=1080, h=260, items=[
              {'t': 'line', 'pts': [[20, 150], [1060, 150], [1060, 240], [20, 240]], 'fill': '#DFF4FF', 'color': '#2B2140', 'close': True, 'w': 6},
              {'t': 'text', 'x': 540, 'y': 214, 'text': '冰面：摩擦力幾乎係零', 'fs': 40, 'color': '#2C4594'}], bare=True, at='b@勻速'),
          A('ball', 40, 880, 120, opt={'color': '#8E96A8'}, at='b@勻速', mv=[[860, 0, 'b@勻速', 3.0]], m=['spin'])]),
   ('c', [TX('慣性 inertia', 200, 380, 110, '#E2483D', k='zoom'),
          A('crate', 140, 640, 220, opt={'text': '1 kg', 'fs': 60}, at='c@質量'),
          A('crate', 520, 560, 400, opt={'text': '1000 kg', 'fs': 48, 'color': '#C98A4A'}, at='c@質量+0.3'),
          S('慣性細', 140, 900, 54, '#3FAE6B', '#fff', at='c@越大'),
          S('慣性大', 600, 960, 60, '#E2483D', '#fff', at='c@慣性越大', k='slam')])],
  card=dict(hd='【牛頓第一定律】', rows=[('淨力為零：', '靜止 或 <em>勻速直線運動</em>'), ('慣性：', '保持原本運動狀態'),
                                      ('質量：', '質量越大，<em>慣性越大</em>')])),

 dict(file='exam', tag='考試點用', short='考試', label='第三步', bg='linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)', wipe='#A3271F',
  cues=[{'id': 'a', 'text': '第三步，考試點用。考解釋題，記住三步：'},
        {'id': 'b', 'text': '第一，乘客原本同巴士，以同一速度行；'},
        {'id': 'c', 'text': '第二，巴士減速，乘客腳底受摩擦力，一齊減速；'},
        {'id': 'd', 'text': '第三，上身因為慣性保持原速，所以向前衝。'},
        {'id': 'e', 'text': '仲有，淨力係零唔代表靜止，可以係勻速。'}],
  beats=[
   ('a', [S('解釋題 3 步', 300, 350, 70, '#2B2140', '#FFD84D', k='slam', r=-2),
          BX('<b style="color:#3FAE6B">①</b> 乘客原本同巴士<em>同速</em>', 60, 500, 960, at='b', k='left', style='font-size:52px'),
          BX('<b style="color:#4A6FD8">②</b> 巴士減速，<em>腳</em>受摩擦力一齊減速', 60, 680, 960, at='c', k='left', style='font-size:52px'),
          BX('<b style="color:#E2483D">③</b> 上身因<em>慣性</em>保持原速 → 向前衝', 60, 860, 960, at='d', k='left', style='font-size:52px'),
          S('淨力 ＝ 0 ≠ 靜止', 120, 1080, 66, '#E2483D', '#fff', at='e@淨力', k='slam', r=-3),
          S('可以係勻速', 600, 1220, 54, '#3FAE6B', '#fff', at='e@勻速', k='slam', r=3)])],
  card=dict(hd='【答題三步】', rows=[('①', '原本同巴士<em>同速</em>'), ('②', '巴士減速，腳受摩擦力減速'),
                                    ('③', '上身因<em>慣性</em>保持原速 → 向前衝'), '>淨力 ＝ 0：靜止 或 勻速'])),
]

V['ending'] = dict(
    say=['一，冇淨力，就保持靜止或者勻速；', '二，慣性同質量有關，質量越大，慣性越大；', '三，答題三步：原本同速、腳受力、上身慣性。'],
    rows=[('淨力 ＝ 0 → <em>靜止或勻速</em>', '牛頓第一定律'),
          ('質量越大，<em>慣性越大</em>', '慣性：保持原本運動狀態'),
          ('答題三步', '原本同速 → 腳受力 → 上身慣性')],
    els=[A('bus', 30, 1500, 300, m=['bob']),
         PER(820, 1520, 200, hat='short', robe='#3FAE6B', face='grin', m=['bob'])])
