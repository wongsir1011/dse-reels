# M1 眼睛：調節、視桿視錐與分辨本領｜格式：概念三幕（選修：醫學物理）
# 計算（Python 核對）：瞳孔 d = 2.5 mm、λ = 550 nm → θ = 1.22 × 550e-9 ÷ 2.5e-3 = 2.68 × 10⁻⁴ rad ✓
#   25 cm 外：s = 0.25 × 2.68e-4 = 6.7 × 10⁻⁵ m ≈ 0.067 mm ✓
import math
def eye(thick=26, rays='far', focus=None):
    cx, cy, R = 520, 300, 230
    it = [{'t': 'arc', 'c': [cx, cy], 'r': R, 'a0': 0, 'a1': 359.9, 'color': INK},
          {'t': 'arc', 'c': [cx, cy], 'r': R - 10, 'a0': -60, 'a1': 60, 'color': '#E2483D'}]
    lx = cx - R + 40
    pts = [[lx + thick * math.cos(math.radians(a)), cy + 95 * math.sin(math.radians(a))] for a in range(0, 361, 15)]
    it += [{'t': 'line', 'pts': [[round(x, 1), round(y, 1)] for x, y in pts], 'close': True, 'fill': '#BFE6FF', 'w': 5, 'color': INK}]
    it += [{'t': 'dot', 'c': [lx, cy - 112], 'r': 16, 'color': '#E2483D' if thick > 30 else '#F2A600'}, {'t': 'dot', 'c': [lx, cy + 112], 'r': 16, 'color': '#E2483D' if thick > 30 else '#F2A600'}]
    fx = focus or (cx + R - 10)
    if rays == 'far':
        for dy in (-70, 0, 70):
            it += [{'t': 'line', 'pts': [[20, cy + dy], [lx, cy + dy], [fx, cy]], 'w': 5, 'color': '#F2A600'}]
    else:
        for dy in (-70, 0, 70):
            it += [{'t': 'line', 'pts': [[60, cy], [lx, cy + dy], [fx, cy]], 'w': 5, 'color': '#F2A600'}]
        it += [{'t': 'dot', 'c': [60, cy], 'r': 12, 'color': '#E2483D'}]
    it += text(lx, cy + 175, '晶狀體', 36, '#1F6FA8') + text(cx + R - 20, cy + 210, '視網膜', 36, '#A3271F') + text(lx + 40, cy - 135, '睫狀肌', 32, '#B37A00', 'start')
    return it
FAR = eye(22, 'far') + text(520, 590, '望遠：睫狀肌放鬆，晶狀體薄', 38)
NEAR = eye(44, 'near') + text(520, 590, '望近：睫狀肌收縮，晶狀體厚', 38)
WL = [round(400 + i * 5, 0) for i in range(61)]
def bell(c, w, h):
    return [[x, round(h * math.exp(-((x - c) / w) ** 2), 3)] for x in WL]
CUR = dict(x=[400, 700], y=[0, 1.1], xt=[400, 500, 600, 700], yt=[0, 0.5, 1], xl='λ / nm', yl='相對吸收')
CONES = [{'pts': bell(445, 35, 1), 'color': '#4A6FD8', 'w': 6}, {'pts': bell(540, 45, 1), 'color': '#3FAE6B', 'w': 6}, {'pts': bell(570, 50, 1), 'color': '#E2483D', 'w': 6}]
ROD = [{'pts': bell(500, 50, 1), 'color': '#5A5F73', 'w': 6, 'dash': True}]
RES = [{'t': 'arc', 'c': [150, 200], 'r': 60, 'a0': 0, 'a1': 359.9, 'color': INK}, {'t': 'dot', 'c': [150, 200], 'r': 18, 'color': '#2B2140'},
       {'t': 'line', 'pts': [[150, 200], [820, 150]], 'w': 4, 'color': '#F2A600'}, {'t': 'line', 'pts': [[150, 200], [820, 250]], 'w': 4, 'color': '#F2A600'},
       {'t': 'dot', 'c': [820, 150], 'r': 14, 'color': '#E2483D'}, {'t': 'dot', 'c': [820, 250], 'r': 14, 'color': '#E2483D'},
       {'t': 'arc', 'c': [150, 200], 'r': 200, 'a0': -4.5, 'a1': 4.5, 'color': '#5B3FA8', 'label': 'θ', 'lp': [30, 0]},
       {'t': 'arrow', 'a': [860, 155], 'b': [860, 245], 'color': INK, 'w': 4, 'label': 's = θ × 物距', 'lp': [-10, 80], 'fs': 34}] + text(150, 300, '瞳孔 d', 36, '#1F6FA8') + text(480, 330, '物距 25 cm', 36)

