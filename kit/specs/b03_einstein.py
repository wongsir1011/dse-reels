# B3 愛因斯坦光電方程｜格式：公式拆解（選修：原子世界）
# 計算（Python 核對）：E = hc/λ = 6.63e-34 × 3.00e8 ÷ 400e-9 = 4.97 × 10⁻¹⁹ J = 3.11 eV
#   Eₖ,max = 3.11 − 2.30 = 0.81 eV → Vₛ = 0.81 V；f₀ = φ/h = 2.30 × 1.60e-19 ÷ 6.63e-34 = 5.55 × 10¹⁴ Hz ✓
def bar(y, parts, lab=None):
    it, x = [], 60
    for w, c, t in parts:
        it += [{'t': 'line', 'pts': [[x, y], [x + w, y], [x + w, y + 110], [x, y + 110]], 'close': True, 'fill': c, 'w': 5, 'color': INK}]
        it += text(x + w / 2, y + 72, t, 44, '#fff')
        x += w
    if lab: it += text(60, y - 24, lab, 40, INK, 'start')
    return it
ENERGY = bar(60, [(780, '#7B3FD8', '光子能量 hf')], '一粒光子') + bar(300, [(560, '#8E96A8', '功函數 φ'), (220, '#E2483D', '最大動能')], '去咗邊？')
HIT = [{'t': 'line', 'pts': [[600, 40], [680, 40], [680, 520], [600, 520]], 'close': True, 'fill': '#AEB6C8', 'w': 6, 'color': INK}] + \
      [{'t': 'arrow', 'a': [60, 160], 'b': [580, 280], 'color': '#7B3FD8', 'w': 10, 'label': 'hf', 'lp': [-40, -40], 'fs': 50}] + \
      [{'t': 'arrow', 'a': [590, 300], 'b': [300, 470], 'color': '#4A6FD8', 'w': 10, 'label': '電子', 'lp': [-10, 50], 'fs': 44}] + text(640, 580, '金屬', 40)

