# H2 比熱容 E = mcΔT｜格式：公式拆解（熱和氣體 → 溫度、熱和內能）
# 計算（Python 核對）：1.5 kg 水 25 → 100 °C：E = 1.5 × 4200 × 75 = 472 500 J ≈ 4.73 × 10⁵ J ✓
#   2000 W（冇熱散失）：t = 472 500 ÷ 2000 = 236.25 ≈ 236 s ≈ 3.9 分鐘 ✓
#   同樣 E 俾 1.5 kg 鋁（c = 900）：ΔT = 472 500 ÷ 1350 = 350 °C（只作比較，唔出畫面數字）
BG = ['linear-gradient(180deg,#FFE9D6 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#C2571A', '#2C4594', '#A3271F']
KETTLE = [{'t': 'line', 'pts': [[120, 60], [380, 60], [420, 400], [80, 400]], 'close': True, 'fill': '#E8E8F0', 'w': 7},
          {'t': 'line', 'pts': [[380, 110], [470, 130], [470, 300], [405, 320]], 'w': 18, 'color': '#3B3F52'},
          {'t': 'line', 'pts': [[120, 60], [60, 20]], 'w': 14, 'color': '#3B3F52'},
          {'t': 'line', 'pts': [[100, 220], [400, 220], [418, 380], [84, 380]], 'close': True, 'fill': '#7FC8F8', 'w': 4},
          {'t': 'line', 'pts': [[60, 400], [440, 400], [440, 440], [60, 440]], 'close': True, 'fill': '#3B3F52', 'w': 5}]

