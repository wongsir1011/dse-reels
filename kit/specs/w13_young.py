# W13 楊氏雙縫實驗｜格式：公式拆解（波動 → 光）
# 計算（Python 核對）：λ = 600 nm，D = 2.0 m，a = 0.30 mm
#   Δy = λD ÷ a = 600 × 10⁻⁹ × 2.0 ÷ (0.30 × 10⁻³) = 4.0 × 10⁻³ m = 4.0 mm ✓
#   D = 3.0 m → 6.0 mm ✓；450 nm 藍光 → 3.0 mm ✓
# 條紋示意：原本間距 60 px；D ↑ 90 px（× 1.5）；a ↑ 40 px；藍光 45 px（450/600 = 0.75）✓
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
CY = 280
SET = [{'t': 'line', 'pts': [[30, 245], [150, 245], [150, 315], [30, 315]], 'close': True, 'fill': '#E2483D', 'w': 5, 'color': '#2B2140'},
       {'t': 'text', 'x': 90, 'y': 220, 'text': '激光', 'fs': 36},
       {'t': 'line', 'pts': [[150, CY], [330, CY]], 'w': 8, 'color': '#F25C4D'},
       {'t': 'line', 'pts': [[330, 40], [330, 245]], 'w': 16, 'color': '#2B2140'},
       {'t': 'line', 'pts': [[330, 265], [330, 295]], 'w': 16, 'color': '#2B2140'},
       {'t': 'line', 'pts': [[330, 315], [330, 520]], 'w': 16, 'color': '#2B2140'},
       {'t': 'line', 'pts': [[820, 40], [820, 520]], 'w': 10, 'color': '#5A5F73'},
       {'t': 'line', 'pts': [[338, 255], [800, CY + 60]], 'w': 4, 'color': '#1F6FA8', 'dash': True},
       {'t': 'line', 'pts': [[338, 305], [800, CY + 60]], 'w': 4, 'color': '#A3271F', 'dash': True},
       {'t': 'text', 'x': 290, 'y': 300, 'text': 'a', 'fs': 46, 'color': '#5B3FA8'},
       {'t': 'arrow', 'a': [340, 545], 'b': [810, 545], 'color': '#3FAE6B', 'w': 6, 'label': 'D', 'lp': [0, -18], 'fs': 46},
       {'t': 'text', 'x': 330, 'y': 30, 'text': '雙縫', 'fs': 36},
       {'t': 'text', 'x': 820, 'y': 30, 'text': '屏', 'fs': 36}]
for k in range(-3, 4):
    SET.append({'t': 'line', 'pts': [[800, CY + 60 * k], [842, CY + 60 * k]], 'w': 24 - 4 * abs(k), 'color': '#E2483D'})
SET.append({'t': 'arrow', 'a': [870, CY], 'b': [870, CY + 60], 'color': '#2B2140', 'w': 5})
DY = [{'t': 'text', 'x': 760, 'y': CY + 44, 'text': 'Δy', 'fs': 44, 'color': '#2B2140', 'anchor': 'end'}]
def strip(sp, color='#E2483D', white=False):
    it = [{'t': 'line', 'pts': [[10, 10], [890, 10], [890, 90], [10, 90]], 'close': True, 'fill': '#1E1A2E', 'w': 4, 'color': '#2B2140'}]
    k = 0
    while 450 + k * sp < 880:
        for x in {450 + k * sp, 450 - k * sp}:
            if white:
                if k == 0: it.append({'t': 'line', 'pts': [[x, 18], [x, 82]], 'w': 26, 'color': '#FFFFFF'})
                else:
                    sgn = 1 if x > 450 else -1
                    it += [{'t': 'line', 'pts': [[x - sgn * 10, 18], [x - sgn * 10, 82]], 'w': 10, 'color': '#6C63FF'},
                           {'t': 'line', 'pts': [[x, 18], [x, 82]], 'w': 10, 'color': '#3FCF6B'},
                           {'t': 'line', 'pts': [[x + sgn * 10, 18], [x + sgn * 10, 82]], 'w': 10, 'color': '#FF4D3D'}]
            else:
                it.append({'t': 'line', 'pts': [[x, 18], [x, 82]], 'w': 20, 'color': color})
        k += 1
    return it

