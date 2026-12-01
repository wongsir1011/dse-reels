# R2 α、β、γ 輻射｜格式：比較對決（放射現象和核能）
# 定性比較；射程用課本常用數值。磁場方向核對：B 入紙（×），向右運動：
#   α（+）：F ∝ (+x̂) × (−ẑ) = +ŷ → 向上（微彎，質量大）；β（−）：向下（大幅彎，質量細）；γ：直行 ✓
import math
SRC = [{'t': 'line', 'pts': [[30, 270], [110, 270], [110, 330], [30, 330]], 'close': True, 'fill': '#5A5F73', 'w': 5, 'color': '#2B2140'}] + text(70, 380, '放射源', 34)
def ray(y0, x1, col, lab):
    return arrow((120, y0), (x1, y0), col, 9, lab, [0, -24], 46)
PAPER = [{'t': 'line', 'pts': [[300, 60], [320, 60], [320, 540], [300, 540]], 'close': True, 'fill': '#FFFFFF', 'w': 4, 'color': '#2B2140'}] + text(310, 590, '紙', 42)
ALU = [{'t': 'line', 'pts': [[500, 60], [530, 60], [530, 540], [500, 540]], 'close': True, 'fill': '#C9D3E8', 'w': 4, 'color': '#2B2140'}] + text(515, 590, '鋁 幾 mm', 42)
LEAD = [{'t': 'line', 'pts': [[700, 60], [780, 60], [780, 540], [700, 540]], 'close': True, 'fill': '#6B7080', 'w': 4, 'color': '#2B2140'}] + text(740, 590, '厚鉛', 42)
PEN = SRC + PAPER + ALU + LEAD + ray(150, 295, '#E2483D', 'α') + ray(300, 495, '#4A7DFF', 'β') + ray(450, 860, '#3FAE6B', 'γ') + \
      [{'t': 'line', 'pts': [[785, 450], [860, 450]], 'w': 4, 'color': '#3FAE6B', 'dash': True}]
IDS = nucleus(160, 180, 2, 2, 30) + text(160, 330, 'α', 70, '#E2483D') + text(160, 400, '氦核 ⁴₂He', 40) + text(160, 450, '+2', 46, '#A3271F') + \
      electron(450, 180, 26) + text(450, 330, 'β', 70, '#4A7DFF') + text(450, 400, '高速電子', 40) + text(450, 450, '−1', 46, '#1F6FA8')
def wave(x0, y0):
    return [{'t': 'line', 'pts': [[round(x0 + i * 4, 1), round(y0 + 30 * math.sin(i * 0.35), 1)] for i in range(41)], 'w': 7, 'color': '#3FAE6B'}]
IDS += wave(670, 180) + text(750, 330, 'γ', 70, '#3FAE6B') + text(750, 400, '電磁波', 40) + text(750, 450, '0', 46, '#2B7A4B')
def arcpath(R, up, n=30, L=700):
    pts = []
    for i in range(n + 1):
        x = L * i / n
        y = R - math.sqrt(max(R * R - x * x, 0)) if R < 1e8 else 0
        pts.append([round(120 + x, 1), round(300 - y if up else 300 + y, 1)])
    return pts
MAG = [{'t': 'line', 'pts': [[110, 40], [880, 40], [880, 560], [110, 560]], 'close': True, 'fill': '#F3EEFF', 'w': 0}] + bfield(170, 90, 840, 520, 112) + SRC + \
      [{'t': 'line', 'pts': arcpath(2600, True), 'w': 8, 'color': '#E2483D'}, {'t': 'line', 'pts': arcpath(420, False, 30, 400), 'w': 8, 'color': '#4A7DFF'},
       {'t': 'line', 'pts': [[120, 300], [860, 300]], 'w': 8, 'color': '#3FAE6B'}] + \
      text(840, 190, 'α 微彎', 44, '#A3271F', 'end') + text(560, 500, 'β 大彎', 44, '#1F6FA8', 'start') + text(840, 280, 'γ 直行', 44, '#2B7A4B', 'end') + text(300, 600, 'B（入紙）', 38, '#5B3FA8')

V = dict(slug='r02_abg', title='α、β、γ 輻射', src='放射現象和核能', badge='DSE 物理',
         say_map={'α': 'alpha', 'β': 'beta', 'γ': '伽瑪'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='紙、鋁、鉛，邊種擋得住？',
    cues=[{'id': 'a', 'text': '一張紙、一塊鋁、一塊鉛，邊種輻射擋得住？'},
          {'id': 'b', 'text': 'α 對決 β 對決 γ，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=620, bare=True, items=PEN, to='c-0.15'),
        S('α vs β vs γ', 320, 1080, 70, '#2B2140', '#FFD84D', at='b', keep=True, k='slam'),
    ])])

