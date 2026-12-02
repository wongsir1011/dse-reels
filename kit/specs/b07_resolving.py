# B7 分辨本領與電子顯微鏡｜格式：比較對決（選修：原子世界）
# 計算（Python 核對）：瑞利判據 θ ≈ 1.22λ/d；眼 λ = 550 nm、瞳孔 d = 3 mm → θ = 2.24 × 10⁻⁴ rad ✓
#   電子經 50 kV 加速：λ = h/√(2mₑeV) = 5.49 × 10⁻¹² m（非相對論估算；可見光 ~5.5 × 10⁻⁷ m → 短約 10⁵ 倍）✓
# 強度圖：示意用 sinc²，單位 = 第一極小距離；d = 1 時一個中央極大落喺另一個第一極小（剛好分辨）
import math
def sinc2(u):
    return 1.0 if abs(u) < 1e-9 else (math.sin(math.pi * u) / (math.pi * u)) ** 2
def pair(d):
    xs = [round(-3 + i * 0.03, 2) for i in range(201)]
    a = [[x, round(sinc2(x + d / 2), 3)] for x in xs]
    b = [[x, round(sinc2(x - d / 2), 3)] for x in xs]
    t = [[x, round(sinc2(x + d / 2) + sinc2(x - d / 2), 3)] for x in xs]
    return [{'pts': a, 'color': '#4A6FD8', 'w': 4, 'dash': True}, {'pts': b, 'color': '#3FAE6B', 'w': 4, 'dash': True}, {'pts': t, 'color': '#E2483D', 'w': 8}]
AX = dict(x=[-3, 3], y=[0, 2.2], xt=[], yt=[], xl='位置', yl='光強')
def airy(cx, cy, s=1.0, col='#FFD84D'):
    it = [{'t': 'dot', 'c': [cx, cy], 'r': 34 * s, 'color': col}]
    for r in (62, 90):
        it += [{'t': 'arc', 'c': [cx, cy], 'r': r * s, 'a0': 0, 'a1': 359.9, 'color': col}]
    return it
def dark(x0, y0, w, h):
    return [{'t': 'line', 'pts': [[x0, y0], [x0 + w, y0], [x0 + w, y0 + h], [x0, y0 + h]], 'close': True, 'fill': '#1E1A2E', 'w': 0}]
BLUR = dark(30, 30, 400, 360) + airy(205, 210) + airy(255, 210, col='#FFE98A') + text(230, 440, '光學：分唔開', 40, '#A3271F')
SHARP = dark(470, 30, 400, 360) + [{'t': 'dot', 'c': [600, 210], 'r': 22, 'color': '#9BFF7A'}, {'t': 'dot', 'c': [740, 210], 'r': 22, 'color': '#9BFF7A'}] + text(670, 440, '電子：清楚', 40, '#2B7A4B')

