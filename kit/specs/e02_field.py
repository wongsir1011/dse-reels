# E2 電場與電場強度｜格式：概念三幕（電和磁 → 靜電學）
# 計算（Python 核對）：平行板 V = 2000 V，d = 0.020 m → E = 2000 ÷ 0.020 = 1.0 × 10⁵ V m⁻¹ ✓
#   電子受力 F = eE = 1.60 × 10⁻¹⁹ × 1.0 × 10⁵ = 1.6 × 10⁻¹⁴ N ✓（向正板）
# 點電荷：E ∝ 1/r²，示意箭咀 r → 160 px，2r → 40 px ✓
import math
def radial(cx, cy, sign, n=8, r0=60, r1=200):
    out = charge(cx, cy, sign, 44, 54)
    for k in range(n):
        a = 2 * math.pi * k / n; ca, sa = math.cos(a), math.sin(a)
        p0, p1 = (round(cx + r0 * ca, 1), round(cy + r0 * sa, 1)), (round(cx + r1 * ca, 1), round(cy + r1 * sa, 1))
        out += arrow(p0, p1, '#E2483D', 6) if sign == '+' else arrow(p1, p0, '#4A7DFF', 6)
    return out
POS, NEG = radial(220, 260, '+'), radial(680, 260, '-')
def dipole():
    out = [{'t': 'line', 'pts': [[352, 300], [548, 300]], 'w': 5, 'color': '#E2483D'}] + arrow((440, 300), (472, 300), '#E2483D', 5)
    for h in (80, 160, 250):
        for sg in (1, -1):
            pts = [[round(450 - 150 * math.cos(math.pi * t / 40), 1), round(300 - sg * h * math.sin(math.pi * t / 40), 1)] for t in range(41)]
            pts = [p for p in pts if math.hypot(p[0] - 300, p[1] - 300) > 54 and math.hypot(p[0] - 600, p[1] - 300) > 54]
            out += [{'t': 'line', 'pts': pts, 'w': 5, 'color': '#E2483D'}]
            m = [450, 300 - sg * h]; out += arrow((m[0] - 16, m[1]), (m[0] + 16, m[1]), '#E2483D', 5)
    for k in (-1, 0, 1):
        out += arrow((246, 300 + 40 * k), (120, 300 + 110 * k), '#E2483D', 5) + arrow((780, 300 + 110 * k), (654, 300 + 40 * k), '#E2483D', 5)
    return out + charge(300, 300, '+') + charge(600, 300, '-')
DIP = dipole()
def ef(r_px, flen, y):
    return charge(160, y, '+', 40, 50) + [{'t': 'dot', 'c': [160 + r_px, y], 'r': 12, 'color': '#FFD84D'}] + \
           arrow((172 + r_px, y), (172 + r_px + flen, y), '#E2483D', 10, 'E', [0, -26], 44)
EPT = ef(200, 160, 120) + text(260, 190, 'r', 40) + ef(400, 40, 360) + text(360, 430, '2r → E ÷ 4', 42, '#A3271F')
PLATES = [{'t': 'line', 'pts': [[120, 60], [780, 60]], 'w': 18, 'color': '#E2483D'}, {'t': 'line', 'pts': [[120, 500], [780, 500]], 'w': 18, 'color': '#4A7DFF'}] + \
         text(840, 74, '+2000 V', 40, '#A3271F', 'start') + text(840, 514, '0 V', 40, '#1F6FA8', 'start') + \
         [x for xx in range(180, 760, 100) for x in arrow((xx, 80), (xx, 480), '#E8A0A0', 5)]
ELEC = [{'t': 'dot', 'c': [470, 300], 'r': 26, 'color': '#4A7DFF'}] + text(470, 312, 'e⁻', 30, '#FFFFFF') + arrow((470, 268), (470, 150), '#2B2140', 10, 'F', [36, 0], 44)

