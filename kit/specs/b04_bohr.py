# B4 線光譜與玻爾模型｜格式：概念三幕（選修：原子世界）
# 計算（Python 核對）：Eₙ = −13.6/n²：E₁ = −13.6、E₂ = −3.40、E₃ = −1.51、E₄ = −0.85 eV
#   3 → 2：ΔE = 1.89 eV，λ = hc/ΔE = 6.58 × 10⁻⁷ m（實測 656 nm；差別來自常數取值）→ 旁白講「六百五十多納米」✓
RAIN = ['#7B3FD8', '#4A55E0', '#3F8BE0', '#3FC0D8', '#3FD08B', '#8BD83F', '#D8D83F', '#F2B23F', '#F27A3F', '#E2483D']
LX = lambda lam: round(60 + (lam - 400) / 300 * 780, 1)
LC = lambda lam: RAIN[max(0, min(9, int((lam - 400) / 30)))]
H_LINES = (410, 434, 486, 656)
def band(y, mode, lams=(), lab=None, h=110):
    it = []
    if mode == 'emit':
        it.append({'t': 'line', 'pts': [[60, y], [840, y], [840, y + h], [60, y + h]], 'close': True, 'w': 0, 'fill': '#1E1A2E'})
    else:
        it += [{'t': 'line', 'pts': [[60 + i * 13, y], [73 + i * 13, y], [73 + i * 13, y + h], [60 + i * 13, y + h]], 'close': True, 'w': 0,
                'fill': RAIN[min(9, i // 6)]} for i in range(60)]
    for lam in lams:
        it.append({'t': 'line', 'pts': [[LX(lam), y], [LX(lam), y + h]], 'w': 9, 'color': LC(lam) if mode == 'emit' else '#1E1A2E'})
    if lab: it += text(450, y + h + 50, lab, 40)
    return it
EMIT = band(30, 'emit', H_LINES, '發射光譜：黑底彩線')
ABS = band(280, 'abs', H_LINES, '吸收光譜：彩底黑線')
TUBE = [{'t': 'line', 'pts': [[120, 120], [520, 120], [520, 200], [120, 200]], 'close': True, 'fill': '#FFB7C5', 'w': 6, 'color': '#A3271F'}] + \
       [{'t': 'arrow', 'a': [540, 160], 'b': [700, 160], 'color': '#F2A600', 'w': 8}] + \
       [{'t': 'line', 'pts': [[720, 80], [740, 80], [740, 240], [720, 240]], 'close': True, 'fill': '#AEB6C8', 'w': 4, 'color': INK}] + \
       text(320, 270, '氫氣放電管', 40) + text(730, 290, '光柵', 40)

def bohr_atom(cx=450, cy=330, hi=None):
    it = []
    for n, r in ((1, 90), (2, 200), (3, 310)):
        it += [{'t': 'arc', 'c': [cx, cy], 'r': r, 'a0': 0, 'a1': 359.9, 'color': '#5B3FA8' if hi == n else '#8E96A8'}]
        it += text(cx + r * 0.72 + 30, cy - r * 0.72, f'n = {n}', 44, '#5B3FA8', 'start')
    it += [{'t': 'dot', 'c': [cx, cy], 'r': 24, 'color': '#E2483D'}] + text(cx, cy + 12, '+', 36, '#fff')
    return it
ATOM = bohr_atom() + electron(450 + 200, 330, 20)
JUMP = bohr_atom() + electron(450 - 200, 330, 20) + [{'t': 'arrow', 'a': [450 - 310, 330 - 30], 'b': [450 - 214, 330 - 10], 'color': '#E2483D', 'w': 8}] + \
       [{'t': 'arrow', 'a': [180, 470], 'b': [40, 620], 'color': '#E2483D', 'w': 8, 'label': 'hf', 'lp': [-40, 0], 'fs': 46}]

def levels():
    ys = {1: 600, 2: 300, 3: 170, 4: 120}
    it = []
    for n, E in ((1, '−13.6'), (2, '−3.40'), (3, '−1.51'), (4, '−0.85')):
        it += [{'t': 'line', 'pts': [[150, ys[n]], [700, ys[n]]], 'w': 6, 'color': INK}] + text(130, ys[n] + 14, f'n = {n}', 44, INK, 'end') + text(720, ys[n] + 16, E, 44, '#1F6FA8', 'start')
    it += [{'t': 'line', 'pts': [[150, 50], [700, 50]], 'w': 4, 'color': INK, 'dash': True}] + text(130, 66, 'n = ∞', 44, INK, 'end') + text(720, 66, '0', 44, '#1F6FA8', 'start')
    it += text(450, 680, 'E / eV', 36, '#1F6FA8')
    return it
LEV = levels()
LEV32 = [{'t': 'arrow', 'a': [430, 170], 'b': [430, 296], 'color': '#E2483D', 'w': 10}] + text(470, 250, '3 → 2：1.89 eV 紅光', 40, '#A3271F', 'start')

V = dict(slug='b04_bohr', title='線光譜與玻爾模型', src='原子世界', badge='DSE 物理 選修',
         say_map={'mvr': 'M V R', 'nh': 'N H', '2π': '二 pi', 'hf': 'H F'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='氫光點解只有幾種顏色？',
    cues=[{'id': 'a', 'text': '點解氫氣發出嘅光，只有幾條顏色？'},
          {'id': 'b', 'text': '由線光譜到玻爾模型，'},
          {'id': 'c', 'text': '一條片幫你睇明。'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=320, bare=True, items=TUBE, to='c-0.15'),
        D(90, 720, 900, w=900, h=220, bare=True, items=band(20, 'emit', H_LINES), at='a@只有', to='c-0.15'),
        S('只有四條？', 370, 1000, 66, '#E2483D', '#fff', at='a@幾條', to='c-0.15', k='slam', r=-3),
        TEX(r'E_n=-\frac{13.6}{n^2}\ \mathrm{eV}', 230, 1040, 100, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='spectra', tag='線光譜', short='光譜', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '熱嘅低壓氣體發出嘅光，經光柵分開，只見到幾條光線，叫發射光譜。'},
        {'id': 'b', 'text': '白光穿過冷氣體，連續光譜上面會出現黑線，叫吸收光譜。'},
        {'id': 'c', 'text': '同一種元素，彩線同黑線位置完全一樣，好似指紋咁。'}],
  beats=[
   ('a', [D(90, 380, 900, w=900, h=480, bare=True, items=EMIT),
          D(90, 380, 900, w=900, h=480, bare=True, items=ABS, at='b'),
          S('位置一樣 = 元素指紋', 230, 1000, 62, '#E2483D', '#fff', at='c@指紋', k='slam')])],
  card=dict(hd='【線光譜】', rows=[('發射：', '黑底<em>彩線</em>'), ('吸收：', '彩底<em>黑線</em>'), ('特點：', '位置一樣 = <em>元素指紋</em>')])),

 dict(file='postulates', tag='玻爾假設', short='假設', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '玻爾提出：電子只可以喺某啲軌道運行，'},
        {'id': 'b', 'text': '佢嘅角動量 m v r 等於 n h 除二 π。', 'say': '佢嘅角動量 M V R 等於 N H 除二 pi。'},
        {'id': 'c', 'text': '喺呢啲軌道上，電子唔會輻射能量，所以原子穩定。'},
        {'id': 'd', 'text': '電子由高能級跳去低能級，就放出一粒光子。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=660, bare=True, items=ATOM, to='d-0.1'),
          TEX(r'm_evr=\frac{nh}{2\pi}', 300, 1020, 100, at='b', to='d-0.1'),
          S('軌道上唔輻射', 330, 1200, 58, '#3FAE6B', '#fff', at='c@唔會輻射', to='d-0.1'),
          D(90, 340, 900, w=900, h=660, bare=True, items=JUMP, at='d'),
          TEX(r'hf=E_i-E_f', 340, 1040, 100, fg='#A3271F', at='d')])],
  card=dict(hd='【玻爾假設】', rows=[('軌道：', '<em>mₑvr = nh/2π</em>'), ('穩定：', '軌道上<em>唔輻射</em>'), ('躍遷：', '<em>hf = Eᵢ − E_f</em>')])),

 dict(file='levels', tag='能級', short='能級', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '氫原子能級等於負十三點六除 n 平方電子伏特。'},
        {'id': 'b', 'text': '能級係負數，因為電子俾核吸住，要俾能量先拉得走。'},
        {'id': 'c', 'text': '電子由 n 等於三跳落 n 等於二，放出一點八九電子伏特嘅光子，波長大約六百五十多納米，就係紅色嗰條線。'},
        {'id': 'd', 'text': '能級分立，所以只有特定波長。'}],
  beats=[
   ('a', [TEX(r'E_n=-\frac{13.6}{n^2}\ \mathrm{eV}', 230, 340, 90),
          D(110, 560, 860, w=900, h=700, bare=True, items=LEV, at='a@n 平方'),
          S('負數 = 被束縛', 330, 1210, 58, '#1F6FA8', '#fff', at='b@負數', to='c-0.1'),
          D(110, 560, 860, w=900, h=700, bare=True, items=LEV32, at='c'),
          S('能級分立 → 線光譜', 240, 1210, 58, '#E2483D', '#fff', at='d@分立', k='slam')])],
  card=dict(hd='【能級】', rows=[('公式：', '<em>Eₙ = −13.6/n² eV</em>'), ('負數：', '電子<em>被束縛</em>'), ('結果：', '能級分立 → <em>線光譜</em>')])),
]

V['ending'] = dict(
    say=['一，發射同吸收光譜位置一樣；', '二，角動量量子化，軌道上唔輻射；', '三，能級分立，所以出線光譜。'],
    rows=[('發射彩線 = 吸收黑線', '<em>元素指紋</em>'),
          ('<em>mₑvr = nh/2π</em>', '軌道上唔輻射'),
          ('Eₙ = <em>−13.6/n²</em> eV', '能級分立 → 線光譜')],
    els=[D(40, 1490, 470, w=900, h=480, bare=True, items=EMIT + ABS), D(560, 1470, 440, w=900, h=700, bare=True, items=LEV + LEV32)])
