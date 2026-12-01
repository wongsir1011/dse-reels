# W7 電磁波譜｜格式：概念三幕（波動 → 光／電磁波）
# 計算（Python 核對）：c = 3.00 × 10⁸ m s⁻¹；100 MHz → λ = 3.0 m ✓；2.45 GHz → 0.122 m（只作參考）；可見光 400–700 nm
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
NAMES = ['無線電', '微波', '紅外線', '可見光', '紫外線', 'X 射線', 'γ 射線']
COLS = ['#8E96A8', '#B8A15A', '#E36B4F', None, '#8A5FD0', '#4A6FD8', '#2B2140']
W0, W1, Y0 = 20, 1020, 100
SEG = (W1 - W0) / 7
def band(i):
    x0 = W0 + SEG * i
    if COLS[i] is None:   # 可見光：彩虹
        rb = ['#E2483D', '#F28C28', '#F2D600', '#3FAE6B', '#4A6FD8', '#5B3FA8']
        return [{'t': 'line', 'pts': [[x0 + SEG / 6 * k, Y0], [x0 + SEG / 6 * (k + 1), Y0], [x0 + SEG / 6 * (k + 1), Y0 + 120], [x0 + SEG / 6 * k, Y0 + 120]], 'close': True, 'fill': c, 'w': 0} for k, c in enumerate(rb)] + \
               [{'t': 'line', 'pts': [[x0, Y0], [x0 + SEG, Y0], [x0 + SEG, Y0 + 120], [x0, Y0 + 120]], 'close': True, 'w': 5}]
    return [{'t': 'line', 'pts': [[x0, Y0], [x0 + SEG, Y0], [x0 + SEG, Y0 + 120], [x0, Y0 + 120]], 'close': True, 'fill': COLS[i], 'w': 5}]
LBL = lambda i: {'t': 'text', 'x': W0 + SEG * (i + 0.5), 'y': Y0 + 180 + (40 if i % 2 else 0), 'text': NAMES[i], 'fs': 40}
SPEC = sum((band(i) + [LBL(i)] for i in range(7)), [])
ARROWS = [{'t': 'arrow', 'a': [200, 40], 'b': [880, 40], 'color': '#E2483D', 'w': 10}, {'t': 'text', 'x': 540, 'y': 26, 'text': '波長 ↓　頻率 ↑　能量 ↑', 'fs': 38, 'color': '#A3271F'}]

