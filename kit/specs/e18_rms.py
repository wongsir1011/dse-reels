# E18 交流電方均根值｜格式：公式拆解（電和磁 → 交流電）
# 計算（Python 核對）：香港 220 V（rms）→ V₀ = 220√2 = 311 V ✓
#   水煲 2200 W：I_rms = 2200 ÷ 220 = 10 A ✓；I₀ = 10√2 = 14.1 A ✓；平均功率 ½I₀V₀ = ½ × 14.14 × 311.1 = 2200 W ✓
#   香港 50 Hz → 週期 0.020 s（圖用 0–40 ms，兩個週期）
import math
SINE = [[round(t, 1), round(311.1 * math.sin(2 * math.pi * 50 * t / 1000), 1)] for t in [i * 0.5 for i in range(81)]]
VG = dict(x=[0, 40], y=[-350, 350], xt=[0, 10, 20, 30, 40], yt=[-311, 0, 220, 311], xl='t / ms', yl='V / V')
SQ = [[0, 311], [10, 311], [10, -311], [20, -311], [20, 311], [30, 311], [30, -311], [40, -311]]
HEAT = [{'t': 'line', 'pts': [[60, 80], [400, 80], [400, 300], [60, 300]], 'close': True, 'fill': '#FFE3D8', 'w': 6, 'color': '#2B2140'},
        {'t': 'line', 'pts': [[500, 80], [840, 80], [840, 300], [500, 300]], 'close': True, 'fill': '#FFE3D8', 'w': 6, 'color': '#2B2140'}] + \
       res(230, 190, None) + res(670, 190, None) + text(230, 50, '直流 220 V', 50) + text(670, 50, '交流 220 V rms', 50) + \
       text(450, 390, '發熱效應一樣', 56, '#A3271F')

V = dict(slug='e18_rms', title='交流電方均根值', src='電和磁', badge='DSE 物理',
         say_map={'rms': 'R M S', '√2': '根號二', 'V₀': 'V 零', 'I₀': 'I 零'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='220 V 點解量到 311 V？',
    cues=[{'id': 'a', 'text': '香港電源寫二百二十伏特，'},
          {'id': 'b', 'text': '點解示波器量到三百一十一？'},
          {'id': 'c', 'text': '公式、意義、快題，一條片幫你睇明！'}],
    beats=[('a', [
        G(90, 380, 900, **VG, curves=[{'pts': SINE}], draw=1.6, to='c-0.15'),
        S('220 V', 200, 1030, 64, '#1F6FA8', '#fff', at='a@二百二十', to='c-0.15', k='slam'),
        S('311 V？', 600, 1030, 64, '#E2483D', '#fff', at='b@三百一十一', to='c-0.15', k='slam', r=3),
        TEX(r'V_{\mathrm{rms}}=\frac{V_0}{\sqrt2}', 360, 1080, 80, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，交流電嘅電壓一直變。'},
        {'id': 'b', 'text': '方均根值，r m s，等於峰值除根號二，只適用於正弦交流電。'}],
  beats=[
   ('a', [G(90, 340, 900, **VG, curves=[{'pts': SINE}, {'pts': [[0, 311], [40, 311]], 'color': '#E2483D'}, {'pts': [[0, 220], [40, 220]], 'color': '#3FAE6B'}], draw=1.4,
            labels=[{'x': 31, 'y': 335, 'text': 'V₀ = 311 V'}, {'x': 31, 'y': 245, 'text': 'rms = 220 V'}]),
          TEX(r'V_{\mathrm{rms}}=\frac{V_0}{\sqrt2}\qquad I_{\mathrm{rms}}=\frac{I_0}{\sqrt2}', 140, 1040, 64, at='b'),
          S('只限正弦波', 380, 1210, 56, '#E2483D', '#fff', at='b@只適用', k='slam')])],
  card=dict(hd='【方均根值】', rows=[('電壓：', 'V<sub>rms</sub> = V₀ ÷ √2'), ('電流：', 'I<sub>rms</sub> = I₀ ÷ √2'), ('條件：', '<em>只適用於正弦波</em>')])),

 dict(file='meaning', tag='意義', short='意義', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，rms 嘅意思：同樣電阻，交流電產生嘅發熱效應，同一個咁大嘅直流電一樣。'},
        {'id': 'b', 'text': '所以電器銘牌寫嘅都係 rms 值。'},
        {'id': 'c', 'text': '陷阱：正弦交流電嘅平均值係零，唔係 rms。'},
        {'id': 'd', 'text': '計功率要用 rms，平均功率等於峰值功率嘅一半。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=420, bare=True, items=HEAT),
          S('銘牌寫 rms', 360, 830, 58, '#2B2140', '#FFD84D', at='b@銘牌'),
          S('平均值 = 0 ≠ rms', 300, 950, 60, '#E2483D', '#fff', at='c@平均值', k='slam'),
          TEX(r'P=I_{\mathrm{rms}}V_{\mathrm{rms}}=\tfrac12 I_0V_0', 220, 1070, 64, at='d')])],
  card=dict(hd='【意義】', rows=[('rms：', '發熱效應相同嘅<em>直流值</em>'), ('銘牌：', '寫 rms'), ('平均值：', '<em>= 0</em>，唔係 rms'), ('功率：', 'P = I<sub>rms</sub>V<sub>rms</sub>')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。香港電源二百二十伏特係 rms，峰值等於二百二十乘根號二，三百一十一伏特。'},
        {'id': 'b', 'text': '二千二百瓦水煲，rms 電流十安培，峰值十四點一安培。'},
        {'id': 'c', 'text': '陷阱：方波嘅 rms 就等於峰值，唔使除根號二。'}],
  beats=[
   ('a', [TEX(r'V_0=220\sqrt2=311\ \mathrm{V}', 260, 340, 68, at='a@峰值'),
          TEX(r'I_{\mathrm{rms}}=\frac{2200}{220}=10\ \mathrm{A}', 260, 470, 60, at='b'),
          TEX(r'I_0=10\sqrt2=14.1\ \mathrm{A}', 290, 620, 60, fg='#A3271F', at='b@十四點一'),
          G(230, 730, 620, **VG, curves=[{'pts': SQ, 'color': '#5B3FA8'}], draw=1.0, at='c'),
          S('方波：rms = 峰值', 300, 1210, 56, '#E2483D', '#fff', at='c@方波', k='slam')])],
  card=dict(hd='【快題】', rows=[('峰值：', 'V₀ = <em>311 V</em>'), ('水煲：', 'I<sub>rms</sub> = 10 A，I₀ = 14.1 A'), ('方波：', '<em>rms = 峰值</em>')])),
]

V['ending'] = dict(
    say=['一，正弦交流電 rms 等於峰值除根號二；', '二，rms 係發熱效應相同嘅直流值；', '三，香港 220 V 係 rms，峰值 311 V。'],
    rows=[('rms = <em>峰值 ÷ √2</em>', '只限正弦波'),
          ('rms = 發熱效應相同嘅<em>直流值</em>', '平均值 = 0'),
          ('香港 220 V（rms）', '峰值 <em>311 V</em>')],
    els=[G(40, 1480, 460, **VG, curves=[{'pts': SINE}]), TEX(r'V_{\mathrm{rms}}=\frac{V_0}{\sqrt2}', 580, 1490, 56)])
