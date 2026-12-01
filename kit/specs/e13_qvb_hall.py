# E13 移動電荷受力與霍爾效應｜格式：概念三幕（電和磁 → 電磁學）
# 計算（Python 核對）：電子 v = 2.0 × 10⁶ m s⁻¹，B = 0.050 T，垂直 → F = QvB = 1.6 × 10⁻¹⁴ N ✓
#   霍爾電壓：B = 0.10 T，I = 0.020 A，n = 1.0 × 10²² m⁻³，t = 1.0 × 10⁻³ m → V<sub>H</sub> = BI ÷ nQt = 1.25 × 10⁻³ V（示意，片中只出公式）
# 方向：B 入紙（×）；正電荷向右 → 左手定則 F 向上；電子向右 → F 向下 ✓
FIELD = [{'t': 'line', 'pts': [[30, 30], [870, 30], [870, 570], [30, 570]], 'close': True, 'fill': '#F3EEFF', 'w': 0}] + bfield(100, 90, 800, 530, 110)
POSQ = charge(260, 300, '+', 44, 54) + arrow((320, 300), (480, 300), '#1F6FA8', 9, 'v', [0, -24], 44) + arrow((260, 240), (260, 100), '#3FAE6B', 11, 'F', [40, 0], 48)
ELEC = charge(620, 300, '-', 44, 54) + arrow((680, 300), (840, 300), '#1F6FA8', 9, 'v', [0, -24], 44) + arrow((620, 360), (620, 500), '#3FAE6B', 11, 'F', [40, 0], 48)
FIELDC = [{'t': 'line', 'pts': [[30, 30], [870, 30], [870, 870], [30, 870]], 'close': True, 'fill': '#F3EEFF', 'w': 0}] + bfield(100, 100, 800, 800, 116, into=False, color='#9C86D8')
# 圓周運動用「出紙」磁場（·）：電子逆時針轉，F 指向圓心 ✓
CIRC = {'w': 800, 'h': 800, 'R': 260, 'v': 1.0, 'r': 1.0, 'vel': True, 'acc': True, 'accLabel': 'F'}
HALL = [{'t': 'line', 'pts': [[120, 200], [780, 200], [780, 400], [120, 400]], 'close': True, 'fill': '#DDF1FF', 'w': 6, 'color': '#2B2140'}] + \
       arrow((40, 300), (110, 300), '#E2483D', 8, 'I', [0, -24], 44) + arrow((790, 300), (860, 300), '#E2483D', 8) + \
       text(450, 175, '+ + + + + + +', 46, '#E2483D') + text(450, 455, '− − − − − − −', 46, '#4A7DFF') + \
       wire((620, 200), (620, 100), (720, 100)) + wire((620, 400), (620, 520), (720, 520)) + meter(760, 310, 'V', lp=(0, -60)) + \
       wire((720, 100), (760, 100), (760, 270)) + wire((720, 520), (760, 520), (760, 350)) + \
       text(300, 560, 'B（入紙）', 40, '#5B3FA8') + text(840, 230, '霍爾電壓', 36, '#A3271F', 'start')
HALL_F = bfield(170, 240, 560, 360, 130, s=12)