V = dict(slug='w07_em_spectrum', title='電磁波譜', src='波動', badge='DSE 物理', say_map={'γ': '伽瑪', 'MHz': '兆赫'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='手機到 X 光，原來係同一種波',
    cues=[{'id': 'a', 'text': '手機、微波爐、遙控器、X 光，'},
          {'id': 'b', 'text': '佢哋其實係同一種波！'},
          {'id': 'c', 'text': '三幕，一條片幫你睇明電磁波譜！'}],
    beats=[('a', [
        S('手機', 100, 400, 60, '#fff', at='a@手機', r=-3), S('微波爐', 620, 400, 60, '#fff', at='a@微波爐', r=3),
        S('遙控器', 100, 560, 60, '#fff', at='a@遙控器', r=2), S('X 光', 640, 560, 60, '#fff', at='a@X 光', r=-2),
        D(30, 760, 1020, w=1040, h=380, bare=True, items=SPEC, at='b', to='c-0.15'),
        S('同一種波！', 330, 680, 76, '#E2483D', '#fff', at='b@同一種', to='c-0.15', k='slam'),
    ])])

V['acts'] = [
 dict(file='common', tag='共同特性', short='特性', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一幕，共同特性。所有電磁波，electromagnetic waves，都係橫波，可以喺真空傳播，'},
        {'id': 'b', 'text': '喺真空嘅速度全部一樣，係三乘十嘅八次方米每秒。'},
        {'id': 'c', 'text': '佢哋都會反射、折射、衍射同干涉。'}],
  beats=[
   ('a', [DYN('wave', 60, 380, 960, 260, {'w': 960, 'h': 260, 'A': 80, 'lambda': 300, 'f': 0.6, 'color': '#E2483D'}),
          S('橫波', 120, 700, 60, '#1F6FA8', '#fff', at='a@橫波', k='slam'), S('真空可傳播', 520, 700, 60, '#5B3FA8', '#fff', at='a@真空', k='slam'),
          TEX(r'c=3.00\times10^8\ \mathrm{m\,s^{-1}}', 200, 860, 72, at='b@三乘'),
          S('反射・折射・衍射・干涉', 170, 1070, 60, '#2B2140', '#FFD84D', at='c@反射', k='slam', r=-2)])],
  card=dict(hd='【共同特性】', rows=[('類型：', '橫波'), ('介質：', '可以喺<em>真空</em>傳播'), ('真空速度：', 'c = 3.00 × 10⁸ m s⁻¹'), ('都會：', '反射、折射、衍射、干涉')])),

 dict(file='order', tag='排次序', short='次序', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二幕，由波長最長排到最短：無線電波、微波、紅外線、可見光、紫外線、X 射線、伽瑪射線。'},
        {'id': 'b', 'text': '波長越短，頻率越高，能量越大。'},
        {'id': 'c', 'text': '可見光只係好窄嘅一段，大約四百到七百納米，紅光波長最長，紫光最短。'}],
  beats=[
   ('a', [D(30, 400, 1020, w=1040, h=380, bare=True, items=sum((band(i) + [LBL(i)] for i in range(1)), [])),
          D(30, 400, 1020, w=1040, h=380, bare=True, items=band(1) + [LBL(1)], at='a@微波'),
          D(30, 400, 1020, w=1040, h=380, bare=True, items=band(2) + [LBL(2)], at='a@紅外線'),
          D(30, 400, 1020, w=1040, h=380, bare=True, items=band(3) + [LBL(3)], at='a@可見光'),
          D(30, 400, 1020, w=1040, h=380, bare=True, items=band(4) + [LBL(4)], at='a@紫外線'),
          D(30, 400, 1020, w=1040, h=380, bare=True, items=band(5) + [LBL(5)], at='a@X 射線'),
          D(30, 400, 1020, w=1040, h=380, bare=True, items=band(6) + [LBL(6)], at='a@伽瑪'),
          D(30, 400, 1020, w=1040, h=380, bare=True, items=ARROWS, at='b'),
          D(100, 850, 880, w=880, h=200, bare=True, at='c@四百', items=[
              {'t': 'line', 'pts': [[40 + 800 / 6 * k, 40], [40 + 800 / 6 * (k + 1), 40], [40 + 800 / 6 * (k + 1), 130], [40 + 800 / 6 * k, 130]], 'close': True, 'fill': c, 'w': 0}
              for k, c in enumerate(['#E2483D', '#F28C28', '#F2D600', '#3FAE6B', '#4A6FD8', '#5B3FA8'])] + [
              {'t': 'text', 'x': 60, 'y': 185, 'text': '紅 700 nm', 'fs': 40, 'anchor': 'start', 'color': '#A3271F'},
              {'t': 'text', 'x': 840, 'y': 185, 'text': '紫 400 nm', 'fs': 40, 'anchor': 'end', 'color': '#5B3FA8'}])])],
  card=dict(hd='【次序】', rows=['無線電 → 微波 → 紅外 → 可見光 → 紫外 → X → γ', ('波長 ↓：', '頻率 ↑、<em>能量 ↑</em>'), ('可見光：', '400–700 nm（紅長紫短）')])),

 dict(file='uses', tag='用途＋快題', short='用途', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三幕，用途。無線電波用嚟廣播，微波用嚟煮嘢同流動通訊，紅外線用喺遙控器同熱成像，'},
        {'id': 'b', 'text': '紫外線令螢光物質發光同殺菌，X 射線照骨，伽瑪射線用喺放射治療。'},
        {'id': 'c', 'text': '快題：一百兆赫嘅 FM 電台，波長等於三乘十嘅八次方除一乘十嘅八次方，三米。'}],
  beats=[
   ('a', [BX('<div class="ln" style="border:0"><b>無線電</b><span>廣播</span></div>', 120, 350, 840, style='font-size:48px;padding:4px 40px', at='a@無線電'),
          BX('<div class="ln" style="border:0"><b>微波</b><span>微波爐、流動通訊</span></div>', 120, 450, 840, style='font-size:48px;padding:4px 40px', at='a@微波'),
          BX('<div class="ln" style="border:0"><b>紅外線</b><span>遙控器、熱成像</span></div>', 120, 550, 840, style='font-size:48px;padding:4px 40px', at='a@紅外線'),
          BX('<div class="ln" style="border:0"><b>紫外線</b><span>螢光、殺菌</span></div>', 120, 650, 840, style='font-size:48px;padding:4px 40px', at='b@紫外線'),
          BX('<div class="ln" style="border:0"><b>X 射線</b><span>照骨</span></div>', 120, 750, 840, style='font-size:48px;padding:4px 40px', at='b@X 射線'),
          BX('<div class="ln" style="border:0"><b>γ 射線</b><span>放射治療</span></div>', 120, 850, 840, style='font-size:48px;padding:4px 40px', at='b@伽瑪'),
          TEX(r'\lambda=\frac{c}{f}=\frac{3.00\times10^8}{1.00\times10^8}=3.0\ \mathrm{m}', 80, 1000, 58, at='c@波長'),
          S('FM 100 MHz', 380, 1200, 52, '#2B2140', '#FFD84D', at='c@一百兆赫')])],
  card=dict(hd='【用途】', rows=[('無線電：', '廣播'), ('微波：', '微波爐、通訊'), ('紅外：', '遙控、熱成像'), ('紫外：', '螢光、殺菌'),
                                ('X／γ：', '照骨／放射治療')])),
]

V['ending'] = dict(
    say=['一，電磁波係橫波，真空速度三乘十嘅八次方；', '二，次序：無線電、微波、紅外、可見光、紫外、X、伽瑪；', '三，波長越短，頻率同能量越高。'],
    rows=[('<em>橫波</em>，真空速度一樣', 'c = 3.00 × 10⁸ m s⁻¹'),
          ('次序：<em>波長長 → 短</em>', '無線電 → 微波 → 紅外 → 可見 → 紫外 → X → γ'),
          ('波長 ↓ → <em>頻率、能量 ↑</em>', 'λ = c ÷ f')],
    els=[D(40, 1500, 1000, w=1040, h=380, bare=True, items=sum((band(i) for i in range(7)), []))])