V = dict(slug='w13_young', title='楊氏雙縫實驗', src='波動', badge='DSE 物理',
         say_map={'Δy': 'delta Y', 'λD': 'lambda D'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='兩條縫點解變一排光紋？',
    cues=[{'id': 'a', 'text': '一束光穿過兩條縫，點解會變成一排光暗條紋？'},
          {'id': 'b', 'text': '公式、符號、快題，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=580, bare=True, items=SET[:13], to='c-0.15'),
        D(90, 400, 900, w=900, h=580, bare=True, items=[i for i in SET[13:] if i['t'] == 'line'], at='a@光暗', to='c-0.15'),
        S('光暗相間？', 340, 1080, 64, '#E2483D', '#fff', at='a@光暗', to='c-0.15', k='slam', r=-3),
        TEX(r'\Delta y=\frac{\lambda D}{a}', 360, 1080, 80, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，公式。兩條縫好似兩個相干波源，喺屏上干涉，'},
        {'id': 'b', 'text': '路程差係整數個波長就係光紋，半整數就係暗紋。'},
        {'id': 'c', 'text': '相鄰兩條光紋嘅距離 Δy，等於波長乘縫到屏嘅距離，除以兩條縫之間嘅距離。'},
        {'id': 'd', 'text': '呢個實驗證明光係波。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=580, bare=True, items=SET + DY),
          S('光紋：nλ', 120, 970, 56, '#E2483D', '#fff', at='b@光紋'),
          S('暗紋：(n + ½)λ', 520, 970, 56, '#2B2140', '#fff', at='b@暗紋'),
          TEX(r'\Delta y=\frac{\lambda D}{a}', 330, 1090, 84, at='c@距離 Δy'),
          S('光係波！', 760, 1200, 54, '#3FAE6B', '#fff', at='d@光係波', k='slam', r=4)])],
  card=dict(hd='【楊氏雙縫】', rows=[('公式：', 'Δy = λD ÷ a'), ('光紋：', '路程差 nλ'), ('暗紋：', '路程差 (n + ½)λ'), ('意義：', '證明<em>光係波</em>')])),

 dict(file='symbols', tag='點樣變闊', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，睇每個符號點影響。'},
        {'id': 'b', 'text': '屏擺遠啲，D 大，條紋闊啲；'},
        {'id': 'c', 'text': '兩條縫隔遠啲，a 大，條紋反而窄啲；'},
        {'id': 'd', 'text': '紅光波長長過藍光，紅光條紋闊啲。'},
        {'id': 'e', 'text': '用白光嘅話，中間係白色，兩邊出彩色條紋。'}],
  beats=[
   ('a', [S('原本', 90, 340, 48, '#2B2140', '#fff'), D(90, 425, 900, w=900, h=100, bare=True, items=strip(60)),
          S('D ↑ → 闊', 90, 550, 48, '#3FAE6B', '#fff', at='b@D 大'), D(90, 635, 900, w=900, h=100, bare=True, items=strip(90), at='b@D 大'),
          S('a ↑ → 窄', 90, 760, 48, '#5B3FA8', '#fff', at='c@a 大'), D(90, 845, 900, w=900, h=100, bare=True, items=strip(40), at='c@a 大'),
          S('藍光 λ 短 → 窄', 90, 970, 48, '#1F6FA8', '#fff', at='d@藍光'), D(90, 1055, 900, w=900, h=100, bare=True, items=strip(45, '#4A7DFF'), at='d@藍光')]),
   ('e', [S('白光', 90, 520, 52, '#2B2140', '#FFD84D'), D(90, 600, 900, w=900, h=100, bare=True, items=strip(110, white=True)),
          S('中間白，兩邊彩色', 260, 800, 62, '#E2483D', '#fff', at='e@彩色', k='slam', r=-2)])],
  card=dict(hd='【點樣變闊】', rows=[('D ↑：', 'Δy ↑'), ('a ↑：', 'Δy <em>↓</em>'), ('λ ↑（紅光）：', 'Δy ↑'), ('白光：', '中間白，兩邊彩色')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。六百納米嘅光，縫距零點三毫米，屏喺兩米外。'},
        {'id': 'b', 'text': 'Δy 等於六百乘十嘅負九次方，乘二，除零點三乘十嘅負三次方，等於四毫米。'},
        {'id': 'c', 'text': '陷阱：納米同毫米一定要先轉做米。'}],
  beats=[
   ('a', [BX('<h3>快題</h3>λ = <em>600 nm</em>，a = <em>0.30 mm</em>，D = <em>2.0 m</em>。<br>求 Δy。', 60, 360, 960, style='font-size:46px'),
          TEX(r'\Delta y=\frac{(600\times10^{-9})(2.0)}{0.30\times10^{-3}}', 160, 640, 66, at='b'),
          TEX(r'=4.0\times10^{-3}\ \mathrm{m}=4.0\ \mathrm{mm}', 170, 850, 66, fg='#A3271F', at='b@四毫米'),
          S('nm = 10⁻⁹ m｜mm = 10⁻³ m', 170, 1050, 56, '#E2483D', '#fff', at='c@納米', k='slam', r=-2)])],
  card=dict(hd='【快題】', rows=[('答案：', 'Δy = <em>4.0 mm</em>'), ('單位：', 'nm = 10⁻⁹ m；mm = 10⁻³ m'), ('變化：', 'D 變 3.0 m → 6.0 mm')])),
]

V['ending'] = dict(
    say=['一，Δy 等於 λD 除 a；', '二，D 大、λ 大條紋闊，a 大條紋窄；', '三，單位先轉米。'],
    rows=[('Δy = <em>λD ÷ a</em>', '相鄰光紋距離'),
          ('D ↑、λ ↑ → 闊；<em>a ↑ → 窄</em>', '白光：中間白，兩邊彩色'),
          ('<em>單位先轉米</em>', 'nm = 10⁻⁹ m；mm = 10⁻³ m')],
    els=[D(60, 1520, 520, w=900, h=100, bare=True, items=strip(60)), TEX(r'\Delta y=\frac{\lambda D}{a}', 640, 1490, 58)])
