# F16 拋體運動｜格式：60 秒例題（力和運動 → 拋體運動）
# 題目：由 20 m 高天台以 5.0 m s⁻¹ 水平拋出，忽略空氣阻力，g = 9.81 m s⁻²
#   t = √(2 × 20 ÷ 9.81) = 2.019 ≈ 2.02 s ✓；x = 5.0 × 2.019 = 10.10 ≈ 10.1 m ✓
#   vᵧ = 9.81 × 2.019 = 19.81 ≈ 19.8 m s⁻¹ ✓；v = √(5² + 19.81²) = 20.43 ≈ 20.4 m s⁻¹ ✓；tan⁻¹(19.81/5) = 75.8° ✓
# 速度三角形：20 px 每 m s⁻¹ → vₓ 100 px、vᵧ 396 px
import math
BG = ['linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#2B7A4B', '#2C4594', '#A3271F']
TF = math.sqrt(2 * 20 / 9.81); VY = 9.81 * TF
O = [200, 60]; VX_PX, VY_PX = 5 * 20, round(VY * 20)
TRI = [{'t': 'dot', 'c': O, 'r': 22, 'color': '#FFD84D'},
       {'t': 'arrow', 'a': O, 'b': [O[0] + VX_PX, O[1]], 'color': '#4A6FD8', 'w': 10},
       {'t': 'text', 'x': O[0] + 200, 'y': O[1] + 12, 'text': 'vx = 5.0', 'fs': 44, 'color': '#2C4594', 'anchor': 'start'},
       {'t': 'arrow', 'a': [O[0] + VX_PX, O[1]], 'b': [O[0] + VX_PX, O[1] + VY_PX], 'color': '#3FAE6B', 'w': 10},
       {'t': 'text', 'x': O[0] + VX_PX + 30, 'y': O[1] + 230, 'text': 'vy = 19.8', 'fs': 44, 'color': '#2B7A4B', 'anchor': 'start'}]
RES = [{'t': 'arrow', 'a': O, 'b': [O[0] + VX_PX, O[1] + VY_PX], 'color': '#E2483D', 'w': 12},
       {'t': 'text', 'x': O[0] - 30, 'y': O[1] + 280, 'text': 'v ≈ 20.4', 'fs': 46, 'color': '#A3271F', 'anchor': 'end'},
       {'t': 'arc', 'c': O, 'r': 70, 'a0': -75.8, 'a1': 0, 'label': '75.8°', 'fs': 34, 'lp': [30, 10]}]

V = dict(slug='f16_projectile', title='拋體運動', src='力和運動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='水平拋 vs 直跌：邊個先落地？',
    cues=[{'id': 'a', 'text': '一個波水平拋出，一個波同時放手，邊個先落地？'},
          {'id': 'b', 'text': '答案係同時！'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('hthrow', 90, 330, 900, 900, {'w': 900, 'h': 900, 'h0': 20, 'u': 5, 'scale': 40, 'slow': 1.3, 'drop': True, 'strobe': 0.25, 'loop': 1.2}, to='c-0.15'),
        TX('？', 820, 380, 160, at='a@邊個', to='b', m=['sway']),
        S('同時落地！', 520, 420, 76, '#E2483D', '#fff', at='b@同時', to='c-0.15', k='slam', r=4),
        A('ball', 820, 1100, 160, at='c', keep=True, m=['jump']),
    ])])

QBOX = ('<h3>例題</h3>由 <em>20 m</em> 高天台以 <em>5.0 m s⁻¹</em> 水平拋出一個波（忽略空氣阻力，g = 9.81 m s⁻²）。'
        '<br>(a) 幾耐落地？(b) 落地點離天台幾遠？(c) 落地速率？')