V = dict(slug='b03_einstein', title='愛因斯坦光電方程', src='原子世界', badge='DSE 物理 選修',
         say_map={'hf₀': 'H F 零', 'eVₛ': 'e 乘 V S', 'Vₛ': 'V S', 'f₀': 'F 零', 'hf': 'H F', 'φ': '功函數', 'eV': '電子伏特'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='光子能量去晒邊？',
    cues=[{'id': 'a', 'text': '一粒光子嘅能量，去晒邊？'},
          {'id': 'b', 'text': '由公式到快題，'},
          {'id': 'c', 'text': '一條片幫你睇明愛因斯坦光電方程！'}],
    beats=[('a', [
        D(140, 400, 800, w=760, h=620, bare=True, items=HIT, to='c-0.15'),
        S('去咗邊？', 380, 1090, 66, '#E2483D', '#fff', at='a@去晒邊', to='c-0.15', k='slam', r=-3),
        TEX(r'hf=\phi+\tfrac12 m_ev_{\max}^2', 180, 1060, 90, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='eq', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '每粒光子能量等於 h f。', 'say': '每粒光子能量等於 H F。'},
        {'id': 'b', 'text': '一粒光子只會俾一粒電子吸收。'},
        {'id': 'c', 'text': '電子用部分能量掙脫金屬，最少要嘅能量叫功函數 φ；'},
        {'id': 'd', 'text': '剩低嘅就係最大動能。'}],
  beats=[
   ('a', [TEX(r'E=hf', 400, 350, 110),
          S('一粒光子 → 一粒電子', 260, 560, 60, '#7B3FD8', '#fff', at='b'),
          D(90, 690, 900, w=900, h=440, bare=True, items=ENERGY, at='c'),
          TEX(r'hf=\phi+\tfrac12 m_ev_{\max}^2', 160, 1160, 90, fg='#A3271F', at='d')])],
  card=dict(hd='【光電方程】', rows=[('光子：', 'E = hf'), ('方程：', '<em>hf = φ + ½mₑv²ₘₐₓ</em>'), ('規則：', '一粒光子 → 一粒電子')])),

 dict(file='symbols', tag='每個符號', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '如果光子能量啱啱等於功函數，頻率就係臨界頻率 f₀，'},
        {'id': 'b', 'text': '所以 φ 等於 h f₀。', 'say': '所以功函數等於 H F 零。'},
        {'id': 'c', 'text': '最大動能可以用截止電壓量度：等於 e 乘 Vₛ。'},
        {'id': 'd', 'text': '計數記住單位，一個電子伏特等於一點六乘十嘅負十九次方焦耳。'}],
  beats=[
   ('a', [S('hf₀ 啱啱夠掙脫', 300, 360, 58, '#2B2140', '#FFD84D'),
          TEX(r'\phi=hf_0', 370, 500, 110, at='b'),
          TEX(r'\tfrac12 m_ev_{\max}^2=eV_s', 230, 740, 100, at='c'),
          TEX(r'1\ \mathrm{eV}=1.60\times10^{-19}\ \mathrm{J}', 150, 990, 90, fg='#A3271F', at='d')])],
  card=dict(hd='【符號】', rows=[('功函數：', '<em>φ = hf₀</em>'), ('最大動能：', '<em>eVₛ</em>'), ('單位：', '1 eV = 1.60 × 10⁻¹⁹ J')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '四百納米嘅光照落功函數二點三電子伏特嘅金屬。'},
        {'id': 'b', 'text': '先計光子能量：h c 除波長，等於四點九七乘十嘅負十九次方焦耳，即係三點一一電子伏特。', 'say': '先計光子能量：H C 除波長，等於四點九七乘十嘅負十九次方焦耳，即係三點一一電子伏特。'},
        {'id': 'c', 'text': '減功函數，最大動能零點八一電子伏特，所以截止電壓零點八一伏特。'},
        {'id': 'd', 'text': '臨界頻率等於 φ 除 h，大約五點五五乘十嘅十四次方赫茲。', 'say': '臨界頻率等於功函數除 H，大約五點五五乘十嘅十四次方赫茲。'}],
  beats=[
   ('a', [BX('<h3>快題</h3>波長 <em>400 nm</em> 嘅光照落功函數 <em>2.30 eV</em> 嘅金屬，求截止電壓同臨界頻率。', 50, 340, 980, style='font-size:44px'),
          TEX(r'hf=\frac{hc}{\lambda}=\frac{(6.63\times10^{-34})(3.00\times10^8)}{400\times10^{-9}}', 60, 600, 62, at='b'),
          TEX(r'=4.97\times10^{-19}\ \mathrm{J}=3.11\ \mathrm{eV}', 150, 770, 70, at='b@三點一一'),
          TEX(r'V_s=3.11-2.30=0.81\ \mathrm{V}', 170, 920, 76, fg='#A3271F', at='c'),
          TEX(r'f_0=\frac{\phi}{h}=5.55\times10^{14}\ \mathrm{Hz}', 170, 1080, 76, fg='#A3271F', at='d')])],
  card=dict(hd='【答案】', rows=[('光子：', 'hf = 3.11 eV'), ('截止電壓：', '<em>Vₛ = 0.81 V</em>'), ('臨界頻率：', '<em>f₀ = 5.55 × 10¹⁴ Hz</em>')])),
]

V['ending'] = dict(
    say=['一，hf 等於 φ 加最大動能；', '二，φ 等於 h f₀，最大動能等於 e Vₛ；', '三，計數先轉做電子伏特。'],
    rows=[('<em>hf = φ + ½mₑv²ₘₐₓ</em>', '一粒光子 → 一粒電子'),
          ('φ = <em>hf₀</em>；Eₖ = <em>eVₛ</em>', '截止電壓量動能'),
          ('1 eV = <em>1.60 × 10⁻¹⁹ J</em>', '先統一單位')],
    els=[D(40, 1480, 470, w=760, h=620, bare=True, items=HIT), TEX(r'hf=\phi+\tfrac12 m_ev_{\max}^2', 530, 1540, 52)])
