# F18 萬有引力與衛星軌道速率｜格式：公式拆解（力和運動 → 萬有引力）
# 計算（Python 核對）：G = 6.67 × 10⁻¹¹ N m² kg⁻²，M = 5.97 × 10²⁴ kg，R = 6.37 × 10⁶ m
#   g = GM ÷ R² = 9.813 ≈ 9.81 N kg⁻¹ ✓；r = 2R → g ÷ 4 = 2.453 ≈ 2.45 N kg⁻¹ ✓
#   ISS 離地 400 km：r = 6.77 × 10⁶ m；v = √(GM ÷ r) = 7669 ≈ 7.67 × 10³ m s⁻¹ ✓；T = 2πr ÷ v = 5546 s ≈ 92.4 min ✓
BG = ['linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#2B7A4B', '#2C4594', '#A3271F']
ORB = {'w': 900, 'h': 900, 'Rp': 230, 'rp': 340, 'T': 7}

V = dict(slug='f18_gravitation', title='萬有引力與衛星軌道速率', src='力和運動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='太空站點解唔會跌落嚟？',
    cues=[{'id': 'a', 'text': '國際太空站點解唔會跌落嚟？'},
          {'id': 'b', 'text': '由公式、符號到快題，'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('orbit', 90, 340, 900, 900, dict(ORB, label='ISS'), to='c-0.15'),
        S('一圈 ≈ 92 分鐘', 300, 1180, 60, '#2B2140', '#FFD84D', at='a@跌落', to='c-0.15', r=-2),
        TX('？', 840, 380, 160, at='a@跌落', to='c-0.15', m=['sway']),
        A('planet', 780, 1090, 220, at='c', keep=True, m=['spin']),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，公式。萬有引力定律：兩個質量互相吸引，引力等於 G M m 除 r 二次方，'},
        {'id': 'b', 'text': '距離加倍，引力變四分之一。'},
        {'id': 'c', 'text': '重力場強度 g 等於 G M 除 r 二次方，喺地面正正係九點八一。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=300, bare=True, items=[
              {'t': 'dot', 'c': [180, 150], 'r': 90, 'color': '#4A8BD8', 'label': 'M', 'lp': [0, 12]},
              {'t': 'dot', 'c': [720, 150], 'r': 50, 'color': '#FFD84D', 'label': 'm', 'lp': [0, 12]},
              {'t': 'arrow', 'a': [680, 150], 'b': [520, 150], 'color': '#E2483D', 'w': 12, 'label': 'F', 'lp': [0, -36]},
              {'t': 'arrow', 'a': [270, 150], 'b': [430, 150], 'color': '#E2483D', 'w': 12, 'label': 'F', 'lp': [0, -36]},
              {'t': 'line', 'pts': [[180, 270], [720, 270]], 'color': '#2C4594', 'w': 5},
              {'t': 'text', 'x': 450, 'y': 262, 'text': 'r', 'fs': 44, 'color': '#2C4594'}]),
          TEX(r'F=\frac{GMm}{r^2}', 300, 700, 96, at='a@等於'),
          S('r × 2 → F × ¼', 280, 950, 72, '#E2483D', '#fff', at='b@四分之一', k='slam', r=-2, to='c'),
          TEX(r'g=\frac{GM}{r^2}', 120, 940, 80, at='c'),
          S('地面 9.81 N kg⁻¹', 560, 970, 52, '#3FAE6B', '#fff', at='c@九點八一', r=2)])],
  card=dict(hd='【萬有引力】', rows=[('引力：', 'F = GMm ÷ r²'), ('平方反比：', 'r 加倍 → F 變 <em>¼</em>'),
                                    ('重力場強度：', 'g = GM ÷ r²（地面 9.81 N kg⁻¹）')])),

 dict(file='symbols', tag='每個符號', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，每個符號。G 係萬有引力常數。'},
        {'id': 'b', 'text': 'r 係兩個質心之間嘅距離，一定由地心度起，即係地球半徑加離地高度。'},
        {'id': 'c', 'text': '例如離地一個地球半徑，r 係二 R，g 就跌到四分之一，大約二點四五。'}],
  beats=[
   ('a', [TEX(r'G=6.67\times10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}', 80, 360, 56, k='zoom'),
          DYN('orbit', 140, 470, 800, 800, dict(ORB, w=800, h=800, Rp=200, rp=320, T=1e9, th0=0.6, rline=True), at='b@距離'),
          S('r ＝ R ＋ h（由地心度）', 160, 1230, 58, '#E2483D', '#fff', at='b@地心', k='slam', r=-2, to='c'),
          TEX(r'r=2R\ \Rightarrow\ g=\frac{9.81}{4}\approx2.45\ \mathrm{N\,kg^{-1}}', 40, 1210, 54, fg='#2C4594', at='c@二 R')])],
  card=dict(hd='【符號】', rows=[('G：', '6.67 × 10⁻¹¹ N m² kg⁻²'), ('r：', '<em>由地心度</em> = R + h'),
                                ('陷阱：', '唔好用離地高度做 r'), ('r = 2R：', 'g ≈ 2.45 N kg⁻¹')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，快題。衛星做圓周運動，向心力由萬有引力提供：'},
        {'id': 'b', 'text': 'G M m 除 r 二次方，等於 m v 二次方除 r，得出 v 等於開方 G M 除 r，同衛星質量無關。'},
        {'id': 'c', 'text': '國際太空站離地四百公里，v 大約每秒七點六七公里，大約九十二分鐘轉一圈。'},
        {'id': 'd', 'text': '佢唔係唔跌，係一路跌，但係橫向夠快，跌極都跌唔到落地。'}],
  beats=[
   ('a', [DYN('orbit', 190, 330, 700, 700, dict(ORB, w=700, h=700, Rp=180, rp=280, force=True, vel=True)),
          S('萬有引力 ＝ 向心力', 230, 1000, 62, '#E2483D', '#fff', at='a@萬有引力', k='slam', r=-2, to='b'),
          TEX(r'\frac{GMm}{r^2}=\frac{mv^2}{r}', 260, 990, 70, at='b@等於', to='c'),
          TEX(r'v=\sqrt{\frac{GM}{r}}', 330, 1150, 70, fg='#2C4594', at='b@開方', to='c'),
          TEX(r'v\approx7.67\times10^3\ \mathrm{m\,s^{-1}}', 160, 990, 64, fg='#2C4594', at='c@七點六七'),
          TEX(r'T=\frac{2\pi r}{v}\approx92.4\ \mathrm{min}', 200, 1150, 62, at='c@九十二'),
          S('一路跌，但橫向夠快', 260, 380, 58, '#2B2140', '#FFD84D', at='d@一路跌', k='slam')])],
  card=dict(hd='【衛星】', rows=[('向心力：', '= 萬有引力'), ('速率：', 'v = √(GM ÷ r)，<em>同衛星質量無關</em>'),
                                ('太空站：', '7.67 km s⁻¹，約 92 分鐘一圈')])),
]

V['ending'] = dict(
    say=['一，引力同距離二次方成反比；', '二，r 由地心度；', '三，衛星速率開方 G M 除 r，同衛星質量無關。'],
    rows=[('F = GMm ÷ r²：<em>平方反比</em>', 'r 加倍 → F 變 ¼'),
          ('r <em>由地心度</em>', 'r = R + h；地面 g = 9.81 N kg⁻¹'),
          ('v = √(GM ÷ r)', '同衛星質量無關；ISS ≈ 7.67 km s⁻¹')],
    els=[A('planet', 60, 1520, 200, m=['spin']),
         A('star', 840, 1540, 140, m=['spin'])])
