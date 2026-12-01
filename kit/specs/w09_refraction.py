# W9 折射與折射率｜格式：公式拆解（波動 → 光）
# 計算（Python 核對）：空氣 → 玻璃 n = 1.50，i = 45° → sin r = sin 45° ÷ 1.50 = 0.471 → r = 28.1° ✓
#   玻璃中光速 v = 3.00 × 10⁸ ÷ 1.50 = 2.00 × 10⁸ m s⁻¹ ✓；λ 600 nm → 400 nm（f 不變）✓
#   筷子示意：水 → 空氣 n = 1.33，i = 30° → r = 41.7°（偏離法線）✓
import math
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
def ray(cx, cy, ang, L):   # ang: degrees on screen (0 = +x, y down)
    return [round(cx + L * math.cos(math.radians(ang)), 1), round(cy + L * math.sin(math.radians(ang)), 1)]
R45 = math.degrees(math.asin(math.sin(math.radians(45)) / 1.5))   # 28.1
# 空氣（上）→ 玻璃（下），diagram 900×560，界面 y = 260
SNELL = [{'t': 'line', 'pts': [[0, 260], [900, 260], [900, 560], [0, 560]], 'close': True, 'fill': '#BFE6FF', 'w': 0},
         {'t': 'line', 'pts': [[0, 260], [900, 260]], 'w': 6, 'color': '#5A5F73'},
         {'t': 'line', 'pts': [[450, 20], [450, 540]], 'w': 4, 'dash': True, 'color': '#2B2140'},
         {'t': 'arrow', 'a': ray(450, 260, 225, 300), 'b': [450, 260], 'color': '#E2483D', 'w': 10},
         {'t': 'arrow', 'a': [450, 260], 'b': ray(450, 260, 90 - R45, 280), 'color': '#E2483D', 'w': 10},
         {'t': 'arc', 'c': [450, 260], 'r': 110, 'a0': 90, 'a1': 135, 'label': 'i', 'fs': 44},
         {'t': 'arc', 'c': [450, 260], 'r': 120, 'a0': 270, 'a1': 270 + R45, 'label': 'r', 'fs': 44},
         {'t': 'text', 'x': 800, 'y': 200, 'text': '空氣', 'fs': 44, 'color': '#5A5F73'},
         {'t': 'text', 'x': 800, 'y': 500, 'text': '玻璃', 'fs': 44, 'color': '#1F6FA8'},
         {'t': 'text', 'x': 450, 'y': 0 + 14, 'text': '法線', 'fs': 36}]
# 筷子插水（開場），diagram 900×600：水面 y = 300
CHOP = [{'t': 'line', 'pts': [[230, 120], [670, 120], [670, 580], [230, 580]], 'close': True, 'fill': '#FFFFFF', 'w': 6, 'color': '#2B2140'},
        {'t': 'line', 'pts': [[236, 300], [664, 300], [664, 574], [236, 574]], 'close': True, 'fill': '#BFE6FF', 'w': 0},
        {'t': 'line', 'pts': [[236, 300], [664, 300]], 'w': 5, 'color': '#5A8FC8'},
        {'t': 'line', 'pts': [[170, 20], [450, 300]], 'w': 22, 'color': '#C98A4B'},
        {'t': 'line', 'pts': [[450, 300], [620, 400]], 'w': 22, 'color': '#C98A4B'},
        {'t': 'line', 'pts': [[450, 300], [560, 410]], 'w': 6, 'color': '#8E96A8', 'dash': True},
        {'t': 'text', 'x': 720, 'y': 380, 'text': '睇落', 'fs': 40, 'color': '#A3271F'},
        {'t': 'text', 'x': 520, 'y': 480, 'text': '實際', 'fs': 36, 'color': '#5A5F73'}]
TIRW = {'w': 900, 'h': 600, 'n1': 1.33, 'n2': 1.0, 'a0': 30, 'a1': 30, 'lab1': '水', 'lab2': '空氣', 'by': 280}

