# A5 引力勢能與逃逸速度｜格式：公式拆解（選修：天文和航天科學）
# 計算（Python 核對）：地球 v_esc = √(2 × 6.67e-11 × 5.97e24 ÷ 6.37e6) = 1.12 × 10⁴ m s⁻¹ ✓
#   月球（M = 7.35e22 kg，R = 1.74e6 m）→ 2.37 × 10³ m s⁻¹ ✓
# U-r 圖：U ∝ −1/r，r 由 R 到 6R（以 −GMm/R = −1 標準化）
UG = dict(x=[0, 6], y=[-1.1, 0.2], xt=[0, 1, 2, 3, 4, 5, 6], yt=[-1, -0.5, 0], xl='r / R', yl='U / (GMm/R)')
UC = [[1 + i * 0.05, round(-1 / (1 + i * 0.05), 4)] for i in range(101)]
ROCKET = [{'t': 'dot', 'c': [450, 700], 'r': 320, 'color': '#4A8BD8'},
          {'t': 'line', 'pts': [[430, 360], [470, 360], [470, 240], [450, 200], [430, 240]], 'close': True, 'fill': '#FFFFFF', 'w': 5, 'color': '#2B2140'},
          {'t': 'line', 'pts': [[440, 360], [450, 410], [460, 360]], 'close': True, 'fill': '#FF9F3D', 'w': 3, 'color': '#E2483D'}] + \
         arrow((450, 180), (450, 40), '#E2483D', 10, '去到無限遠？', [150, 30], 42)
CMP = [{'t': 'dot', 'c': [230, 250], 'r': 160, 'color': '#4A8BD8'}, {'t': 'dot', 'c': [680, 250], 'r': 60, 'color': '#C9CBD4'}] + \
      text(230, 470, '地球', 46) + text(230, 530, '11.2 km s⁻¹', 46, '#A3271F') + text(680, 470, '月球', 46) + text(680, 530, '2.37 km s⁻¹', 46, '#1F6FA8')

V = dict(slug='a05_escape', title='引力勢能與逃逸速度', src='天文和航天科學', badge='DSE 物理 選修',
         say_map={'GMm': 'G M m', '2GM': '2 G M', 'GM': 'G M'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='幾快先可以離開地球？',
    cues=[{'id': 'a', 'text': '要幾快先可以完全離開地球？'},
          {'id': 'b', 'text': '公式、意義、快題，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=640, bare=True, items=ROCKET, to='c-0.15'),
        TEX(r'v_{\mathrm{esc}}=\sqrt{\frac{2GM}{R}}', 292, 1060, 95, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='potential', tag='引力勢能', short='勢能', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，喺天體附近，引力勢能等於負 GMm 除 r。'},
        {'id': 'b', 'text': '點解係負數？因為我哋將無限遠嘅勢能定為零，'},
        {'id': 'c', 'text': '物體越近天體，被吸得越實，勢能越負。要將物體搬去無限遠，就要俾佢能量。'}],
  beats=[
   ('a', [TEX(r'U=-\frac{GMm}{r}', 328, 350, 100, k='zoom'),
          G(90, 560, 900, **UG, curves=[{'pts': UC}], draw=1.4, at='b'),
          S('無限遠：U = 0', 540, 600, 50, '#3FAE6B', '#fff', at='b@零'),
          S('越近越負', 260, 1030, 58, '#E2483D', '#fff', at='c@越負', k='slam')])],
  card=dict(hd='【引力勢能】', rows=[('公式：', 'U = −GMm ÷ r'), ('零點：', '<em>無限遠</em> U = 0'), ('越近：', '越負')])),

 dict(file='escape', tag='逃逸速度', short='逃逸', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，用機械能守恆：喺地面嘅動能加勢能，要啱啱夠去到無限遠，總能量等於零。'},
        {'id': 'b', 'text': '½ m v 平方減 GMm 除 R 等於零，得到逃逸速度等於根號 2GM 除 R。',
         'say': '二分一 m v 平方，減 G M m 除 R，等於零，得到逃逸速度等於根號 2 G M 除 R。'},
        {'id': 'c', 'text': 'm 約咗，所以同火箭質量無關。'}],
  beats=[
   ('a', [TEX(r'\tfrac12 mv^2+\left(-\frac{GMm}{R}\right)=0', 166, 380, 87),
          TEX(r'v_{\mathrm{esc}}=\sqrt{\frac{2GM}{R}}', 302, 620, 100, fg='#A3271F', at='b@根號'),
          S('同物體質量無關', 300, 900, 62, '#2B2140', '#FFD84D', at='c@無關', k='slam', r=-2)])],
  card=dict(hd='【逃逸速度】', rows=[('守恆：', '½mv² − GMm/R = 0'), ('公式：', 'v<sub>esc</sub> = <em>√(2GM/R)</em>'), ('質量：', '同物體質量<em>無關</em>')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。地球質量五點九七乘十嘅二十四次方千克，半徑六點三七乘十嘅六次方米，代入，逃逸速度大約每秒十一點二公里。'},
        {'id': 'b', 'text': '月球質量細，逃逸速度得每秒二點三七公里，所以月球留唔住大氣。'},
        {'id': 'c', 'text': '陷阱：根號入面係 2GM，唔好同軌道速度 GM 搞亂。', 'say': '陷阱：根號入面係 2 G M，唔好同軌道速度嘅 G M 搞亂。'}],
  beats=[
   ('a', [TEX(r'v_{\mathrm{esc}}=\sqrt{\frac{2(6.67\times10^{-11})(5.97\times10^{24})}{6.37\times10^6}}', 80, 340, 56),
          TEX(r'=1.12\times10^4\ \mathrm{m\,s^{-1}}', 258, 560, 80, fg='#A3271F', at='a@十一點二'),
          D(90, 680, 900, w=900, h=560, bare=True, items=CMP, at='b'),
          S('逃逸 √(2GM/R) vs 軌道 √(GM/r)', 100, 1250, 52, '#E2483D', '#fff', at='c@搞亂', k='slam')])],
  card=dict(hd='【快題】', rows=[('地球：', '<em>11.2 km s⁻¹</em>'), ('月球：', '2.37 km s⁻¹（留唔住大氣）'), ('陷阱：', '逃逸 √(2GM/R) vs 軌道 √(GM/r)')])),
]

V['ending'] = dict(
    say=['一，引力勢能等於負 GMm 除 r；', '二，逃逸速度等於根號 2GM 除 R；', '三，同物體質量無關。'],
    rows=[('U = <em>−GMm ÷ r</em>', '無限遠 U = 0'),
          ('v<sub>esc</sub> = <em>√(2GM/R)</em>', '地球 11.2 km s⁻¹'),
          ('同物體質量<em>無關</em>', '唔好同軌道速度撈亂')],
    els=[G(40, 1480, 460, **UG, curves=[{'pts': UC}]), TEX(r'v_{\mathrm{esc}}=\sqrt{\frac{2GM}{R}}', 532, 1500, 70)])