V = dict(slug='e02_field', title='電場與電場強度', src='電和磁', badge='DSE 物理',
         say_map={'E 等於 F 除 q': 'E 等於 F 除 Q 細楷', 'V m⁻¹': '伏特每米', 'N C⁻¹': '牛頓每庫侖'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='冇接觸，點知對方存在？',
    cues=[{'id': 'a', 'text': '兩粒電荷冇接觸，點樣知道對方存在？'},
          {'id': 'b', 'text': '電場線、電場強度、平行板，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=600, bare=True, items=DIP, to='c-0.15'),
        S('冇接觸？', 380, 1000, 64, '#E2483D', '#fff', at='a@冇接觸', to='c-0.15', k='slam', r=-3),
        TEX(r'E=\frac{F}{q}', 400, 1060, 84, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='lines', tag='電場線', short='電場線', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '電荷喺周圍空間產生電場，electric field。'},
        {'id': 'b', 'text': '用電場線表示：方向就係正電荷受力嘅方向，由正電荷出發，去到負電荷。'},
        {'id': 'c', 'text': '線越密，電場越強。電場線唔會相交。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=520, bare=True, items=POS, to='b@去到'),
          D(90, 360, 900, w=900, h=520, bare=True, items=NEG, at='b@負電荷', to='c-0.1'),
          D(90, 360, 900, w=900, h=600, bare=True, items=DIP, at='c'),
          S('由正到負', 360, 980, 60, '#E2483D', '#fff', at='b@由正電荷', k='slam'),
          S('越密越強｜唔會相交', 230, 1100, 58, '#2B2140', '#FFD84D', at='c@越密', k='slam', r=-2)])],
  card=dict(hd='【電場線】', rows=[('方向：', '由<em>正</em>到<em>負</em>'), ('意思：', '正電荷受力方向'), ('疏密：', '越密越強，<em>永不相交</em>')])),

 dict(file='strength', tag='電場強度', short='強度', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '電場強度 E，係每庫侖正電荷受嘅力，單位牛頓每庫侖。'},
        {'id': 'b', 'text': '點電荷嘅電場強度，同距離平方成反比。'},
        {'id': 'c', 'text': '留意：E 係向量，兩粒電荷嘅電場要用向量加埋。'}],
  beats=[
   ('a', [TEX(r'E=\frac{F}{q}\quad(\mathrm{N\,C^{-1}})', 240, 360, 78, k='zoom'),
          TEX(r'E=\frac{Q}{4\pi\varepsilon_0 r^2}', 300, 560, 78, at='b'),
          D(90, 760, 900, w=900, h=480, bare=True, items=EPT, at='b@平方'),
          S('E 係向量：向量相加', 230, 1240, 56, '#5B3FA8', '#fff', at='c@向量', k='slam')])],
  card=dict(hd='【電場強度】', rows=[('定義：', 'E = F ÷ q（N C⁻¹）'), ('點電荷：', 'E = Q ÷ (4πε₀r²)'), ('向量：', '<em>要向量相加</em>')])),

 dict(file='plates', tag='平行板', short='平行板', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '兩塊平行金屬板之間係均勻電場，E 等於電勢差除距離。'},
        {'id': 'b', 'text': '二千伏特、相距兩厘米，E 等於十嘅五次方伏特每米。'},
        {'id': 'c', 'text': '電子受力等於 eE，一點六乘十嘅負十四次方牛頓，方向同電場相反，向正板。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=560, bare=True, items=PLATES),
          TEX(r'E=\frac{V}{d}', 380, 940, 80, at='a@電勢差'),
          TEX(r'E=\frac{2000}{0.020}=1.0\times10^5\ \mathrm{V\,m^{-1}}', 110, 940, 62, at='b', to='c-0.1'),
          D(90, 340, 900, w=900, h=560, bare=True, items=ELEC, at='c'),
          TEX(r'F=eE=1.6\times10^{-14}\ \mathrm{N}', 200, 940, 64, fg='#A3271F', at='c'),
          S('電子：反電場方向', 270, 1110, 58, '#4A7DFF', '#fff', at='c@相反', k='slam')])],
  card=dict(hd='【平行板】', rows=[('均勻電場：', 'E = V ÷ d'), ('單位：', 'V m⁻¹ = N C⁻¹'), ('呢題：', 'E = 1.0 × 10⁵ V m⁻¹'), ('電子：', '受力<em>反電場方向</em>')])),
]

V['ending'] = dict(
    say=['一，電場線由正到負，越密越強；', '二，E 等於 F 除 q，係向量；', '三，平行板係均勻電場，E 等於 V 除 d。'],
    rows=[('電場線：<em>正 → 負</em>', '越密越強，永不相交'),
          ('E = <em>F ÷ q</em>', '向量；點電荷 E ∝ 1/r²'),
          ('平行板：<em>E = V ÷ d</em>', '均勻電場')],
    els=[D(60, 1490, 440, w=900, h=600, bare=True, items=DIP), TEX(r'E=\frac{V}{d}', 680, 1500, 64)])
