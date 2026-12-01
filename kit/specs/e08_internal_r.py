# E8 內阻｜格式：60 秒例題（電和磁 → 電路）
# 計算（Python 核對）：ε = 6.0 V，r = 1.0 Ω，R = 5.0 Ω → I = 6.0 ÷ (5.0 + 1.0) = 1.0 A ✓
#   端電壓 V = IR = 5.0 V ✓ = ε − Ir = 6.0 − 1.0 ✓；短路 R = 0 → I = ε ÷ r = 6.0 A ✓
BAT = [{'t': 'line', 'pts': [[190, 140], [330, 140], [330, 430], [190, 430]], 'close': True, 'w': 4, 'color': '#A3271F', 'dash': True}]
CIRC = loop(260, 80, 760, 480) + cell(260, 210, vert=True) + res(260, 350, 'r = 1.0 Ω', vert=True, lp=(80, 14), fs=36) + \
       res(760, 280, 'R = 5.0 Ω', vert=True, lp=(-210, 14), fs=36) + BAT + text(470, 150, 'ε = 6.0 V', 40, '#A3271F')
VM = wire((260, 110), (100, 110), (100, 240)) + wire((100, 320), (100, 455), (260, 455)) + junc(260, 110) + junc(260, 455) + meter(100, 280, 'V')
FL = {'w': 900, 'h': 560, 'path': [[260, 480], [260, 80], [760, 80], [760, 480]], 'closed': True, 'n': 14, 'speed': 80}

V = dict(slug='e08_internal_r', title='內阻', src='電和磁', badge='DSE 物理',
         say_map={'ε': 'epsilon', 'emf': 'E M F', 'Ir': 'I R 細楷'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='6 V 電池，點解得 5 V？',
    cues=[{'id': 'a', 'text': '六伏特電池，點解接上電路只量到五伏特？'},
          {'id': 'b', 'text': '題目、列式、答案，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=560, items=CIRC + VM, to='c-0.15'),
        S('6 V → 5 V？', 330, 1000, 70, '#E2483D', '#fff', at='a@五伏特', to='c-0.15', k='slam', r=-3),
        TEX(r'\varepsilon=I(R+r)', 320, 1060, 80, at='c', keep=True),
    ])])

QBOX = '<h3>例題</h3>電池 emf <em>6.0 V</em>，內阻 <em>1.0 Ω</em>，接 <em>5.0 Ω</em> 電阻。<br>求電流同電池兩端電壓。'

V['acts'] = [
 dict(file='question', tag='題目', short='題目', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，題目。電池電動勢六伏特，內阻一歐姆，接一個五歐姆電阻。'},
        {'id': 'b', 'text': '求電流，同埋伏特計接喺電池兩端讀到幾多。'}],
  beats=[
   ('a', [BX(QBOX, 50, 340, 980, style='font-size:44px'),
          D(90, 640, 900, w=900, h=560, items=CIRC, at='a@內阻'),
          D(90, 640, 900, w=900, h=560, bare=True, items=VM, at='b@伏特計')])],
  card=dict(hd='【題目】', rows=[('電池：', 'ε = 6.0 V，r = 1.0 Ω'), ('外電阻：', 'R = 5.0 Ω'), ('求：', 'I、端電壓')])),

 dict(file='solve', tag='畫圖列式', short='列式', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，電池入面都有電阻，叫內阻，internal resistance，同外電阻串聯。'},
        {'id': 'b', 'text': '所以 ε 等於 I 乘 R 加 r。電流等於六除六，一安培。',
         'say': '所以 epsilon 等於 I 乘大楷 R 加細楷 r。電流等於六除六，一安培。'},
        {'id': 'c', 'text': '電池兩端電壓，叫端電壓，等於 ε 減 I r，六減一，五伏特。',
         'say': '電池兩端電壓，叫端電壓，等於 epsilon 減 I 乘細楷 r，六減一，五伏特。'},
        {'id': 'd', 'text': '嗰一伏特就係喺內阻度損失咗。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=560, items=CIRC),
          DYN('flow', 90, 340, 900, 560, FL, at='b'),
          TEX(r'\varepsilon=I(R+r)\Rightarrow I=\frac{6.0}{5.0+1.0}=1.0\ \mathrm{A}', 60, 940, 56, at='b'),
          TEX(r'V=\varepsilon-Ir=6.0-1.0=5.0\ \mathrm{V}', 140, 1080, 60, fg='#A3271F', at='c'),
          S('內阻食咗 1.0 V', 330, 1210, 58, '#E2483D', '#fff', at='d@損失', k='slam', r=-2)])],
  card=dict(hd='【列式】', rows=[('公式：', 'ε = I(R + r)'), ('電流：', 'I = <em>1.0 A</em>'), ('端電壓：', 'V = ε − Ir = <em>5.0 V</em>')])),

 dict(file='answer', tag='陷阱＋答案', short='答案', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '答案：電流一安培，端電壓五伏特。'},
        {'id': 'b', 'text': '陷阱：有電流流過時，伏特計讀到嘅係端電壓，唔係電動勢；冇電流先等於電動勢。'},
        {'id': 'c', 'text': '仲有，如果短路，外電阻係零，電流等於六除一，六安培，電池會好熱，好危險。'}],
  beats=[
   ('a', [BX('<h3>答案</h3>I = <em>1.0 A</em>｜端電壓 = <em>5.0 V</em>', 60, 350, 960, style='font-size:52px'),
          S('有電流：伏特計讀數 < ε', 190, 640, 58, '#E2483D', '#fff', at='b@端電壓', k='slam'),
          S('冇電流：讀數 = ε', 280, 760, 58, '#3FAE6B', '#fff', at='b@冇電流', k='slam'),
          S('短路 R = 0', 120, 935, 54, '#5B3FA8', '#fff', at='c@短路'),
          TEX(r'I=\frac{\varepsilon}{r}=\frac{6.0}{1.0}=6.0\ \mathrm{A}', 450, 910, 58, at='c@六安培'),
          S('短路：電池發熱，危險！', 230, 1110, 58, '#2B2140', '#FFD84D', at='c@好熱', k='slam', r=-2)])],
  card=dict(hd='【答案】', rows=[('電流：', 'I = 1.0 A'), ('端電壓：', '5.0 V'), ('有電流：', '<em>V < ε</em>'), ('短路：', 'I = ε ÷ r = 6.0 A')])),
]

V['ending'] = dict(
    say=['一，ε 等於 I 乘 R 加 r；', '二，端電壓等於 ε 減 I r；', '三，有電流時伏特計讀數細過電動勢。'],
    rows=[('ε = <em>I(R + r)</em>', '內阻同外電阻串聯'),
          ('端電壓 <em>V = ε − Ir</em>', 'Ir：內阻損失'),
          ('有電流：<em>V < ε</em>', '短路 I = ε ÷ r')],
    els=[D(40, 1490, 480, w=900, h=560, items=CIRC + VM), TEX(r'V=\varepsilon-Ir', 600, 1520, 60)])
