# A6 視差、秒差距與星等｜格式：公式拆解（選修：天文和航天科學）
# 計算（Python 核對）：比鄰星 p = 0.768″ → d = 1/p = 1.30 pc ✓ = 1.30 × 3.26 = 4.24 ly ✓
#   1 pc ≈ 2.06 × 10⁵ AU ≈ 3.26 ly ✓；星等只講定性（課程唔要求計）
def para(show_p=True):
    it = [{'t': 'line', 'pts': [[0, 0], [900, 0], [900, 130], [0, 130]], 'close': True, 'fill': '#1E1A2E', 'w': 0}] + \
         [{'t': 'dot', 'c': [60 + i * 70, 30 + (i * 37) % 80], 'r': 4, 'color': '#FFFFFF'} for i in range(12)] + text(450, 170, '遙遠背景星（唔郁）', 42, '#5A5F73')
    it += [{'t': 'dot', 'c': [450, 600], 'r': 46, 'color': '#FFC93C'}, {'t': 'line', 'pts': [[200, 600], [700, 600]], 'w': 4, 'color': '#8E96A8', 'dash': True},
           {'t': 'dot', 'c': [200, 600], 'r': 24, 'color': '#4A8BD8'}, {'t': 'dot', 'c': [700, 600], 'r': 24, 'color': '#4A8BD8'}]
    it += text(200, 660, '1 月', 46) + text(700, 660, '7 月', 46) + text(450, 680, '2 AU', 46, '#5B3FA8')
    it += [{'t': 'dot', 'c': [450, 300], 'r': 16, 'color': '#FF8A5C'}] + text(510, 300, '近星', 46, '#A3271F', 'start')
    it += [{'t': 'line', 'pts': [[200, 600], [450, 300], [600, 120]], 'w': 4, 'color': '#E2483D', 'dash': True},
           {'t': 'line', 'pts': [[700, 600], [450, 300], [300, 120]], 'w': 4, 'color': '#1F6FA8', 'dash': True}]
    it += [{'t': 'dot', 'c': [600, 100], 'r': 12, 'color': '#FF8A5C'}, {'t': 'dot', 'c': [300, 100], 'r': 12, 'color': '#FF8A5C'}]
    if show_p:
        it += [{'t': 'line', 'pts': [[450, 300], [450, 600]], 'w': 3, 'color': '#2B2140'}] + text(470, 400, 'p', 46, '#A3271F', 'start')
    return it
PAR = para()
FINGER = [{'t': 'line', 'pts': [[440, 600], [460, 600], [460, 260], [440, 260]], 'close': True, 'fill': '#F2C9A0', 'w': 5, 'color': '#2B2140'},
          {'t': 'dot', 'c': [450, 255], 'r': 14, 'color': '#F2C9A0'}] + text(250, 200, '閉左眼', 42, '#1F6FA8') + text(650, 200, '閉右眼', 42, '#A3271F') + \
         [{'t': 'line', 'pts': [[360, 260], [360, 600]], 'w': 4, 'color': '#1F6FA8', 'dash': True}, {'t': 'line', 'pts': [[540, 260], [540, 600]], 'w': 4, 'color': '#A3271F', 'dash': True}]
MAG = [{'t': 'line', 'pts': [[60, 200], [840, 200]], 'w': 6, 'color': '#2B2140'}] + \
      [x for i, v in enumerate(('−1', '0', '1', '2', '3', '4', '5', '6')) for x in [{'t': 'line', 'pts': [[100 + i * 100, 185], [100 + i * 100, 215]], 'w': 4, 'color': '#2B2140'}] + text(100 + i * 100, 260, v, 36)] + \
      [{'t': 'dot', 'c': [100 + i * 100, 120], 'r': 34 - i * 4, 'color': '#FFE97A'} for i in range(8)] + text(150, 330, '光', 44, '#A3271F') + text(780, 330, '暗', 44, '#5A5F73')

