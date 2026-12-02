# B6 波粒二象性與德布羅意波長｜格式：公式拆解（選修：原子世界）
# 計算（Python 核對）：電子經 100 V 加速：p = √(2mₑeV) = √(2 × 9.11e-31 × 1.60e-19 × 100) = 5.40 × 10⁻²⁴ kg m s⁻¹
#   λ = h/p = 6.63e-34 ÷ 5.40e-24 = 1.23 × 10⁻¹⁰ m（同原子間距 ~10⁻¹⁰ m 相若 → 晶體衍射）✓
#   板球 0.16 kg、40 m s⁻¹：λ = 6.63e-34 ÷ 6.4 = 1.04 × 10⁻³⁴ m ✓
def rings(cx, cy, rs, lab=None, hw=300):
    it = [{'t': 'line', 'pts': [[cx - hw, cy - hw], [cx + hw, cy - hw], [cx + hw, cy + hw], [cx - hw, cy + hw]], 'close': True, 'fill': '#1E1A2E', 'w': 0}]
    it += [{'t': 'dot', 'c': [cx, cy], 'r': 26, 'color': '#C8FFB0'}]
    for r in rs:
        it += [{'t': 'arc', 'c': [cx, cy], 'r': r, 'a0': 0, 'a1': 359.9, 'color': '#9BFF7A'}]
    if lab: it += text(cx, cy + 360, lab, 40)
    return it
SETUP = [{'t': 'line', 'pts': [[30, 220], [150, 220], [150, 300], [30, 300]], 'close': True, 'fill': '#AEB6C8', 'w': 5, 'color': INK},
         {'t': 'arrow', 'a': [160, 260], 'b': [420, 260], 'color': '#4A6FD8', 'w': 10, 'label': '電子束', 'lp': [0, -40], 'fs': 40},
         {'t': 'line', 'pts': [[440, 170], [460, 170], [460, 350], [440, 350]], 'close': True, 'fill': '#8E96A8', 'w': 4, 'color': INK}] + \
        rings(720, 260, (60, 110), None, 160) + text(450, 400, '石墨薄片', 38) + text(90, 350, '電子槍', 38)
R_LOW = rings(300, 320, (90, 160, 230), '低電壓：λ 長，環大')
R_HIGH = rings(300, 320, (55, 100, 140), '高電壓：λ 短，環細')
LIGHT = [{'t': 'line', 'pts': [[40, 60], [420, 60], [420, 400], [40, 400]], 'close': True, 'fill': '#FFFDF4', 'w': 5, 'color': INK},
         {'t': 'line', 'pts': [[480, 60], [860, 60], [860, 400], [480, 400]], 'close': True, 'fill': '#FFFDF4', 'w': 5, 'color': INK}] + \
        [{'t': 'line', 'pts': [[60 + i * 30, 120], [75 + i * 30, 120], [75 + i * 30, 300], [60 + i * 30, 300]], 'close': True, 'w': 0, 'fill': '#E2483D' if i % 2 == 0 else '#FFE3D8'} for i in range(12)] + \
        [{'t': 'arrow', 'a': [520, 140], 'b': [700, 220], 'color': '#7B3FD8', 'w': 8}, {'t': 'line', 'pts': [[720, 110], [760, 110], [760, 340], [720, 340]], 'close': True, 'fill': '#AEB6C8', 'w': 4, 'color': INK},
         {'t': 'arrow', 'a': [720, 230], 'b': [600, 330], 'color': '#4A6FD8', 'w': 6}] + \
        text(230, 360, '干涉 → 波', 40, '#A3271F') + text(670, 380, '光電效應 → 粒子', 38, '#5B3FA8')

