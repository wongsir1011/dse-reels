# W2 位移-距離圖 vs 位移-時間圖｜格式：圖像判讀（波動 → 波的本質）
# 計算（Python 核對）：A = 2.0 cm；λ = 0.40 m；f = 2.0 Hz → T = 0.50 s ✓；v = fλ = 0.80 m s⁻¹ ✓
# 粒子點郁：波向右，y(x, t) = A sin(2π(x/λ − ft)) → v_y = −2πfA cos(…)；峰前（右邊，斜率負）向上 ✓
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
import math
XS = [i / 100 for i in range(0, 81)]
SX = [[x, round(2 * math.sin(2 * math.pi * x / 0.40), 3)] for x in XS]
ST = [[t, round(2 * math.sin(2 * math.pi * 2.0 * t), 3)] for t in [i / 200 for i in range(0, 201)]]
SX2 = [[x, round(2 * math.sin(2 * math.pi * (x - 0.04) / 0.40), 3)] for x in XS]   # 下一刻：波右移 0.04 m
GD = dict(x=[0, 0.8], y=[-3, 3], xt=[0, 0.2, 0.4, 0.6, 0.8], yt=[-2, 0, 2], xl='x / m', yl='y / cm')
GT = dict(x=[0, 1.0], y=[-3, 3], xt=[0, 0.25, 0.5, 0.75, 1.0], yt=[-2, 0, 2], xl='t / s', yl='y / cm')
GX, GY, GW = 60, 360, 960

V = dict(slug='w02_wave_graphs', title='位移圖：距離 vs 時間', src='波動', badge='DSE 物理', say_map={'λ': 'lambda'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='一模一樣嘅圖，讀出唔同嘢',
    cues=[{'id': 'a', 'text': '兩幅圖一模一樣，點解一幅讀到波長，另一幅讀到週期？'},
          {'id': 'b', 'text': '三招，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        G(60, 360, 460, **GD, curves=[{'pts': SX}], draw=1.0, to='c-0.15'),
        G(560, 360, 460, **GT, curves=[{'pts': ST[:121]}], draw=1.0, to='c-0.15'),
        S('x / m', 160, 760, 60, '#1F6FA8', '#fff', at='a@波長', to='c-0.15', k='slam'),
        S('t / s', 680, 760, 60, '#5B3FA8', '#fff', at='a@週期', to='c-0.15', k='slam'),
        TX('？', 470, 880, 160, at='a@點解', to='c-0.15', m=['sway']),
    ])])

