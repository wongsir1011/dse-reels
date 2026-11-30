# F4 勻加速運動方程｜格式：公式拆解（力和運動 → 位置和移動）
# 快題：u = 10 m s⁻¹，a = 2 m s⁻²，t = 5 s
#   v = 10 + 2×5 = 20 m s⁻¹ ✓；s = 10×5 + ½×2×5² = 50 + 25 = 75 m ✓
#   核對：v² = 400；u² + 2as = 100 + 2×2×75 = 400 ✓；s = ½(10+20)×5 = 75 ✓
EQ = [r'v=u+at', r's=\tfrac{1}{2}(u+v)t', r's=ut+\tfrac{1}{2}at^2', r'v^2=u^2+2as']

V = dict(slug='f04_suvat', title='勻加速運動方程', src='力和運動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='四條公式 90 秒揀啱',
    cues=[{'id': 'a', 'text': '四條運動方程，點樣先唔會揀錯？'},
          {'id': 'b', 'text': '由公式、符號到快題，逐步拆解。'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        TEX(EQ[0], 90, 380, 72, at='a@四條', to='c-0.15', r=-4, m=['float']),
        TEX(EQ[1], 540, 470, 64, at='a@四條+0.2', to='c-0.15', r=3, m=['float']),
        TEX(EQ[2], 80, 640, 64, at='a@四條+0.4', to='c-0.15', r=2, m=['float']),
        TEX(EQ[3], 520, 760, 70, at='a@四條+0.6', to='c-0.15', r=-3, m=['float']),
        TX('？', 450, 900, 200, at='a@揀錯', to='c-0.15', m=['sway']),
        S('公式', 120, 1150, 60, '#E2483D', '#fff', at='b@公式', to='c-0.15', k='slam', r=-4),
        S('符號', 420, 1150, 60, '#4A6FD8', '#fff', at='b@符號', to='c-0.15', k='slam', r=3),
        S('快題', 720, 1150, 60, '#3FAE6B', '#fff', at='b@快題', to='c-0.15', k='slam', r=-2),
        A('car', 680, 1060, 300, at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='formulas', tag='四條公式', short='公式', label='第一步', bg='linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', wipe='#2B7A4B',
  cues=[{'id': 'a', 'text': '第一步，公式。勻加速直線運動，有四條方程，'},
        {'id': 'b', 'text': '涉及五個量：初速 u、末速 v、加速度 a、位移 s、時間 t。'}],
  beats=[
   ('a', [TEX(EQ[0], 120, 360, 84, at='a@四條'),
          TEX(EQ[1], 120, 520, 78, at='a@四條+0.25'),
          TEX(EQ[2], 120, 690, 78, at='a@四條+0.5'),
          TEX(EQ[3], 120, 860, 84, at='a@四條+0.75'),
          TX('①', 30, 380, 70, '#3FAE6B', at='a@四條'), TX('②', 30, 540, 70, '#3FAE6B', at='a@四條+0.25'),
          TX('③', 30, 710, 70, '#3FAE6B', at='a@四條+0.5'), TX('④', 30, 880, 70, '#3FAE6B', at='a@四條+0.75'),
          A('coin', 40, 1060, 190, opt={'text': 'u', 'color': '#4A6FD8', 'fs': 130}, at='b@初速'),
          A('coin', 240, 1060, 190, opt={'text': 'v', 'color': '#E2483D', 'fs': 130}, at='b@末速'),
          A('coin', 440, 1060, 190, opt={'text': 'a', 'color': '#F2A600', 'fs': 130}, at='b@加速度'),
          A('coin', 640, 1060, 190, opt={'text': 's', 'color': '#3FAE6B', 'fs': 130}, at='b@位移'),
          A('coin', 840, 1060, 190, opt={'text': 't', 'color': '#8A5FD0', 'fs': 130}, at='b@時間')])],
  card=dict(hd='【四條方程】', rows=['① v = u + at', '② s = ½(u + v)t', '③ s = ut + ½at²', '④ v² = u² + 2as',
                                   '>五個量：u、v、a、s、t'])),

 dict(file='symbols', tag='每個符號', short='符號', label='第二步', bg='linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', wipe='#2C4594',
  cues=[{'id': 'a', 'text': '第二步，每個符號。u 係初速，v 係末速，單位都係米每秒；'},
        {'id': 'b', 'text': 'a 係加速度，米每二次方秒；s 係位移，米；t 係時間，秒。'},
        {'id': 'c', 'text': '記住兩點：只可以用喺勻加速直線運動；'},
        {'id': 'd', 'text': '計之前先定正方向，相反方向就要加負號。'}],
  beats=[
   ('a', [BX('<div class="ln"><b style="color:#4A6FD8">u</b><span>初速</span><span>m s⁻¹</span></div>', 120, 360, 840, style='font-size:58px;padding:6px 40px', at='a@初速'),
          BX('<div class="ln"><b style="color:#E2483D">v</b><span>末速</span><span>m s⁻¹</span></div>', 120, 490, 840, style='font-size:58px;padding:6px 40px', at='a@末速'),
          BX('<div class="ln"><b style="color:#F2A600">a</b><span>加速度</span><span>m s⁻²</span></div>', 120, 620, 840, style='font-size:58px;padding:6px 40px', at='b@加速度'),
          BX('<div class="ln"><b style="color:#3FAE6B">s</b><span>位移</span><span>m</span></div>', 120, 750, 840, style='font-size:58px;padding:6px 40px', at='b@位移'),
          BX('<div class="ln"><b style="color:#8A5FD0">t</b><span>時間</span><span>s</span></div>', 120, 880, 840, style='font-size:58px;padding:6px 40px', at='b@時間'),
          ]),
   ('c', [S('只限：勻加速 ＋ 直線', 150, 400, 70, '#2B2140', '#FFD84D', at='c@只可以', k='slam', r=-2),
          D(90, 620, 900, w=900, h=300, bare=True, at='d@正方向', items=[
              {'t': 'arrow', 'a': [470, 90], 'b': [820, 90], 'color': '#3FAE6B', 'w': 14, 'label': '＋ 正方向', 'lp': [0, -34], 'fs': 44},
              {'t': 'arrow', 'a': [430, 220], 'b': [80, 220], 'color': '#E2483D', 'w': 14, 'label': '− 相反方向', 'lp': [0, 64], 'fs': 44},
              {'t': 'dot', 'c': [450, 155], 'r': 34, 'color': '#FFD84D'}]),
          S('反向取負號！', 300, 1060, 72, '#E2483D', '#fff', at='d@負號', k='slam', r=3)])],
  card=dict(hd='【用之前】', rows=[('適用：', '只限<em>勻加速直線</em>運動'), ('方向：', '先定正方向，反向取負'),
                                ('s：', '係<em>位移</em>，唔係距離')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg='linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)', wipe='#A3271F',
  cues=[{'id': 'a', 'text': '第三步，快題。架車初速十米每秒，以二米每二次方秒加速五秒。'},
        {'id': 'b', 'text': '末速等於十加二乘五，二十米每秒；'},
        {'id': 'c', 'text': '位移等於十乘五，加半乘二乘五嘅二次方，七十五米。'},
        {'id': 'd', 'text': '用第四條核對：二十嘅二次方係四百，十嘅二次方加二乘二乘七十五，都係四百。'}],
  beats=[
   ('a', [A('car', 40, 360, 300, mv=[[640, 0, 'a@加速', 3.2]], m=['bob']),
          S('u = 10 m s⁻¹', 60, 620, 50, '#4A6FD8', '#fff', at='a@初速', r=-2),
          S('a = 2 m s⁻²', 470, 620, 50, '#F2A600', '#fff', at='a@加速'),
          S('t = 5 s', 810, 620, 50, '#8A5FD0', '#fff', at='a@五秒', r=2),
          DYN('counter', 330, 790, 460, 130, {'from': 10, 'to': 20, 'dur': 3.2, 'unit': 'm s⁻¹'}, at='a@加速',
              style='font-family:HKBlack;font-size:110px;color:#E2483D;text-align:center;white-space:nowrap', to='b-0.05'),
          TEX(r'v=10+2\times5=20\ \mathrm{m\,s^{-1}}', 90, 790, 66, at='b'),
          TEX(r's=10\times5+\tfrac{1}{2}\times2\times5^2=75\ \mathrm{m}', 50, 960, 60, at='c'),
          TEX(r'20^2=10^2+2(2)(75)=400\ \checkmark', 90, 1130, 60, fg='#2B7A4B', at='d@核對')])],
  card=dict(hd='【揀公式技巧】', rows=[('原則：', '冇提邊個量，就揀<em>唔包含佢</em>嘅公式'), ('冇 t：', 'v² = u² + 2as'),
                                    ('冇 a：', 's = ½(u + v)t'), ('冇 v：', 's = ut + ½at²')])),
]

V['ending'] = dict(
    say=['一，四條方程，五個量；', '二，只限勻加速直線，先定正方向；', '三，缺咩量，就揀唔包含佢嘅公式。'],
    rows=[('四條方程，<em>五個量</em>', 'u、v、a、s、t'),
          ('只限<em>勻加速直線</em>', '先定正方向，反向取負'),
          ('缺咩量，揀<em>唔包含佢</em>嘅公式', '冇 t 用 v² = u² + 2as')],
    els=[A('car', 40, 1560, 340, m=['bob']),
         TEX(EQ[3], 600, 1500, 56)])