V = dict(slug='m01_eye', title='眼睛：調節、視細胞與分辨本領', src='醫學物理', badge='DSE 物理 選修',
         say_map={'1.22λ/d': '一點二二 lambda 除 d', 'λ': 'lambda', 'θ': 'theta'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='眼睛點樣自動對焦？',
    cues=[{'id': 'a', 'text': '望遠望近，眼睛點樣自動對焦？'},
          {'id': 'b', 'text': '調節、視細胞、分辨本領，'},
          {'id': 'c', 'text': '一條片幫你睇明。'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=640, bare=True, items=FAR, to='a@望近'),
        D(90, 400, 900, w=900, h=640, bare=True, items=NEAR, at='a@望近', to='c-0.15'),
        S('自動對焦？', 360, 1060, 66, '#E2483D', '#fff', at='a@自動', to='c-0.15', k='slam', r=-3),
        TEX(r'\theta\approx\frac{1.22\lambda}{d}', 340, 1030, 110, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='accom', tag='調節', short='調節', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '眼睛靠改變晶狀體形狀對焦，叫調節。'},
        {'id': 'b', 'text': '望遠時睫狀肌放鬆，晶狀體變薄，焦距變長；'},
        {'id': 'c', 'text': '望近時睫狀肌收縮，晶狀體變厚，焦距變短。'},
        {'id': 'd', 'text': '睇得清嘅最近距離叫近點，正常大約二十五厘米；最遠叫遠點，正常係無限遠。'}],
  beats=[
   ('a', [S('調節：改變晶狀體形狀', 230, 350, 58, '#4A6FD8', '#fff'),
          D(90, 460, 900, w=900, h=640, bare=True, items=FAR, at='b', to='c-0.1'),
          D(90, 460, 900, w=900, h=640, bare=True, items=NEAR, at='c', to='d-0.1'),
          S('近點 25 cm', 160, 700, 62, '#E2483D', '#fff', at='d@近點'),
          S('遠點 ∞', 600, 700, 62, '#1F6FA8', '#fff', at='d@遠點')])],
  card=dict(hd='【調節】', rows=[('望遠：', '睫狀肌<em>放鬆</em>，晶狀體薄'), ('望近：', '睫狀肌<em>收縮</em>，晶狀體厚'), ('範圍：', '近點 <em>25 cm</em>，遠點 ∞')])),

 dict(file='cells', tag='視桿同視錐', short='視細胞', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '視網膜有兩種感光細胞。'},
        {'id': 'b', 'text': '視桿細胞喺暗光下工作，好敏感，但係分唔到顏色。'},
        {'id': 'c', 'text': '視錐細胞要強光，有三種，分別對藍、綠、紅光最敏感，所以我哋睇到顏色。'},
        {'id': 'd', 'text': '眼睛對唔同波長嘅反應唔同。'}],
  beats=[
   ('a', [G(80, 360, 920, **CUR, curves=ROD, draw=1.0, at='b'),
          S('視桿：暗光、黑白', 90, 1050, 54, '#5A5F73', '#fff', at='b'),
          G(80, 360, 920, **CUR, bare=True, curves=CONES, draw=1.4, at='c'),
          S('視錐：強光、顏色', 90, 1160, 54, '#E2483D', '#fff', at='c'),
          S('反應隨波長改變', 560, 1160, 52, '#2B2140', '#FFD84D', at='d', k='slam')])],
  card=dict(hd='【視細胞】', rows=[('視桿：', '<em>暗光</em>、黑白、好敏感'), ('視錐：', '<em>強光</em>、顏色，三種'), ('反應：', '隨<em>波長</em>改變')])),

 dict(file='resolve', tag='分辨本領', short='分辨', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '瞳孔係圓孔，光會衍射，所以眼睛分辨本領有限。'},
        {'id': 'b', 'text': '最細可分辨角度大約一點二二乘波長除瞳孔直徑。', 'say': '最細可分辨角度，大約一點二二乘 lambda，除瞳孔直徑 d。'},
        {'id': 'c', 'text': '瞳孔二點五毫米、波長五百五十納米，角度二點六八乘十嘅負四次方弧度。'},
        {'id': 'd', 'text': '乘番二十五厘米，即係大約零點零七毫米。'}],
  beats=[
   ('a', [D(90, 350, 900, w=900, h=360, bare=True, items=RES),
          TEX(r'\theta\approx\frac{1.22\lambda}{d}', 340, 760, 100, at='b'),
          TEX(r'\theta=\frac{1.22(550\times10^{-9})}{2.5\times10^{-3}}=2.68\times10^{-4}\ \mathrm{rad}', 60, 980, 56, at='c'),
          TEX(r's=0.25\times2.68\times10^{-4}\approx0.067\ \mathrm{mm}', 110, 1150, 56, fg='#A3271F', at='d')])],
  card=dict(hd='【分辨本領】', rows=[('公式：', '<em>θ ≈ 1.22λ/d</em>'), ('單位：', 'θ 用<em>弧度</em>'), ('距離：', '<em>s = θ × 物距</em>')])),
]

V['ending'] = dict(
    say=['一，睫狀肌改變晶狀體厚薄嚟調節；', '二，視桿睇暗光，視錐睇顏色；', '三，θ 約等於 1.22λ/d，乘物距得到距離。'],
    rows=[('<em>睫狀肌</em>改變晶狀體', '近點 25 cm，遠點 ∞'),
          ('視桿：<em>暗光</em>｜視錐：<em>顏色</em>', '三種視錐'),
          ('<em>θ ≈ 1.22λ/d</em>', 's = θ × 物距')],
    els=[D(40, 1480, 470, w=900, h=640, bare=True, items=NEAR), TEX(r'\theta\approx\frac{1.22\lambda}{d}', 580, 1520, 70)])
