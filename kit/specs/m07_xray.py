# M7 X 光、半值厚度與 CT｜格式：圖像判讀（選修：醫學物理）
# 計算（Python 核對）：I = I₀e^(−μx)；x½ = ln 2/μ
#   肌肉 μ = 0.18 cm⁻¹ → x½ = 3.85 cm ✓；骨 μ = 0.48 cm⁻¹ → 1.44 cm ✓（μ 數值為示意）
#   5 cm 肌肉：I/I₀ = e^(−0.9) = 0.41 ✓
import math
AX = dict(x=[0, 10], y=[0, 1.05], xt=[0, 2, 4, 6, 8, 10], yt=[0, 0.25, 0.5, 0.75, 1], xl='x / cm', yl='I / I₀')
MUS = {'pts': [[round(i * 0.1, 1), round(math.exp(-0.18 * i * 0.1), 4)] for i in range(101)], 'color': '#E2483D', 'w': 7}
BON = {'pts': [[round(i * 0.1, 1), round(math.exp(-0.48 * i * 0.1), 4)] for i in range(101)], 'color': '#4A6FD8', 'w': 7}
HALF = {'pts': [[0, 0.5], [10, 0.5]], 'color': '#8E96A8', 'w': 3, 'dash': True}
def proj():
    it = [{'t': 'line', 'pts': [[40, 60], [120, 60], [120, 140], [40, 140]], 'close': True, 'fill': '#AEB6C8', 'w': 4, 'color': INK}]
    for y in range(160, 520, 40):
        it += [{'t': 'line', 'pts': [[80, 140], [round(80 + (y - 140) * 0.0, 1), 140], [760, y]], 'w': 2, 'color': '#C9B8E8'}]
    it += [{'t': 'dot', 'c': [420, 300], 'r': 70, 'color': '#FFB7C5'}, {'t': 'dot', 'c': [470, 360], 'r': 40, 'color': '#FFFFFF'}, {'t': 'dot', 'c': [400, 280], 'r': 30, 'color': '#FFFFFF'}]
    it += [{'t': 'line', 'pts': [[760, 130], [800, 130], [800, 540], [760, 540]], 'close': True, 'fill': '#1E1A2E', 'w': 4, 'color': INK}]
    it += text(80, 40, 'X 光源', 36) + text(780, 590, '底片：二維', 36) + text(430, 470, '前後重疊', 38, '#A3271F')
    return it
PROJ = proj()
GANTRY = [{'t': 'arc', 'c': [300, 300], 'r': 280, 'a0': 0, 'a1': 359.9, 'color': '#8E96A8'},
          {'t': 'line', 'pts': [[260, 0], [340, 0], [340, 50], [260, 50]], 'close': True, 'fill': '#AEB6C8', 'w': 4, 'color': INK},
          {'t': 'arc', 'c': [300, 300], 'r': 270, 'a0': 240, 'a1': 300, 'color': '#3FAE6B'},
          {'t': 'line', 'pts': [[300, 50], [180, 545]], 'w': 3, 'color': '#C9B8E8'}, {'t': 'line', 'pts': [[300, 50], [420, 545]], 'w': 3, 'color': '#C9B8E8'}]
BODY = [{'t': 'line', 'pts': [[round(300 + 170 * math.cos(t / 20 * math.pi), 1), round(300 + 120 * math.sin(t / 20 * math.pi), 1)] for t in range(41)], 'close': True, 'w': 5, 'color': INK, 'fill': '#FFE3D8'},
        {'t': 'dot', 'c': [300, 360], 'r': 30, 'color': '#FFFFFF'}, {'t': 'dot', 'c': [230, 290], 'r': 40, 'color': '#FF9C8F'}, {'t': 'dot', 'c': [370, 290], 'r': 40, 'color': '#FF9C8F'}]

