# W5 干涉與路程差｜格式：60 秒例題（波動 → 波的本質）
# 計算（Python 核對）：λ = 340 ÷ 680 = 0.50 m ✓
#   P：5.0 − 4.0 = 1.0 m = 2λ → 相長 ✓；Q：4.75 − 4.0 = 0.75 m = 1.5λ → 相消 ✓
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
TWO = {'w': 800, 'h': 700, 'mode': 'two', 'lambda': 64, 'f': 0.5, 'sep': 192, 'sy': 640}
# 題目圖（diagram 900×560，示意，唔按比例）
SP = lambda x, y, t: [{'t': 'box', 'c': [x, y], 'w': 90, 'h': 120, 'color': '#3B3F52'}, {'t': 'dot', 'c': [x, y], 'r': 26, 'color': '#8E96A8'}, {'t': 'text', 'x': x, 'y': y + 104, 'text': t, 'fs': 40}]
LAY = SP(140, 140, 'S₁') + SP(140, 420, 'S₂')
PQ = [{'t': 'dot', 'c': [780, 200], 'r': 22, 'color': '#FFD84D', 'label': 'P', 'lp': [40, 12]}]
PL = [{'t': 'line', 'pts': [[185, 140], [780, 200]], 'w': 5, 'color': '#1F6FA8'}, {'t': 'line', 'pts': [[185, 420], [780, 200]], 'w': 5, 'color': '#E2483D'},
      {'t': 'text', 'x': 480, 'y': 140, 'text': '4.0 m', 'fs': 40, 'color': '#1F6FA8'}, {'t': 'text', 'x': 480, 'y': 380, 'text': '5.0 m', 'fs': 40, 'color': '#A3271F'}]
QQ = [{'t': 'dot', 'c': [780, 440], 'r': 22, 'color': '#FFD84D', 'label': 'Q', 'lp': [40, 12]},
      {'t': 'line', 'pts': [[185, 140], [780, 440]], 'w': 5, 'color': '#1F6FA8', 'dash': True}, {'t': 'line', 'pts': [[185, 420], [780, 440]], 'w': 5, 'color': '#E2483D', 'dash': True},
      {'t': 'text', 'x': 600, 'y': 410, 'text': '4.0 m', 'fs': 36, 'color': '#1F6FA8'}, {'t': 'text', 'x': 470, 'y': 480, 'text': '4.75 m', 'fs': 36, 'color': '#A3271F'}]

V = dict(slug='w05_interference', title='干涉與路程差', src='波動', badge='DSE 物理', say_map={'λ': 'lambda'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='兩個喇叭，忽大忽細？',
    cues=[{'id': 'a', 'text': '兩個揚聲器播同一個音，點解行幾步，聲音會忽大忽細？'},
          {'id': 'b', 'text': '用一條例題拆解干涉，'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('ripple', 140, 340, 800, 700, TWO, to='c-0.15'),
        S('大聲', 200, 1070, 62, '#E2483D', '#fff', at='a@忽大', to='c-0.15', k='slam', r=-3),
        S('細聲', 680, 1070, 62, '#1F6FA8', '#fff', at='a@忽細', to='c-0.15', k='slam', r=3),
    ])])

QBOX = ('<h3>例題</h3>兩個<em>同相</em>揚聲器發出 <em>680 Hz</em> 聲波（聲速 340 m s⁻¹）。'
        '<br>P 點距離兩者 4.0 m 同 5.0 m；Q 點距離 4.0 m 同 4.75 m。<br>P、Q 係大聲定細聲？')