V = dict(slug='a06_parallax', title='視差、秒差距與星等', src='天文和航天科學', badge='DSE 物理 選修',
         say_map={'parsec': 'parsec', 'pc': '秒差距', 'AU': 'A U', 'd = 1/p': 'D 等於一除 P'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='閉一隻眼就量到星嘅距離？',
    cues=[{'id': 'a', 'text': '閉一隻眼再開另一隻，手指會跳，'},
          {'id': 'b', 'text': '天文學家就係咁量星嘅距離？'},
          {'id': 'c', 'text': '公式、意義、星等，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 420, 900, w=900, h=640, bare=True, items=FINGER, to='b-0.1'),
        D(90, 360, 900, w=900, h=720, bare=True, items=PAR, at='b', to='c-0.15'),
        TEX(r'd=\frac{1}{p}', 368, 1120, 100, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='parallax', tag='視差', short='視差', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，地球繞太陽轉，相隔半年喺軌道兩邊望同一粒近嘅恆星，'},
        {'id': 'b', 'text': '佢相對遙遠背景星嘅位置會移動。移動角度嘅一半叫視差角 p。'},
        {'id': 'c', 'text': '星越近，視差越大。天文學家用相隔半年嘅照片，量度位置移動計 p。'}],
  beats=[
   ('a', [D(90, 350, 900, w=900, h=720, bare=True, items=para(False), to='b@一半'),
          D(90, 350, 900, w=900, h=720, bare=True, items=PAR, at='b@一半'),
          S('越近 → p 越大', 330, 1120, 60, '#E2483D', '#fff', at='c@越近', k='slam'),
          S('相隔半年嘅照片', 310, 1230, 56, '#2B2140', '#FFD84D', at='c@照片')])],
  card=dict(hd='【視差】', rows=[('觀測：', '<em>相隔半年</em>'), ('視差角 p：', '移動角度<em>一半</em>'), ('距離：', '越近 → p 越大')])),

 dict(file='parsec', tag='秒差距', short='秒差距', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，視差角用角秒，一角秒係三千六百分之一度。'},
        {'id': 'b', 'text': '距離 d 等於一除 p，單位係秒差距，parsec。', 'say': '距離 D 等於一除 P，單位係秒差距，parsec。'},
        {'id': 'c', 'text': '一秒差距大約係三點二六光年，或者二十萬六千 AU。'}],
  beats=[
   ('a', [TEX(r'1^{\prime\prime}=\frac{1}{3600}^\circ', 302, 360, 95),
          TEX(r'd\ (\mathrm{pc})=\frac{1}{p\ (^{\prime\prime})}', 290, 580, 84, fg='#A3271F', at='b'),
          TEX(r'1\ \mathrm{pc}\approx3.26\ \mathrm{ly}\approx2.06\times10^5\ \mathrm{AU}', 120, 830, 60, at='c')])],
  card=dict(hd='【秒差距】', rows=[('公式：', 'd = 1 ÷ p（p：角秒；d：pc）'), ('角秒：', '1″ = 1/3600 度'), ('換算：', '1 pc ≈ <em>3.26 ly</em> ≈ 2.06 × 10⁵ AU')])),

 dict(file='quiz', tag='快題同星等', short='星等', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。比鄰星視差零點七六八角秒，距離等於一除零點七六八，一點三零秒差距，即係大約四點二光年。'},
        {'id': 'b', 'text': '另外，星嘅光暗用星等表示，數值越細越光。'},
        {'id': 'c', 'text': '視星等係喺地球睇落幾光；絕對星等係假設所有星放喺十秒差距外比較，反映真正發光本領。'},
        {'id': 'd', 'text': '課程只要求定性。'}],
  beats=[
   ('a', [TEX(r'd=\frac{1}{0.768}=1.30\ \mathrm{pc}\approx4.2\ \mathrm{ly}', 140, 340, 64, fg='#A3271F'),
          D(90, 520, 900, w=900, h=360, bare=True, items=MAG, at='b'),
          S('數值越細 = 越光', 310, 900, 58, '#E2483D', '#fff', at='b@越細', k='slam'),
          S('視星等：睇落幾光', 290, 1020, 54, '#1F6FA8', '#fff', at='c@視星等'),
          S('絕對星等：放喺 10 pc 比較', 200, 1130, 54, '#5B3FA8', '#fff', at='c@絕對星等'),
          S('只要求定性', 350, 1240, 54, '#2B2140', '#FFD84D', at='d')])],
  card=dict(hd='【快題同星等】', rows=[('比鄰星：', '1.30 pc ≈ <em>4.2 ly</em>'), ('星等：', '<em>數值細 = 光</em>'), ('視星等：', '睇落幾光'), ('絕對星等：', '放喺 10 pc 比較')])),
]

V['ending'] = dict(
    say=['一，相隔半年量視差角；', '二，d 等於一除 p，單位秒差距；', '三，星等數值越細越光，絕對星等放喺十秒差距比較。'],
    rows=[('<em>相隔半年</em>量視差角', 'p = 移動角度一半'),
          ('d = <em>1 ÷ p</em>', '1 pc ≈ 3.26 ly'),
          ('星等：<em>數值細 = 光</em>', '絕對星等：10 pc')],
    els=[D(40, 1460, 460, w=900, h=720, bare=True, items=PAR), TEX(r'd=\frac{1}{p}', 644, 1510, 90)])