V = dict(slug='h02_specific_heat', title='比熱容', src='熱和氣體', badge='DSE 物理', say_map={'ΔT': 'delta T'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='E = mcΔT：點解煲水咁耐？',
    cues=[{'id': 'a', 'text': '點解煲水要咁耐，但係空鑊一燒就好熱？'},
          {'id': 'b', 'text': '關鍵係比熱容！'},
          {'id': 'c', 'text': '公式、符號、快題，三步，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 400, 480, w=480, h=460, bare=True, items=KETTLE, to='c-0.15'),
        DYN('counter', 120, 880, 420, 110, {'from': 25, 'to': 100, 'dur': 4, 'unit': '°C'}, to='c-0.15',
            style='font-family:HKBlack;font-size:90px;color:#4A6FD8;text-align:center;white-space:nowrap'),
        D(600, 560, 400, w=400, h=200, bare=True, at='a@空鑊', to='c-0.15', items=[{'t': 'line', 'pts': [[20, 40], [300, 40], [260, 130], [60, 130]], 'close': True, 'fill': '#3B3F52', 'w': 6}, {'t': 'line', 'pts': [[300, 60], [390, 40]], 'w': 16, 'color': '#8B5A2B'}]), A('fire', 640, 720, 200, at='a@空鑊', to='c-0.15', m=['pulse']),
        S('好快熱！', 660, 400, 60, '#E2483D', '#fff', at='a@好熱', to='c-0.15', k='slam', r=4),
        S('比熱容 c', 330, 1090, 84, '#2B2140', '#FFD84D', at='b@比熱容', to='c-0.15', k='slam', r=-2),
        A('thermo', 880, 1040, 90, opt={'level': .7}, at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，公式。要令物體升溫，需要嘅能量等於質量乘比熱容乘溫度變化。'},
        {'id': 'b', 'text': '比熱容，specific heat capacity，就係令一千克物質升一度所需嘅能量。'},
        {'id': 'c', 'text': '水嘅比熱容係四千二百，鋁只係九百，所以同樣能量，鋁升溫快好多。'}],
  beats=[
   ('a', [TEX(r'E=mc\Delta T', 260, 380, 130, k='zoom'),
          S('質量', 200, 640, 54, '#4A6FD8', '#fff', at='a@質量'), S('比熱容', 430, 640, 54, '#E2483D', '#fff', at='a@比熱容'),
          S('溫度變化', 700, 640, 54, '#3FAE6B', '#fff', at='a@溫度變化'),
          S('1 kg 升 1 °C 所需能量', 170, 800, 62, '#2B2140', '#FFD84D', at='b@一千克', k='slam', r=-2, to='c'),
          A('crate', 120, 820, 280, opt={'text': '水 4200', 'color': '#7FC8F8', 'fs': 44}, at='c@水'),
          A('crate', 640, 820, 280, opt={'text': '鋁 900', 'color': '#C9C9D6', 'fs': 44}, at='c@鋁'),
          S('升溫慢', 170, 1110, 54, '#4A6FD8', '#fff', at='c@快好多'), S('升溫快', 700, 1110, 54, '#E2483D', '#fff', at='c@快好多', k='slam')])],
  card=dict(hd='【比熱容】', rows=[('公式：', 'E = mcΔT'), ('c：', '1 kg 升 1 °C 所需能量'), ('例子：', '水 4200、鋁 900（J kg⁻¹ °C⁻¹）')])),

 dict(file='symbols', tag='每個符號', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，每個符號。c 嘅單位係焦耳每千克每度。'},
        {'id': 'b', 'text': 'ΔT 係溫度變化，用攝氏度或者開爾文都一樣，因為變化一度就係一開爾文。'},
        {'id': 'c', 'text': '另外，熱容量 C 等於 m c，係成件物體升一度所需嘅能量，唔好同比熱容撈亂。'}],
  beats=[
   ('a', [BX('<div class="ln"><b style="color:#E2483D">E</b><span>能量</span><span>J</span></div>', 100, 360, 880, style='font-size:54px;padding:6px 40px'),
          BX('<div class="ln"><b style="color:#4A6FD8">m</b><span>質量</span><span>kg</span></div>', 100, 490, 880, style='font-size:54px;padding:6px 40px'),
          BX('<div class="ln"><b style="color:#E2483D">c</b><span>比熱容</span><span>J kg⁻¹ °C⁻¹</span></div>', 100, 620, 880, style='font-size:54px;padding:6px 40px', at='a@焦耳'),
          BX('<div class="ln"><b style="color:#3FAE6B">ΔT</b><span>溫度變化</span><span>°C 或 K</span></div>', 100, 750, 880, style='font-size:54px;padding:6px 40px', at='b'),
          S('ΔT：1 °C ＝ 1 K', 300, 920, 62, '#3FAE6B', '#fff', at='b@一開爾文', k='slam', to='c'),
          TEX(r'C=mc', 360, 920, 96, at='c@熱容量'),
          S('熱容量 C：成件物體（J °C⁻¹）', 110, 1110, 54, '#2C4594', '#fff', at='c@成件物體', r=-2)])],
  card=dict(hd='【符號】', rows=[('c：', 'J kg⁻¹ °C⁻¹'), ('ΔT：', '°C 同 K 數值一樣'), ('熱容量：', 'C = mc（成件物體，J °C⁻¹）')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，快題。電熱水煲有一點五千克水，由二十五度煲到一百度。'},
        {'id': 'b', 'text': '能量係一點五乘四千二百乘七十五，大約四點七三乘十嘅五次方焦耳。'},
        {'id': 'c', 'text': '如果水煲功率二千瓦，冇熱散失，就要二百三十六秒，大約四分鐘。'}],
  beats=[
   ('a', [D(60, 360, 420, w=480, h=460, bare=True, items=KETTLE),
          S('m = 1.5 kg', 560, 400, 54, '#4A6FD8', '#fff', at='a@一點五'), S('25 → 100 °C', 560, 520, 54, '#3FAE6B', '#fff', at='a@一百度'),
          S('P = 2000 W', 560, 640, 54, '#F2A600', '#fff', at='c@二千瓦'),
          TEX(r'E=1.5\times4200\times75\approx4.73\times10^5\ \mathrm{J}', 40, 870, 56, at='b'),
          TEX(r't=\frac{E}{P}=\frac{472\,500}{2000}\approx236\ \mathrm{s}', 120, 1040, 62, fg='#A3271F', at='c@二百三十六')])],
  card=dict(hd='【快題】', rows=[('E：', '1.5 × 4200 × 75 ≈ <em>4.73 × 10⁵ J</em>'), ('t：', 'E ÷ P ≈ <em>236 s</em>'), ('實際：', '會長啲，因為有熱散失')])),
]

V['ending'] = dict(
    say=['一，E 等於 m c ΔT；', '二，比熱容係一千克升一度所需能量；', '三，熱容量 C 等於 m c，唔好撈亂。'],
    rows=[('E = <em>mcΔT</em>', 'ΔT 用 °C 或 K 都得'),
          ('比熱容 c：<em>1 kg 升 1 °C</em>', '水 4200，鋁 900（J kg⁻¹ °C⁻¹）'),
          ('熱容量 <em>C = mc</em>', '成件物體升 1 °C，唔好撈亂')],
    els=[D(40, 1500, 220, w=480, h=460, bare=True, items=KETTLE),
         A('thermo', 900, 1490, 70, opt={'level': .7}, m=['bob'])])