V = dict(slug='e13_qvb_hall', title='移動電荷受力與霍爾效應', src='電和磁', badge='DSE 物理',
         say_map={'QvB sin θ': 'Q V B sine theta', 'QvB': 'Q V B', 'nQt': 'N Q T'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='電子喺磁場點解會打圈？',
    cues=[{'id': 'a', 'text': '電子喺磁場入面，點解會打圈？'},
          {'id': 'b', 'text': '受力、圓周運動、霍爾效應，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(140, 330, 800, w=900, h=900, bare=True, items=FIELDC, to='c-0.15'),
        DYN('circle', 140, 330, 800, 800, CIRC, to='c-0.15'),
        S('打圈？', 420, 1150, 66, '#E2483D', '#fff', at='a@打圈', to='c-0.15', k='slam', r=-3),
        TEX(r'F=QvB\sin\theta', 320, 1150, 74, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='force', tag='受力', short='受力', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '電荷喺磁場入面移動，會受力，F 等於 QvB sin θ。',
         'say': '電荷喺磁場入面移動，會受力，F 等於 Q V B sine theta。'},
        {'id': 'b', 'text': '方向都係用左手定則，中指指住正電荷嘅運動方向；'},
        {'id': 'c', 'text': '如果係電子，帶負電，力嘅方向要反轉。'},
        {'id': 'd', 'text': '二百萬米每秒嘅電子，喺零點零五特斯拉，受力一點六乘十嘅負十四次方牛頓。'}],
  beats=[
   ('a', [TEX(r'F=QvB\sin\theta', 320, 340, 80, k='zoom'),
          D(90, 500, 900, w=900, h=600, bare=True, items=FIELD),
          D(90, 500, 900, w=900, h=600, bare=True, items=POSQ, at='b'),
          D(90, 500, 900, w=900, h=600, bare=True, items=ELEC, at='c'),
          S('電子：反轉！', 640, 1120, 54, '#E2483D', '#fff', at='c@反轉', to='d-0.1', k='slam'),
          TEX(r'F=(1.6\times10^{-19})(2.0\times10^6)(0.050)=1.6\times10^{-14}\ \mathrm{N}', 30, 1150, 44, fg='#A3271F', at='d')])],
  card=dict(hd='【受力】', rows=[('公式：', 'F = QvB sin θ'), ('方向：', '左手：中指 = 正電荷運動方向'), ('電子：', '方向<em>反轉</em>')])),

 dict(file='circle', tag='圓周運動', short='圓周', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '呢個力永遠同速度垂直，所以只會改變方向，唔會改變速率，亦唔做功。'},
        {'id': 'b', 'text': '電荷會做勻速圓周運動，磁力就係向心力。'}],
  beats=[
   ('a', [D(140, 330, 800, w=900, h=900, bare=True, items=FIELDC),
          DYN('circle', 140, 330, 800, 800, CIRC),
          S('F ⊥ v：唔做功', 320, 1150, 60, '#E2483D', '#fff', at='a@垂直', to='b-0.1', k='slam'),
          S('磁力 = 向心力', 340, 1150, 60, '#2B2140', '#FFD84D', at='b@向心力', k='slam', r=-2)])],
  card=dict(hd='【圓周運動】', rows=[('方向：', 'F ⊥ v：<em>只改方向</em>'), ('速率：', '不變，磁力<em>唔做功</em>'), ('結果：', '磁力 = 向心力')])),

 dict(file='hall', tag='霍爾效應', short='霍爾', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '電流流過一塊薄片，電荷受磁力推去一邊，兩邊就出現電壓，叫霍爾電壓，'},
        {'id': 'b', 'text': 'V H 等於 BI 除 nQt。n 係每立方米嘅載流子數目。', 'say': 'V H 等於 B I 除 N Q T。N 係每立方米嘅載流子數目。'},
        {'id': 'c', 'text': '半導體 n 細，霍爾電壓大，所以霍爾探測器用半導體，'},
        {'id': 'd', 'text': '用嚟量度磁場：V H 同 B 成正比。', 'say': '用嚟量度磁場：V H 同 B 成正比。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=600, bare=True, items=HALL + HALL_F),
          TEX(r'V_H=\frac{BI}{nQt}', 360, 980, 84, at='b'),
          S('半導體：n 細 → 霍爾電壓大', 210, 1150, 56, '#5B3FA8', '#fff', at='c@半導體', to='d-0.1'),
          S('霍爾探測器：霍爾電壓 ∝ B', 220, 1150, 58, '#2B2140', '#FFD84D', at='d', k='slam', r=-2)])],
  card=dict(hd='【霍爾效應】', rows=[('公式：', 'V<sub>H</sub> = BI ÷ nQt'), ('半導體：', 'n 細 → <em>V<sub>H</sub> 大</em>'), ('用途：', '霍爾探測器，<em>V<sub>H</sub> ∝ B</em>')])),
]

V['ending'] = dict(
    say=['一，F 等於 QvB sin θ，電子方向要反轉；', '二，磁力同速度垂直，唔做功；', '三，霍爾電壓同 B 成正比，用嚟量磁場。'],
    rows=[('F = <em>QvB sin θ</em>', '左手定則；電子反轉'),
          ('F ⊥ v：<em>唔做功</em>', '勻速圓周運動'),
          ('V<sub>H</sub> = <em>BI ÷ nQt</em>', '霍爾探測器量 B')],
    els=[D(40, 1480, 460, w=900, h=600, bare=True, items=HALL), TEX(r'F=QvB', 620, 1510, 64)])
