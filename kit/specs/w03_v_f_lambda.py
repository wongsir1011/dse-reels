# W3 v = fλ、反射與折射｜格式：公式拆解（波動 → 波的本質）
# 計算（Python 核對）：聲波 340 ÷ 680 = 0.50 m ✓
#   水波槽：深水 v = 0.30、λ = 1.5 cm → f = 20 Hz ✓；淺水 λ = 1.0 cm → v = 20 × 0.010 = 0.20 m s⁻¹ ✓
# 水波槽動畫：深水 λ 105 px、淺水 70 px（比例 1.5 : 1.0 ✓），f 相同
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
RT = {'w': 700, 'h': 700, 'mode': 'refract', 'lambda': 105, 'lambda2': 70, 'f': 0.4, 'boundary': 330}
# 反射／折射光線圖（diagram 900×560）：界面 y = 280
import math
def ray(cx, cy, ang, L):   # ang: degrees from +x (screen, y down)
    return [round(cx + L * math.cos(math.radians(ang)), 1), round(cy + L * math.sin(math.radians(ang)), 1)]
REFL = [{'t': 'line', 'pts': [[60, 380], [840, 380]], 'w': 10, 'color': '#8E96A8'},
        {'t': 'line', 'pts': [[450, 380], [450, 60]], 'w': 4, 'dash': True, 'color': '#2B2140'},
        {'t': 'arrow', 'a': ray(450, 380, 230, 300), 'b': [450, 380], 'color': '#E2483D', 'w': 10},
        {'t': 'arrow', 'a': [450, 380], 'b': ray(450, 380, 310, 300), 'color': '#E2483D', 'w': 10},
        {'t': 'arc', 'c': [450, 380], 'r': 110, 'a0': 90, 'a1': 130, 'label': 'i', 'fs': 40},
        {'t': 'arc', 'c': [450, 380], 'r': 110, 'a0': 50, 'a1': 90, 'label': 'r', 'fs': 40},
        {'t': 'text', 'x': 450, 'y': 470, 'text': '反射：i = r', 'fs': 42, 'color': '#A3271F'}]
# 深水（下）→ 淺水（上）：sin r = sin i × (0.20/0.30)；i = 40° → r = 25.4°
I = 40; Rr = math.degrees(math.asin(math.sin(math.radians(I)) * 0.20 / 0.30))
REFR = [{'t': 'line', 'pts': [[0, 0], [900, 0], [900, 280], [0, 280]], 'close': True, 'fill': '#BCE0F7', 'w': 0},
        {'t': 'line', 'pts': [[0, 280], [900, 280]], 'w': 6, 'color': '#8E96A8'},
        {'t': 'line', 'pts': [[450, 40], [450, 520]], 'w': 4, 'dash': True, 'color': '#2B2140'},
        {'t': 'arrow', 'a': ray(450, 280, 90 + I, 280), 'b': [450, 280], 'color': '#1F6FA8', 'w': 10},
        {'t': 'arrow', 'a': [450, 280], 'b': ray(450, 280, -90 + Rr, 240), 'color': '#1F6FA8', 'w': 10},
        {'t': 'text', 'x': 760, 'y': 120, 'text': '淺水：v ↓', 'fs': 44}, {'t': 'text', 'x': 760, 'y': 460, 'text': '深水', 'fs': 44},
        {'t': 'text', 'x': 230, 'y': 120, 'text': '向法線偏', 'fs': 46, 'color': '#A3271F'}]