V['acts'] = [
 dict(file='identity', tag='身份', short='身份', label='第一回合', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一回合，身份。α 粒子係氦原子核，兩粒質子加兩粒中子，帶正二電荷。'},
        {'id': 'b', 'text': 'β 粒子係原子核放出嚟嘅高速電子，帶負一電荷。'},
        {'id': 'c', 'text': 'γ 射線係高能電磁波，冇電荷亦冇質量，以光速前進。'}],
  beats=[
   ('a', [D(90, 380, 900, w=900, h=500, bare=True, items=IDS[:8], to='b-0.1'),
          D(90, 380, 900, w=900, h=500, bare=True, items=IDS[:13], at='b', to='c-0.1'),
          D(90, 380, 900, w=900, h=500, bare=True, items=IDS, at='c'),
          S('γ：光速，冇質量', 290, 980, 58, '#3FAE6B', '#fff', at='c@光速', k='slam')])],
  card=dict(hd='【身份】', rows=[('α：', '氦核 ⁴₂He，<em>+2</em>'), ('β：', '高速電子，<em>−1</em>'), ('γ：', '電磁波，<em>0</em>')])),

 dict(file='penetrate', tag='電離 vs 穿透', short='穿透', label='第二回合', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二回合。α 質量大、電荷多，電離能力最強，但係好快用晒能量，空氣中只行幾厘米，一張紙就擋到。'},
        {'id': 'b', 'text': 'β 電離能力中等，幾毫米鋁片可以擋住。'},
        {'id': 'c', 'text': 'γ 電離能力最弱，穿透力最強，要好厚嘅鉛或者混凝土先可以減弱。'},
        {'id': 'd', 'text': '記住：電離越強，穿透越弱。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=620, bare=True, items=SRC + PAPER + ALU + LEAD),
          D(90, 360, 900, w=900, h=620, bare=True, items=ray(150, 295, '#E2483D', 'α'), at='a@一張紙'),
          D(90, 360, 900, w=900, h=620, bare=True, items=ray(300, 495, '#4A7DFF', 'β'), at='b@鋁片'),
          D(90, 360, 900, w=900, h=620, bare=True, items=ray(450, 860, '#3FAE6B', 'γ') + [{'t': 'line', 'pts': [[785, 450], [860, 450]], 'w': 4, 'color': '#3FAE6B', 'dash': True}], at='c@厚'),
          S('電離越強 → 穿透越弱', 200, 1080, 60, '#2B2140', '#FFD84D', at='d', k='slam', r=-2)])],
  card=dict(hd='【電離 vs 穿透】', rows=[('α：', '電離<em>最強</em>；紙擋'), ('β：', '中等；幾 mm 鋁擋'), ('γ：', '電離最弱；<em>厚鉛</em>減弱'), '>電離越強 → 穿透越弱'])),

 dict(file='field', tag='喺磁場入面', short='磁場', label='第三回合', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三回合，放入磁場或者電場。γ 冇電荷，直行唔彎。'},
        {'id': 'b', 'text': 'α 同 β 電荷相反，彎向相反方向。'},
        {'id': 'c', 'text': 'β 質量細好多，彎得最厲害；α 質量大，只係微微彎。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=640, bare=True, items=MAG, draw=2.0),
          S('γ 唔彎', 380, 1060, 60, '#3FAE6B', '#fff', at='a@直行'),
          S('α、β：彎向相反', 280, 1060, 58, '#5B3FA8', '#fff', at='b@相反', to='c-0.1'),
          S('β 彎得多（質量細）', 250, 1060, 58, '#4A7DFF', '#fff', at='c', k='slam')])],
  card=dict(hd='【對決表】', rows=[('γ：', '唔彎'), ('α、β：', '彎向<em>相反</em>'), ('β：', '彎得多（質量細）'), ('α：', '微彎')])),
]

V['ending'] = dict(
    say=['一，α 係氦核、β 係電子、γ 係電磁波；', '二，電離越強，穿透越弱：紙、鋁、厚鉛；', '三，磁場入面 γ 唔彎，α 同 β 彎向相反。'],
    rows=[('α 氦核、β 電子、<em>γ 電磁波</em>', '+2、−1、0'),
          ('<em>電離越強，穿透越弱</em>', '紙、鋁、厚鉛'),
          ('磁場：<em>γ 唔彎</em>', 'α、β 彎向相反；β 彎得多')],
    els=[D(40, 1480, 460, w=900, h=620, bare=True, items=PEN), D(540, 1480, 460, w=900, h=640, bare=True, items=MAG)])