V['acts'] = [
 dict(file='question', tag='題目', short='題目', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，題目。兩個同相揚聲器，發出六百八十赫茲嘅聲波，聲速三百四十米每秒。'},
        {'id': 'b', 'text': 'P 點距離兩個揚聲器四米同五米；Q 點距離四米同四點七五米。'},
        {'id': 'c', 'text': '問：P 同 Q 點係大聲定細聲？'}],
  beats=[
   ('a', [BX(QBOX, 50, 340, 980, style='font-size:42px'),
          D(90, 690, 900, w=900, h=560, bare=True, items=LAY, at='a@揚聲器'),
          D(90, 690, 900, w=900, h=560, bare=True, items=PL + PQ, at='b@P 點'),
          D(90, 690, 900, w=900, h=560, bare=True, items=QQ, at='b@Q 點')])]),

 dict(file='solve', tag='畫圖列式', short='列式', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，畫圖列式。先計波長，三百四十除六百八十，零點五米。'},
        {'id': 'b', 'text': '干涉睇路程差：P 點係五減四，一米，即係兩個波長，整數倍，波峰遇波峰，相長干涉，大聲。'},
        {'id': 'c', 'text': 'Q 點係零點七五米，即係一點五個波長，半整數倍，波峰遇波谷，相消干涉，細聲。'}],
  beats=[
   ('a', [TEX(r'\lambda=\frac{340}{680}=0.50\ \mathrm{m}', 270, 360, 74),
          DYN('ripple', 240, 560, 600, 520, dict(TWO, w=600, h=520, sy=480, sep=150, **{'lambda': 50})),
          TEX(r'P:\ 5.0-4.0=1.0\ \mathrm{m}=2\lambda', 100, 1100, 56, fg='#A3271F', at='b@五減四', to='c'),
          S('相長 → 大聲', 650, 1210, 52, '#E2483D', '#fff', at='b@相長', to='c'),
          TEX(r'Q:\ 4.75-4.0=0.75\ \mathrm{m}=1.5\lambda', 60, 1100, 54, fg='#1F6FA8', at='c'),
          S('相消 → 細聲', 650, 1210, 52, '#1F6FA8', '#fff', at='c@相消')])]),

 dict(file='answer', tag='陷阱＋答案', short='答案', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，記住條件：同相波源，路程差係 n 個波長，相長；係 n 加二分一個波長，相消。'},
        {'id': 'b', 'text': '陷阱一：兩個波源一定要相干，即係頻率相同、相位差固定。'},
        {'id': 'c', 'text': '陷阱二：如果兩個揚聲器反相，結果就要倒轉。'}],
  beats=[
   ('a', [TEX(r'\Delta=n\lambda', 140, 380, 72), S('相長', 640, 400, 60, '#E2483D', '#fff', at='a@相長'),
          TEX(r'\Delta=(n+\tfrac{1}{2})\lambda', 100, 540, 68, at='a@二分一'), S('相消', 640, 560, 60, '#1F6FA8', '#fff', at='a@相消'),
          S('相干：f 相同、相位差固定', 160, 720, 58, '#5B3FA8', '#fff', at='b@相干', k='slam', r=-2),
          S('反相 → 結果倒轉', 280, 870, 62, '#E2483D', '#fff', at='c@反相', k='slam', r=2),
          S('P 大聲', 230, 1030, 60, '#E2483D', '#fff', at='a'), S('Q 細聲', 600, 1030, 60, '#1F6FA8', '#fff', at='a')])],
  card=dict(hd='【干涉】', rows=[('同相：', '路程差 nλ → <em>相長</em>'), ('同相：', '路程差 (n + ½)λ → <em>相消</em>'),
                                ('條件：', '相干波源'), ('反相：', '結果倒轉'), '>呢題：P（2λ）大聲；Q（1.5λ）細聲'])),
]

V['ending'] = dict(
    say=['一，干涉睇路程差；', '二，整數倍波長相長，半整數倍相消；', '三，波源要相干，反相就倒轉。'],
    rows=[('睇<em>路程差</em>', '先計 λ = v ÷ f'),
          ('nλ：<em>相長</em>；(n + ½)λ：<em>相消</em>', '同相波源'),
          ('要<em>相干</em>；反相就倒轉', 'f 相同、相位差固定')],
    els=[DYN('ripple', 40, 1480, 300, 260, TWO), A('star', 860, 1520, 130, m=['spin'])])