V = dict(slug='b06_debroglie', title='波粒二象性與德布羅意波長', src='原子世界', badge='DSE 物理 選修',
         say_map={'h/p': 'H 除 P', 'h/mv': 'H 除 M V', 'λ': 'lambda', '2mₑeV': '二 M E V'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='電子都會衍射？',
    cues=[{'id': 'a', 'text': '電子係粒子，點解會好似波咁衍射？'},
          {'id': 'b', 'text': '由光到電子，'},
          {'id': 'c', 'text': '一條片幫你睇明波粒二象性！'}],
    beats=[('a', [
        D(90, 420, 900, w=900, h=460, bare=True, items=SETUP, to='c-0.15'),
        S('粒子都衍射？', 340, 960, 66, '#E2483D', '#fff', at='a@衍射', to='c-0.15', k='slam', r=-3),
        TEX(r'\lambda=\frac{h}{p}', 400, 1030, 120, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '光有干涉、衍射，似波；又有光電效應，似粒子。'},
        {'id': 'b', 'text': '德布羅意反過來諗：粒子都應該有波動性。'},
        {'id': 'c', 'text': '佢提出波長等於 h 除動量 p，叫德布羅意波長。', 'say': '佢提出波長等於 H 除動量 P，叫德布羅意波長。'}],
  beats=[
   ('a', [D(90, 350, 900, w=900, h=440, bare=True, items=LIGHT),
          S('物質都有波動性？', 290, 850, 60, '#5B3FA8', '#fff', at='b@波動性'),
          TEX(r'\lambda=\frac{h}{p}=\frac{h}{mv}', 270, 990, 110, fg='#A3271F', at='c')])],
  card=dict(hd='【德布羅意】', rows=[('光：', '波 ＋ 粒子'), ('物質：', '<em>都有波動性</em>'), ('公式：', '<em>λ = h/p = h/mv</em>')])),

 dict(file='evidence', tag='證據', short='證據', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '證據係電子衍射：電子射穿薄晶體，出現同心光環，好似光嘅衍射圖樣咁。'},
        {'id': 'b', 'text': '加大加速電壓，電子動量大咗，波長短咗，光環就收細。'},
        {'id': 'c', 'text': '所以電子都有波動性。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=460, bare=True, items=SETUP, to='b-0.1'),
          D(90, 380, 450, w=600, h=720, bare=True, items=R_LOW, at='b'),
          D(540, 380, 450, w=600, h=720, bare=True, items=R_HIGH, at='b@收細'),
          S('電子衍射 → 波動性', 250, 1000, 62, '#E2483D', '#fff', at='c', k='slam')])],
  card=dict(hd='【證據】', rows=[('光：', '光電效應 → <em>粒子性</em>'), ('電子：', '衍射 → <em>波動性</em>'), ('電壓 ↑：', 'λ ↓ → 環收細')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '電子經一百伏特加速，動能 e V 等於 p 平方除二 m，計到 p，', 'say': '電子經一百伏特加速，動能 E V 等於 P 平方除二 M，計到 P，'},
        {'id': 'b', 'text': '再用 h 除 p，波長大約一點二三乘十嘅負十次方米，', 'say': '再用 H 除 P，波長大約一點二三乘十嘅負十次方米，'},
        {'id': 'c', 'text': '同原子之間嘅距離差唔多，所以晶體可以令電子衍射。'},
        {'id': 'd', 'text': '一個板球波長只係十嘅負三十四次方米，細到睇唔到。'}],
  beats=[
   ('a', [TEX(r'eV=\frac{p^2}{2m_e}\ \Rightarrow\ p=\sqrt{2m_eeV}', 130, 340, 72),
          TEX(r'p=\sqrt{2(9.11\times10^{-31})(1.60\times10^{-19})(100)}', 50, 510, 48),
          TEX(r'=5.40\times10^{-24}\ \mathrm{kg\,m\,s^{-1}}', 200, 640, 64),
          TEX(r'\lambda=\frac{h}{p}=1.23\times10^{-10}\ \mathrm{m}', 170, 780, 76, fg='#A3271F', at='b'),
          S('≈ 原子間距 → 晶體衍射', 210, 990, 56, '#3FAE6B', '#fff', at='c'),
          S('板球', 50, 1130, 50, '#E2483D', '#fff', at='d'),
          TEX(r'\lambda=\frac{6.63\times10^{-34}}{0.16\times40}=1.0\times10^{-34}\ \mathrm{m}', 210, 1100, 60, at='d')])],
  card=dict(hd='【答案】', rows=[('動量：', 'p = √(2mₑeV)'), ('電子：', '<em>λ = 1.23 × 10⁻¹⁰ m</em>'), ('日常物體：', 'λ <em>太細</em>，睇唔到')])),
]

V['ending'] = dict(
    say=['一，λ 等於 h 除 p；', '二，電子衍射證明物質有波動性；', '三，加速電壓越高，波長越短。'],
    rows=[('<em>λ = h/p</em>', '德布羅意波長'),
          ('電子<em>衍射</em>', '物質有波動性'),
          ('電壓 ↑ → <em>λ ↓</em>', '環收細')],
    els=[D(40, 1470, 330, w=600, h=720, bare=True, items=R_HIGH), TEX(r'\lambda=\frac{h}{p}', 600, 1520, 90)])