V = dict(slug='w09_refraction', title='折射與折射率', src='波動', badge='DSE 物理',
         say_map={'n₁ sin θ₁': 'N 一 sine theta 一', 'n₂ sin θ₂': 'N 二 sine theta 二', 'sin': 'sine', 'c 除 v': 'C 除 V'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='筷子落水點解「斷」？',
    cues=[{'id': 'a', 'text': '筷子放落水，點解好似斷咗？'},
          {'id': 'b', 'text': '公式、符號、快題，'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 360, 900, w=900, h=600, bare=True, items=CHOP, to='c-0.15'),
        S('斷咗？', 640, 1000, 70, '#E2483D', '#fff', at='a@斷咗', to='c-0.15', k='slam', r=-4),
        TEX(r'n_1\sin\theta_1=n_2\sin\theta_2', 170, 1060, 70, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，公式。光由空氣射入一種介質，'},
        {'id': 'b', 'text': '入射角嘅 sin 除以折射角嘅 sin，就係嗰種介質嘅折射率 n。'},
        {'id': 'c', 'text': '一般寫法係 n₁ sin θ₁ 等於 n₂ sin θ₂，叫 Snell\'s law，斯涅耳定律。',
         'say': '一般寫法係 N 一 sine theta 一，等於 N 二 sine theta 二，叫 Snell\'s law，斯涅耳定律。'},
        {'id': 'd', 'text': '角度一律由法線度起。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=560, bare=True, items=SNELL),
          TEX(r'n=\frac{\sin i}{\sin r}', 330, 950, 84, at='b@折射率'),
          TEX(r'n_1\sin\theta_1=n_2\sin\theta_2', 150, 950, 72, at='c', to='d-0.1'),
          S('Snell\'s law', 360, 1110, 56, '#5B3FA8', '#fff', at='c@Snell', to='d-0.1'),
          S('角度由法線度起！', 270, 960, 64, '#2B2140', '#FFD84D', at='d', k='slam', r=-2)])],
  card=dict(hd='【斯涅耳定律】', rows=[('公式：', 'n₁ sin θ₁ = n₂ sin θ₂'), ('空氣入介質：', 'n = sin i ÷ sin r'), ('角度：', '由<em>法線</em>度起')])),

 dict(file='symbols', tag='n 嘅意思', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，n 嘅意思。n 等於光喺真空嘅速度，除以喺介質嘅速度，'},
        {'id': 'b', 'text': '所以 n 一定大過一，n 越大，光越慢。'},
        {'id': 'c', 'text': '光由 n 細入 n 大，會偏向法線；反過嚟就偏離法線。'},
        {'id': 'd', 'text': '同水波一樣，頻率唔變，速度同波長一齊變細。'},
        {'id': 'e', 'text': '筷子斷咗，就係水底射出嚟嘅光，喺水面偏離法線。'}],
  beats=[
   ('a', [TEX(r'n=\frac{c}{v}', 380, 360, 110, k='zoom'),
          S('n ≥ 1', 150, 640, 62, '#1F6FA8', '#fff', at='b@大過一', to='c-0.1', k='slam'),
          S('n 大 → 光慢', 550, 640, 62, '#E2483D', '#fff', at='b@越慢', to='c-0.1', k='slam'),
          D(90, 590, 900, w=900, h=560, bare=True, items=SNELL, at='c', to='e-0.1'),
          S('入 n 大：偏向法線', 80, 1190, 54, '#5B3FA8', '#fff', at='c@偏向', to='d'),
          S('f 不變；v、λ 變細', 520, 1190, 54, '#3FAE6B', '#fff', at='d@頻率', to='e-0.1')]),
   ('e', [DYN('tir', 90, 360, 900, 600, TIRW),
          S('水 → 空氣：偏離法線', 220, 1030, 62, '#A3271F', '#fff', at='e@偏離', k='slam', r=-2)])],
  card=dict(hd='【折射率】', rows=[('定義：', 'n = c ÷ v（n ≥ 1）'), ('入 n 大：', '<em>偏向</em>法線'), ('出 n 細：', '偏離法線'), ('不變：', '<em>f</em>；v、λ 變細')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。光以四十五度射入折射率一點五嘅玻璃。'},
        {'id': 'b', 'text': 'sin r 等於 sin 四十五度除一點五，零點四七一，折射角二十八點一度。',
         'say': 'sine r 等於 sine 四十五度除一點五，零點四七一，折射角二十八點一度。'},
        {'id': 'c', 'text': '玻璃入面光速係三乘十嘅八次方除一點五，即係二乘十嘅八次方米每秒。'},
        {'id': 'd', 'text': '陷阱：計數機要用 degree 模式。'}],
  beats=[
   ('a', [BX('<h3>快題</h3>光由空氣以 <em>45°</em> 射入玻璃，n = <em>1.50</em>。<br>求折射角同玻璃中光速。', 60, 350, 960, style='font-size:46px'),
          TEX(r'\sin r=\frac{\sin 45^\circ}{1.50}=0.471', 140, 680, 70, at='b'),
          TEX(r'r=28.1^\circ', 330, 820, 80, fg='#A3271F', at='b@二十八點一'),
          TEX(r'v=\frac{3.00\times10^8}{1.50}=2.00\times10^8\ \mathrm{m\,s^{-1}}', 70, 960, 60, at='c'),
          S('計數機：DEG 模式！', 300, 1150, 62, '#E2483D', '#fff', at='d@degree', k='slam', r=-2)])],
  card=dict(hd='【快題】', rows=[('折射角：', 'r = <em>28.1°</em>'), ('光速：', 'v = 2.00 × 10⁸ m s⁻¹'), ('陷阱：', '計數機用 <em>degree</em>')])),
]

V['ending'] = dict(
    say=['一，n₁ sin θ₁ 等於 n₂ sin θ₂，角度由法線度；', '二，n 等於 c 除 v，入 n 大偏向法線；', '三，頻率唔變，速度同波長變細。'],
    rows=[('n₁ sin θ₁ = <em>n₂ sin θ₂</em>', '角度由法線度起'),
          ('n = <em>c ÷ v</em>', '入 n 大：偏向法線'),
          ('<em>f 不變</em>', 'v、λ 一齊變細')],
    els=[D(60, 1470, 360, w=900, h=560, bare=True, items=SNELL), TEX(r'n=\frac{c}{v}', 700, 1500, 64)])
