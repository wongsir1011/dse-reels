# E6 電阻率｜格式：公式拆解（電和磁 → 電路）
# 計算（Python 核對）：銅 ρ = 1.7 × 10⁻⁸ Ω m，L = 10 m，直徑 1.0 mm
#   A = π(0.50 × 10⁻³)² = 7.85 × 10⁻⁷ m² ✓；R = 1.7e-8 × 10 ÷ 7.85e-7 = 0.216 ≈ 0.22 Ω ✓
#   L × 2 → 0.43 Ω ✓；直徑 × 2 → A × 4 → 0.054 Ω（÷ 4）✓
def wirebar(x0, x1, y, th, color='#E8A25A', lab=None):
    it = [{'t': 'line', 'pts': [[x0, y - th / 2], [x1, y - th / 2], [x1, y + th / 2], [x0, y + th / 2]], 'close': True, 'fill': color, 'w': 5, 'color': '#2B2140'},
          {'t': 'dot', 'c': [x1, y], 'r': th / 2, 'color': '#F6C48A'}]
    if lab: it += text((x0 + x1) / 2, y - th / 2 - 20, lab, 50)
    return it
BASIC = wirebar(60, 700, 160, 90, lab='') + arrow((60, 270), (700, 270), '#3FAE6B', 8, 'L', [0, -22], 60) + \
        [{'t': 'dot', 'c': [820, 160], 'r': 70, 'color': '#F6C48A'}] + text(820, 300, 'A', 60, '#A3271F')
LEN = wirebar(80, 420, 130, 60, lab='L → R') + wirebar(80, 800, 330, 60, lab='2L → 2R')
DIA = [{'t': 'dot', 'c': [230, 200], 'r': 70, 'color': '#F6C48A'}, {'t': 'dot', 'c': [620, 200], 'r': 140, 'color': '#F6C48A'}] + \
      text(230, 330, '直徑 d：A', 50) + text(620, 400, '直徑 2d：A × 4', 50, '#A3271F') + text(450, 540, 'R ÷ 4', 64, '#A3271F')
MAT = wirebar(80, 800, 130, 56, '#E8A25A', '銅：ρ 細 → 做電線') + wirebar(80, 800, 350, 56, '#9AA3B5', '鎳鉻合金：ρ 大 → 做電熱線')

V = dict(slug='e06_resistivity', title='電阻率', src='電和磁', badge='DSE 物理',
         say_map={'ρ': 'rho', 'Ω m': '歐姆米', 'ρL 除 A': 'rho L 除 A'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='冷氣機點解要用粗電線？',
    cues=[{'id': 'a', 'text': '冷氣機點解要用粗啲嘅電線？'},
          {'id': 'b', 'text': '公式、符號、快題，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=460, bare=True, items=wirebar(80, 760, 120, 30, lab='幼線') + wirebar(80, 760, 320, 90, lab='粗線'), to='c-0.15'),
        S('粗線？', 400, 920, 70, '#E2483D', '#fff', at='a@粗', to='c-0.15', k='slam', r=-3),
        TEX(r'R=\frac{\rho L}{A}', 380, 1030, 90, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，導線嘅電阻同長度成正比，同截面積成反比：'},
        {'id': 'b', 'text': 'R 等於 ρL 除 A。'},
        {'id': 'c', 'text': 'ρ 叫電阻率，resistivity，單位歐姆米，只取決於物料同溫度。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=380, bare=True, items=BASIC),
          TEX(r'R=\frac{\rho L}{A}', 380, 800, 100, at='b'),
          S('ρ：Ω m｜只睇物料同溫度', 160, 1080, 56, '#5B3FA8', '#fff', at='c@歐姆米', k='slam')])],
  card=dict(hd='【電阻率】', rows=[('公式：', 'R = ρL ÷ A'), ('單位：', 'ρ：Ω m'), ('ρ 決定於：', '<em>物料同溫度</em>')])),

 dict(file='change', tag='點樣變', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步。長度加倍，電阻加倍。截面積加倍，電阻減半。'},
        {'id': 'b', 'text': '最常見陷阱：直徑加倍，截面積係四倍，所以電阻變四分一。'},
        {'id': 'c', 'text': '電線用銅，因為銅電阻率細；電熱線用鎳鉻合金，電阻率大，易發熱。'},
        {'id': 'd', 'text': '粗電線電阻細，所以大電流嘅電器要用粗線。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=400, bare=True, items=LEN)]),
   ('b', [D(90, 340, 900, w=900, h=560, bare=True, items=DIA),
          S('直徑 × 2 → R ÷ 4！', 260, 980, 62, '#E2483D', '#fff', at='b@四分一', k='slam', r=-2)]),
   ('c', [D(90, 360, 900, w=900, h=420, bare=True, items=MAT),
          S('粗線 → R 細 → 大電流電器', 150, 920, 58, '#2B2140', '#FFD84D', at='d@粗電線', k='slam')])],
  card=dict(hd='【點樣變】', rows=[('L × 2：', 'R × 2'), ('直徑 × 2：', 'A × 4 → <em>R ÷ 4</em>'), ('銅：', 'ρ 細，做電線'), ('鎳鉻：', 'ρ 大，做電熱線')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。先計截面積，半徑零點五毫米，A 等於 π 乘半徑平方，七點八五乘十嘅負七次方平方米。'},
        {'id': 'b', 'text': 'R 等於一點七乘十嘅負八次方，乘十，除 A，大約零點二二歐姆。'},
        {'id': 'c', 'text': '陷阱：用半徑唔係直徑，毫米要轉米。'}],
  beats=[
   ('a', [BX('<h3>快題</h3>10 m 長銅線，直徑 <em>1.0 mm</em>，ρ = 1.7 × 10⁻⁸ Ω m。求電阻。', 60, 350, 960, style='font-size:46px'),
          TEX(r'A=\pi(0.50\times10^{-3})^2=7.85\times10^{-7}\ \mathrm{m^2}', 50, 640, 50, at='a@半徑'),
          TEX(r'R=\frac{(1.7\times10^{-8})(10)}{7.85\times10^{-7}}=0.22\ \Omega', 110, 800, 60, fg='#A3271F', at='b'),
          S('用半徑｜mm → m', 320, 1030, 62, '#E2483D', '#fff', at='c@半徑', k='slam', r=-2)])],
  card=dict(hd='【快題】', rows=[('面積：', 'A = πr²（<em>用半徑</em>）'), ('答案：', 'R = <em>0.22 Ω</em>'), ('單位：', 'mm 先轉 m')])),
]

V['ending'] = dict(
    say=['一，R 等於 ρL 除 A；', '二，直徑加倍電阻變四分一；', '三，計面積用半徑，單位轉米。'],
    rows=[('R = <em>ρL ÷ A</em>', 'ρ 只睇物料同溫度'),
          ('直徑 × 2 → <em>R ÷ 4</em>', '粗線電阻細'),
          ('A = πr²：<em>用半徑</em>', 'mm 轉 m')],
    els=[D(40, 1500, 560, w=900, h=380, bare=True, items=BASIC), TEX(r'R=\frac{\rho L}{A}', 680, 1490, 64)])