V = dict(slug='m07_xray', title='X 光、半值厚度與 CT', src='醫學物理', badge='DSE 物理 選修',
         say_map={'μ': 'mu', 'ln 2': 'L N 二', 'ln': 'L N', 'x½': 'x 一半', 'CT': 'C T', 'I₀': 'I 零'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='點解骨頭係白色？',
    cues=[{'id': 'a', 'text': 'X 光片上點解骨頭係白色？'},
          {'id': 'b', 'text': '由衰減曲線到 CT，'},
          {'id': 'c', 'text': '一條片幫你睇明。'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=620, bare=True, items=PROJ, to='c-0.15'),
        S('骨點解白？', 360, 1060, 66, '#E2483D', '#fff', at='a@白色', to='c-0.15', k='slam', r=-3),
        TEX(r'I=I_0e^{-\mu x}', 330, 1040, 110, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='atten', tag='衰減曲線', short='衰減', label='第一招', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': 'X 光穿過物質會被吸收同散射，強度指數式下降：'},
        {'id': 'b', 'text': 'I 等於 I 零乘 e 嘅負 μ x 次方，μ 叫線性衰減系數。', 'say': 'I 等於 I 零乘 e 嘅負 mu x 次方，mu 叫線性衰減系數。'},
        {'id': 'c', 'text': '密度越高，μ 越大，例如骨頭比肌肉大好多。', 'say': '密度越高，mu 越大，例如骨頭比肌肉大好多。'},
        {'id': 'd', 'text': '所以穿過骨頭嘅 X 光少，底片上骨頭就係白色。'}],
  beats=[
   ('a', [G(80, 340, 920, **AX, curves=[MUS], draw=1.4, labels=[{'x': 8.5, 'y': 0.33, 'text': '肌肉'}]),
          TEX(r'I=I_0e^{-\mu x}', 330, 1050, 96, at='b'),
          G(80, 340, 920, **AX, bare=True, curves=[BON], draw=1.2, at='c', labels=[{'x': 3.5, 'y': 0.12, 'text': '骨'}]),
          S('骨 μ 大 → 片上白色', 270, 1210, 56, '#E2483D', '#fff', at='d@白色', k='slam')])],
  card=dict(hd='【衰減】', rows=[('公式：', '<em>I = I₀e^(−μx)</em>'), ('μ 大：', '衰減快（密度高）'), ('結果：', '骨 μ 大 → <em>片上白色</em>')])),

 dict(file='hvt', tag='半值厚度', short='半值', label='第二招', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '半值厚度係令強度減半所需嘅厚度。'},
        {'id': 'b', 'text': '代入 I 等於一半 I 零，兩邊取 ln，得到 x 一半等於 ln 二除 μ。', 'say': '代入 I 等於一半 I 零，兩邊取 L N，得到 x 一半等於 L N 二除 mu。'},
        {'id': 'c', 'text': '肌肉 μ 零點一八，半值厚度三點八五厘米；骨頭一點四四厘米。', 'say': '肌肉 mu 零點一八，半值厚度三點八五厘米；骨頭一點四四厘米。'},
        {'id': 'd', 'text': '腸胃同周圍組織 μ 差唔多，就要飲鋇餐做顯影劑，增加對比。', 'say': '腸胃同周圍組織 mu 差唔多，就要飲鋇餐做顯影劑，增加對比。'}],
  beats=[
   ('a', [G(80, 340, 920, **AX, curves=[MUS, BON, HALF], pts=[{'x': 3.85, 'y': 0.5, 'label': '3.85'}, {'x': 1.44, 'y': 0.5, 'label': '1.44'}]),
          TEX(r'\tfrac12=e^{-\mu x_{1/2}}\ \Rightarrow\ x_{1/2}=\frac{\ln 2}{\mu}', 100, 1040, 70, at='b'),
          S('鋇餐：增加 μ，提高對比', 240, 1220, 54, '#5B3FA8', '#fff', at='d@鋇餐', k='slam')])],
  card=dict(hd='【半值厚度】', rows=[('公式：', '<em>x½ = ln 2 ÷ μ</em>'), ('意思：', '每過一個 x½，強度<em>減半</em>'), ('鋇餐：', '增加 μ，提高對比')])),

 dict(file='ct', tag='X 光片 vs CT', short='CT', label='第三招', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': 'X 光片係將三維身體壓成二維投影，前後嘅結構會重疊。'},
        {'id': 'b', 'text': 'CT 掃描就將 X 光管同探測器圍住病人轉，從好多角度量度衰減，'},
        {'id': 'c', 'text': '再用電腦反投影重建，得到一層層切面，係衰減系數嘅分佈圖。'},
        {'id': 'd', 'text': 'CT 清楚好多，但輻射劑量亦高好多。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=620, bare=True, items=PROJ, to='b-0.1'),
          D(240, 360, 600, w=600, h=600, bare=True, items=BODY, at='b'),
          D(240, 360, 600, w=600, h=600, bare=True, items=GANTRY, at='b', m=['spin']),
          S('多角度 → 反投影 → 切面', 220, 1020, 56, '#3FAE6B', '#fff', at='c@反投影'),
          S('CT 清楚，但劑量高', 300, 1140, 58, '#E2483D', '#fff', at='d', k='slam')])],
  card=dict(hd='【X 光片 vs CT】', rows=[('X 光片：', '<em>二維投影</em>，會重疊'), ('CT：', '多角度 → <em>反投影</em> → 切面'), ('代價：', 'CT <em>劑量高</em>')])),
]

V['ending'] = dict(
    say=['一，I 等於 I 零 e 負 μx；', '二，半值厚度等於 ln 二除 μ；', '三，CT 由多角度重建切面，X 光片係二維投影。'],
    rows=[('<em>I = I₀e^(−μx)</em>', '骨 μ 大 → 白'),
          ('<em>x½ = ln 2/μ</em>', '強度減半'),
          ('CT：<em>切面</em>', 'X 光片：二維投影')],
    els=[G(40, 1490, 470, **AX, curves=[MUS, BON, HALF]), TEX(r'x_{1/2}=\frac{\ln 2}{\mu}', 580, 1520, 66)])