def column(x, kind):
    it = [{'t': 'line', 'pts': [[x - 40, 40], [x + 40, 40], [x + 40, 110], [x - 40, 110]], 'close': True, 'fill': '#AEB6C8', 'w': 5, 'color': INK}]
    for y in (190, 330):
        it += [{'t': 'line', 'pts': [[x - 120, y], [x - 60, y], [x - 60, y + 50], [x - 120, y + 50]], 'close': True, 'fill': '#C98A4B', 'w': 4, 'color': INK},
               {'t': 'line', 'pts': [[x + 60, y], [x + 120, y], [x + 120, y + 50], [x + 60, y + 50]], 'close': True, 'fill': '#C98A4B', 'w': 4, 'color': INK}]
    it += [{'t': 'line', 'pts': [[x, 110], [x - 30, 215], [x, 355], [x, 470]], 'w': 6, 'color': '#4A6FD8'}, {'t': 'line', 'pts': [[x, 110], [x + 30, 215], [x, 355]], 'w': 6, 'color': '#4A6FD8'}]
    if kind == 'tem':
        it += [{'t': 'line', 'pts': [[x - 90, 470], [x + 90, 470]], 'w': 8, 'color': '#3FAE6B'}, {'t': 'line', 'pts': [[x, 470], [x - 70, 600]], 'w': 6, 'color': '#4A6FD8'}, {'t': 'line', 'pts': [[x, 470], [x + 70, 600]], 'w': 6, 'color': '#4A6FD8'},
               {'t': 'line', 'pts': [[x - 130, 600], [x + 130, 600]], 'w': 12, 'color': '#9BFF7A'}] + text(x + 100, 450, '薄樣本', 42, '#2B7A4B', 'start') + text(x, 670, 'TEM：穿過 → 睇內部', 44, '#1F6FA8')
    else:
        it += [{'t': 'line', 'pts': [[x - 110, 500], [x + 110, 500], [x + 110, 560], [x - 110, 560]], 'close': True, 'fill': '#3FAE6B', 'w': 4, 'color': INK},
               {'t': 'arrow', 'a': [x + 5, 495], 'b': [x + 150, 420], 'color': '#F2A600', 'w': 6}] + text(x + 150, 390, '探測器', 42, '#B37A00', 'start') + \
              text(x, 615, '樣本表面', 40, '#2B7A4B') + text(x, 670, 'SEM：掃描 → 睇立體', 44, '#A3271F')
    it += text(x, 26, '電子槍', 38)
    return it
TEMSEM = column(230, 'tem') + column(670, 'sem') + text(450, 270, '磁透鏡', 42, '#8A5A2B')
TBL_HTML = THEAD('光學顯微鏡', '電子顯微鏡', '#3FAE6B', '#4A6FD8') + TBL([('用乜', '可見光', '電子束'), ('波長', '~5 × 10⁻⁷ m', '~5 × 10⁻¹² m'), ('聚焦', '玻璃透鏡', '<em>磁透鏡</em>'), ('樣本', '可以係活', '要放<em>真空</em>')])