V['acts'] = [
 dict(file='dx', tag='位移-距離圖', short='距離圖', label='第一招', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一招，睇橫軸。橫軸係距離，就係位移-距離圖，好似同一刻幫成條波影張相。'},
        {'id': 'b', 'text': '由平衡位置去波峰係振幅，二厘米；'},
        {'id': 'c', 'text': '兩個相鄰波峰嘅距離係波長，零點四米。'}],
  beats=[
   ('a', [G(GX, GY, GW, **GD, curves=[{'pts': SX}], draw=1.4),
          S('同一刻嘅「相片」', 280, 1100, 66, '#1F6FA8', '#fff', at='a@影張相', k='slam', r=-2, to='b'),
          G(GX, GY, GW, **GD, bare=True, curves=[{'pts': [[0.1, 0], [0.1, 2]], 'color': '#E2483D'}], labels=[{'x': 0.17, 'y': 1.0, 'text': 'A = 2.0 cm', 'color': '#A3271F'}], at='b@振幅'),
          G(GX, GY, GW, **GD, bare=True, curves=[{'pts': [[0.1, 2.5], [0.5, 2.5]], 'color': '#3FAE6B'}], labels=[{'x': 0.3, 'y': 2.75, 'text': 'λ = 0.40 m', 'color': '#2B7A4B'}], at='c@波長')])],
  card=dict(hd='【位移-距離圖】', rows=[('意思：', '同一刻嘅「相片」'), ('讀：', '振幅 A、<em>波長 λ</em>'), ('呢題：', 'A = 2.0 cm，λ = 0.40 m')])),

 dict(file='dt', tag='位移-時間圖', short='時間圖', label='第二招', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二招，橫軸係時間，就係位移-時間圖，記錄某一粒粒子隨時間點樣郁。'},
        {'id': 'b', 'text': '重複一次所需嘅時間係週期，零點五秒，所以頻率係一除零點五，二赫茲。'},
        {'id': 'c', 'text': '兩幅圖一齊用，波速就等於 f λ，零點八米每秒。'}],
  beats=[
   ('a', [G(GX, GY, GW, **GT, curves=[{'pts': ST}], draw=2.5),
          S('一粒粒子嘅「錄影」', 270, 1100, 64, '#5B3FA8', '#fff', at='a@某一粒', k='slam', r=-2, to='b'),
          G(GX, GY, GW, **GT, bare=True, curves=[{'pts': [[0.125, 2.5], [0.625, 2.5]], 'color': '#3FAE6B'}], labels=[{'x': 0.375, 'y': 2.75, 'text': 'T = 0.50 s', 'color': '#2B7A4B'}], at='b@週期'),
          TEX(r'f=\frac{1}{T}=2.0\ \mathrm{Hz}', 290, 1060, 70, at='b@頻率', to='c'),
          TEX(r'v=f\lambda=2.0\times0.40=0.80\ \mathrm{m\,s^{-1}}', 70, 1060, 60, fg='#5B3FA8', at='c')])],
  card=dict(hd='【位移-時間圖】', rows=[('意思：', '一粒粒子嘅「錄影」'), ('讀：', '振幅 A、<em>週期 T</em>'), ('f：', '1 ÷ T = 2.0 Hz'),
                                     ('v：', 'fλ = <em>0.80 m s⁻¹</em>')])),

 dict(file='motion', tag='粒子點郁', short='陷阱', label='第三招', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '最常考：位移-距離圖上，某粒粒子下一刻向上定向下？'},
        {'id': 'b', 'text': '方法：將成條波沿傳播方向推前少少，睇嗰粒粒子去咗邊。'},
        {'id': 'c', 'text': '波向右傳，波峰前面嘅粒子會向上，波峰後面嘅粒子會向下；喺波峰嗰一刻，粒子速度係零。'}],
  beats=[
   ('a', [G(GX, GY, GW, **GD, curves=[{'pts': SX}], pts=[{'x': 0.17, 'y': round(2 * math.sin(2 * math.pi * .17 / .4), 2), 'label': 'P'},
                                                       {'x': 0.03, 'y': round(2 * math.sin(2 * math.pi * .03 / .4), 2), 'label': 'Q'},
                                                       {'x': 0.1, 'y': 2, 'label': 'R'}]),
          S('波 →', 780, 380, 56, '#3FAE6B', '#fff'),
          G(GX, GY, GW, **GD, bare=True, curves=[{'pts': SX2, 'color': '#8E96A8', 'dash': True}], at='b@推前'),
          S('P（峰前）↑', 120, 1040, 56, '#E2483D', '#fff', at='c@向上', k='slam', r=-2),
          S('Q（峰後）↓', 560, 1040, 56, '#2C4594', '#fff', at='c@向下', k='slam'),
          S('R（波峰）v = 0', 320, 1160, 54, '#2B2140', '#FFD84D', at='c@速度係零', k='slam', r=2)])],
  card=dict(hd='【粒子點郁】', rows=[('方法：', '將波沿傳播方向<em>推前少少</em>'), ('波向右：', '峰前粒子 ↑，峰後粒子 ↓'), ('波峰、波谷：', '速度 = 0')])),
]

V['ending'] = dict(
    say=['一，位移-距離圖讀波長；', '二，位移-時間圖讀週期；', '三，粒子點郁，將波推前少少就知。'],
    rows=[('位移-距離圖：<em>λ</em>', '同一刻嘅相片；λ = 0.40 m'),
          ('位移-時間圖：<em>T</em>', '一粒粒子嘅錄影；T = 0.50 s'),
          ('粒子點郁：<em>推前少少</em>', '波向右：峰前 ↑、峰後 ↓')],
    els=[G(40, 1490, 400, **GD, curves=[{'pts': SX}]), G(600, 1490, 400, **GT, curves=[{'pts': ST}])])