V = dict(slug='w03_v_f_lambda', title='波速、反射與折射', src='波動', badge='DSE 物理', say_map={'λ': 'lambda', 'v = fλ': 'v 等於 f lambda'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='v = fλ：入淺水，邊個量變？',
    cues=[{'id': 'a', 'text': '水波由深水入淺水，點解波紋會變密？'},
          {'id': 'b', 'text': '仲會轉方向？'},
          {'id': 'c', 'text': '公式、符號、快題，三步，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('ripple', 190, 340, 700, 700, RT, to='b'),
        S('淺水', 230, 380, 52, '#1F6FA8', '#fff', at='a@淺水', to='b'), S('深水', 230, 980, 52, '#1F6FA8', '#fff', at='a@深水', to='b'),
        D(90, 420, 900, w=900, h=560, bare=True, items=REFR, at='b', to='c-0.15'),
        TEX(r'v=f\lambda', 370, 1060, 100, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，公式。波速等於頻率乘波長。'},
        {'id': 'b', 'text': '頻率係每秒有幾多個完整波經過，每個波長度係 λ，所以每秒行嘅距離就係 f 乘 λ。'},
        {'id': 'c', 'text': '例如三百四十米每秒、六百八十赫茲嘅聲波，波長係零點五米。'}],
  beats=[
   ('a', [TEX(r'v=f\lambda', 350, 370, 130, k='zoom'),
          S('波速 m s⁻¹', 90, 640, 52, '#1F6FA8', '#fff', at='a@波速'), S('頻率 Hz', 430, 640, 52, '#E2483D', '#fff', at='a@頻率'),
          S('波長 m', 730, 640, 52, '#3FAE6B', '#fff', at='a@波長'),
          DYN('wave', 60, 760, 960, 260, {'w': 960, 'h': 260, 'A': 70, 'lambda': 240, 'f': 1.0}, at='b'),
          S('每秒 f 個 λ', 360, 1050, 60, '#2B2140', '#FFD84D', at='b@每秒行', k='slam', to='c'),
          TEX(r'\lambda=\frac{340}{680}=0.50\ \mathrm{m}', 270, 1050, 70, at='c@零點五')])],
  card=dict(hd='【v = fλ】', rows=[('v：', '波速（m s⁻¹）'), ('f：', '頻率（Hz）'), ('λ：', '波長（m）'), ('例：', '340 ÷ 680 = <em>0.50 m</em>')])),

 dict(file='change', tag='邊個量變', short='反射折射', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，反射同折射，邊個量變？反射，波速、頻率、波長全部唔變，入射角等於反射角。'},
        {'id': 'b', 'text': '折射係波入咗另一種介質，波速改變。'},
        {'id': 'c', 'text': '記住：頻率由波源決定，永遠唔變；所以波速變細，波長都跟住變細。'},
        {'id': 'd', 'text': '水波入淺水，速度慢咗，就會向法線方向偏。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=560, bare=True, items=REFL),
          S('v、f、λ 全部不變', 240, 920, 62, '#3FAE6B', '#fff', at='a@全部唔變', k='slam', r=-2)]),
   ('b', [DYN('ripple', 190, 340, 700, 640, dict(RT, h=640, boundary=300)),
          S('v 變', 100, 1010, 62, '#E2483D', '#fff', at='b@波速改變', k='slam'),
          S('f 不變', 400, 1010, 62, '#3FAE6B', '#fff', at='c@頻率', k='slam'),
          S('λ 跟 v 變', 700, 1010, 62, '#5B3FA8', '#fff', at='c@波長', k='slam'),
          S('頻率由波源決定', 300, 1150, 58, '#2B2140', '#FFD84D', at='c@波源', to='d')]),
   ('d', [D(90, 360, 900, w=900, h=560, bare=True, items=REFR),
          S('入淺水：v ↓、λ ↓，向法線偏', 110, 960, 58, '#1F6FA8', '#fff', at='d@法線', k='slam', r=-2)])],
  card=dict(hd='【反射 vs 折射】', rows=[('反射：', 'v、f、λ 全部不變；i = r'), ('折射：', 'v 變，<em>f 不變</em>，λ 跟 v 變'), ('入淺水：', 'v ↓、λ ↓，向法線偏')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，快題。水波喺深水，波速零點三米每秒，波長一點五厘米，頻率係二十赫茲。'},
        {'id': 'b', 'text': '入咗淺水，波長變成一厘米，頻率仍然係二十赫茲，所以波速係二十乘零點零一，零點二米每秒。'},
        {'id': 'c', 'text': '陷阱：唔好以為入淺水頻率會變！'}],
  beats=[
   ('a', [DYN('ripple', 40, 360, 460, 640, dict(RT, w=460, h=640, boundary=300)),
          S('深水', 560, 420, 54, '#1F6FA8', '#fff', at='a@深水'),
          TEX(r'f=\frac{0.30}{0.015}=20\ \mathrm{Hz}', 530, 520, 56, at='a@二十赫茲'),
          S('淺水', 560, 700, 54, '#1F6FA8', '#fff', at='b@淺水'),
          TEX(r'v=20\times0.010', 540, 800, 56, at='b@二十乘'),
          TEX(r'=0.20\ \mathrm{m\,s^{-1}}', 580, 920, 60, fg='#A3271F', at='b@零點二'),
          S('入淺水 f 變？✗', 300, 1100, 64, '#E2483D', '#fff', at='c@頻率會變', k='slam', r=-2)])],
  card=dict(hd='【快題】', rows=[('深水：', 'f = 0.30 ÷ 0.015 = 20 Hz'), ('淺水：', 'f <em>仍然 20 Hz</em>'), ('v：', '20 × 0.010 = <em>0.20 m s⁻¹</em>'),
                                ('記住：', '頻率由波源決定')])),
]

V['ending'] = dict(
    say=['一，波速等於 f λ；', '二，反射三個量都唔變；', '三，折射頻率唔變，波速同波長一齊變。'],
    rows=[('v = <em>fλ</em>', '340 ÷ 680 = 0.50 m'),
          ('反射：<em>全部不變</em>', 'i = r'),
          ('折射：<em>f 不變</em>', 'v、λ 一齊變；入淺水向法線偏')],
    els=[DYN('ripple', 40, 1480, 260, 260, dict(RT, w=700, h=700)), TEX(r'v=f\lambda', 640, 1520, 72)])