V = dict(slug='b07_resolving', title='分辨本領與電子顯微鏡', src='原子世界', badge='DSE 物理 選修',
         say_map={'1.22λ/d': '一點二二 lambda 除 d', 'θ': 'theta', 'λ': 'lambda', 'TEM': 'T E M', 'SEM': 'S E M', 'STM': 'S T M'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='點解光學顯微鏡睇唔清病毒？',
    cues=[{'id': 'a', 'text': '光學顯微鏡放大幾多倍都睇唔清病毒？'},
          {'id': 'b', 'text': '光學對電子，'},
          {'id': 'c', 'text': '一條片幫你睇明分辨本領！'}],
    beats=[('a', [
        D(90, 420, 900, w=900, h=480, bare=True, items=BLUR, to='c-0.15'),
        D(90, 420, 900, w=900, h=480, bare=True, items=SHARP, at='b', to='c-0.15'),
        S('放大都冇用？', 340, 960, 66, '#E2483D', '#fff', at='a@睇唔清', to='c-0.15', k='slam', r=-3),
        TEX(r'\theta\approx\frac{1.22\lambda}{d}', 340, 1030, 110, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='rayleigh', tag='分辨本領', short='瑞利', label='第一回合', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '光穿過圓孔會衍射，一點變成一個光圈。'},
        {'id': 'b', 'text': '兩點太近，光圈重疊就分唔開。'},
        {'id': 'c', 'text': '瑞利判據：最細可分辨角度大約等於一點二二乘波長除孔徑。', 'say': '瑞利判據：最細可分辨角度，大約等於一點二二乘 lambda，除孔徑 d。'},
        {'id': 'd', 'text': '所以波長越短、孔徑越大，分辨本領越好。'}],
  beats=[
   ('a', [D(290, 360, 500, w=440, h=420, bare=True, items=dark(20, 20, 400, 360) + airy(220, 200), to='b-0.1'),
          G(80, 360, 920, **AX, curves=pair(0.5), at='b', to='c-0.1'),
          S('分唔開', 400, 1060, 60, '#E2483D', '#fff', at='b@分唔開', to='c-0.1'),
          G(80, 360, 920, **AX, curves=pair(1.0), at='c'),
          S('剛好分辨：極大落喺極小', 200, 1060, 54, '#3FAE6B', '#fff', at='c', to='d-0.1'),
          TEX(r'\theta\approx\frac{1.22\lambda}{d}', 340, 1150, 90, fg='#A3271F', at='c@孔徑'),
          S('λ ↓ 或 d ↑ → 睇得更清', 230, 1060, 56, '#2B2140', '#FFD84D', at='d@波長越短')])],
  card=dict(hd='【瑞利判據】', rows=[('公式：', '<em>θ ≈ 1.22λ/d</em>'), ('改善：', '<em>λ ↓</em> 或 d ↑'), ('例：', '眼 θ ≈ 2.2 × 10⁻⁴ rad')])),

 dict(file='em', tag='電子顯微鏡', short='電子', label='第二回合', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '光學顯微鏡受可見光波長限制。'},
        {'id': 'b', 'text': '電子嘅德布羅意波長短好多：經五萬伏特加速，波長大約五點五乘十嘅負十二次方米，比可見光短約十萬倍。'},
        {'id': 'c', 'text': '透射電子顯微鏡 TEM，電子穿過薄樣本，睇內部結構；'},
        {'id': 'd', 'text': '掃描電子顯微鏡 SEM，掃描表面，睇立體外形。'}],
  beats=[
   ('a', [TEX(r'\lambda_{\text{light}}\approx5\times10^{-7}\ \mathrm{m}', 170, 350, 76, to='c-0.1'),
          TEX(r'\lambda_e=\frac{h}{\sqrt{2m_eeV}}=5.5\times10^{-12}\ \mathrm{m}', 90, 520, 72, fg='#A3271F', at='b', to='c-0.1'),
          S('短約 10⁵ 倍', 380, 740, 62, '#E2483D', '#fff', at='b@十萬倍', to='c-0.1', k='slam'),
          D(90, 340, 900, w=900, h=700, bare=True, items=TEMSEM, at='c')])],
  card=dict(hd='【電子顯微鏡】', rows=[('原理：', '電子 <em>λ 短好多</em>'), ('TEM：', '穿過薄樣本，睇<em>內部</em>'), ('SEM：', '掃表面，睇<em>立體</em>')])),

 dict(file='table', tag='對決表', short='對決', label='第三回合', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '總結：光學顯微鏡用可見光，玻璃透鏡，樣本可以係活嘅；'},
        {'id': 'b', 'text': '電子顯微鏡用電子，磁透鏡聚焦，樣本要放真空。'},
        {'id': 'c', 'text': '另外掃描隧穿顯微鏡 STM，用極尖探針掃過表面，可以睇到一粒粒原子。'}],
  beats=[
   ('a', [BX(TBL_HTML, 50, 360, 980, style='font-size:46px'),
          S('STM：探針睇到單粒原子', 200, 1000, 58, '#5B3FA8', '#fff', at='c@探針', k='slam')])],
  card=dict(hd='【對決】', rows=[('光學：', '光、玻璃透鏡、可睇<em>活樣本</em>'), ('電子：', '電子、<em>磁透鏡</em>、要真空'), ('STM：', '探針睇到<em>原子</em>')])),
]

V['ending'] = dict(
    say=['一，θ 約等於 1.22λ/d，波長越短睇得越清；', '二，電子波長短好多，所以分辨本領高；', '三，TEM 睇內部，SEM 睇表面，STM 睇原子。'],
    rows=[('<em>θ ≈ 1.22λ/d</em>', 'λ 越短越清'),
          ('電子 <em>λ 短 10⁵ 倍</em>', '分辨本領高'),
          ('TEM 內部｜SEM 表面', 'STM <em>原子</em>')],
    els=[G(40, 1480, 470, **AX, curves=pair(1.0)), TEX(r'\theta\approx\frac{1.22\lambda}{d}', 590, 1520, 70)])