V['acts'] = [
 dict(file='question', tag='題目', short='題目', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，題目。由二十米高嘅天台，以五米每秒水平拋出一個波，忽略空氣阻力。'},
        {'id': 'b', 'text': '問：幾耐落地？落地點離天台幾遠？落地速率係幾多？'}],
  beats=[
   ('a', [BX(QBOX, 50, 340, 980, style='font-size:44px'),
          DYN('hthrow', 60, 720, 560, 580, {'w': 560, 'h': 580, 'h0': 20, 'u': 5, 'scale': 25, 'slow': 1.2, 'loop': 1.5}, at='a@水平拋出'),
          S('t = ？', 640, 790, 56, '#2C4594', '#fff', at='b@幾耐'), S('x = ？', 640, 920, 56, '#3FAE6B', '#fff', at='b@幾遠'),
          S('v = ？', 640, 1050, 56, '#E2483D', '#fff', at='b@速率')])]),

 dict(file='solve', tag='畫圖列式', short='列式', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，畫圖列式。拋體運動要拆開兩個方向。'},
        {'id': 'b', 'text': '水平方向冇力，速度一直係五米每秒；'},
        {'id': 'c', 'text': '垂直方向就係自由落體，初速係零。'},
        {'id': 'd', 'text': '用 s 等於半 g t 二次方，二十等於半乘九點八一乘 t 二次方，t 大約係二點零二秒。'},
        {'id': 'e', 'text': '水平距離等於五乘二點零二，大約十點一米。'}],
  beats=[
   ('a', [DYN('hthrow', 0, 330, 560, 960, {'w': 560, 'h': 960, 'h0': 20, 'u': 5, 'scale': 40, 'slow': 2.2, 'strobe': 0.3, 'vec': True, 'vk': 8, 'loop': 1.0}),
          S('水平：勻速', 580, 360, 54, '#4A6FD8', '#fff', at='b@水平', r=2),
          TEX(r'v_x=5.0\ \mathrm{m\,s^{-1}}', 580, 470, 54, at='b@五米'),
          S('垂直：自由落體', 580, 600, 54, '#3FAE6B', '#fff', at='c@自由落體', r=-2),
          TEX(r'20=\tfrac{1}{2}(9.81)t^2', 580, 720, 54, at='d@二十等於'),
          TEX(r't\approx2.02\ \mathrm{s}', 600, 870, 66, fg='#2C4594', at='d@二點零二'),
          TEX(r'x=5.0\times2.02', 580, 1020, 54, at='e'),
          TEX(r'\approx10.1\ \mathrm{m}', 640, 1150, 66, fg='#2B7A4B', at='e@十點一')])]),

 dict(file='answer', tag='陷阱＋答案', short='答案', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，陷阱同答案。落地嗰陣，垂直速度係九點八一乘二點零二，大約十九點八米每秒。'},
        {'id': 'b', 'text': '速率要用畢氏定理合埋水平速度，大約二十點四米每秒，方向係水平以下七十五點八度。'},
        {'id': 'c', 'text': '陷阱：落地時間只由高度決定，同水平速度無關。'}],
  beats=[
   ('a', [D(60, 340, 560, w=560, h=520, bare=True, items=TRI),
          TEX(r'v_y=9.81\times2.02\approx19.8\ \mathrm{m\,s^{-1}}', 50, 900, 54, at='a@十九點八'),
          D(60, 340, 560, w=560, h=520, bare=True, items=RES, at='b@畢氏定理'),
          TEX(r'v=\sqrt{5.0^2+19.8^2}\approx20.4\ \mathrm{m\,s^{-1}}', 50, 1040, 54, fg='#A3271F', at='b@二十點四'),
          S('水平以下 75.8°', 600, 560, 50, '#2B2140', '#FFD84D', at='b@七十五', r=3),
          S('t 只由高度決定', 260, 1190, 66, '#E2483D', '#fff', at='c@高度', k='slam', r=-2)])],
  card=dict(hd='【拋體運動】', rows=[('水平：', '勻速，v<sub>x</sub> = 5.0 m s⁻¹'), ('垂直：', '自由落體（u<sub>y</sub> = 0）'),
                                    ('t：', '只由高度決定 ≈ <em>2.02 s</em>；x ≈ 10.1 m'), ('落地：', '<em>20.4 m s⁻¹</em>，水平以下 75.8°')])),
]

V['ending'] = dict(
    say=['一，水平同垂直分開計；', '二，水平勻速，垂直自由落體；', '三，飛行時間只由高度決定。'],
    rows=[('水平、垂直<em>分開計</em>', '最後用畢氏定理合番'),
          ('水平<em>勻速</em>，垂直<em>自由落體</em>', 'v<sub>x</sub> 不變；v<sub>y</sub> = gt'),
          ('t 只由<em>高度</em>決定', '20 m → 2.02 s，同水平速度無關')],
    els=[A('ball', 60, 1540, 140, m=['jump']),
         A('coin', 820, 1520, 180, opt={'text': 'g', 'color': '#3FAE6B', 'glow': '#A8E6C0'}, m=['float'])])
