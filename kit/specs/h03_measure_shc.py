# H3 量度比熱容｜格式：實驗 SBA（熱和氣體 → 溫度、熱和內能）
# 計算（Python 核對）：1.00 kg 鋁塊；12 V、4.0 A、300 s → E = IVt = 14 400 J ✓；ΔT = 15.0 °C
#   c = 14 400 ÷ (1.00 × 15.0) = 960 J kg⁻¹ °C⁻¹ ✓（參考值約 900 → 偏大：熱散失）
BG = ['linear-gradient(180deg,#FFE9D6 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#C2571A', '#2C4594', '#A3271F']

# 裝置（diagram 900×640）
INS = {'t': 'line', 'pts': [[300, 250], [700, 250], [700, 600], [300, 600]], 'close': True, 'fill': '#F4D58A', 'w': 5}
BLOCK = [{'t': 'line', 'pts': [[340, 290], [660, 290], [660, 570], [340, 570]], 'close': True, 'fill': '#C9C9D6', 'w': 6},
         {'t': 'text', 'x': 500, 'y': 540, 'text': '鋁塊 1.00 kg', 'fs': 34}]
HEATER = [{'t': 'line', 'pts': [[420, 140], [420, 480]], 'w': 34, 'color': '#E2483D'}, {'t': 'line', 'pts': [[420, 150], [420, 480]], 'w': 8, 'color': '#FFB3AA'}]
THERM = [{'t': 'line', 'pts': [[580, 60], [580, 470]], 'w': 22, 'color': '#FFFDF4'}, {'t': 'line', 'pts': [[580, 300], [580, 470]], 'w': 8, 'color': '#E2483D'},
         {'t': 'dot', 'c': [580, 470], 'r': 16, 'color': '#E2483D'}, {'t': 'text', 'x': 650, 'y': 90, 'text': '溫度計', 'fs': 32}]
# 串聯：電源 → A → 電熱器（兩條引線入鋁塊）→ 返電源；V 並聯喺兩條引線之間
WIRES = [{'t': 'line', 'pts': [[405, 140], [405, 80], [160, 80], [160, 330], [70, 330], [70, 30], [435, 30], [435, 140]], 'w': 6}]
CELL = [{'t': 'line', 'pts': [[130, 250], [190, 250]], 'w': 8}, {'t': 'line', 'pts': [[145, 270], [175, 270]], 'w': 14},
        {'t': 'line', 'pts': [[160, 240], [160, 245]], 'w': 1}, {'t': 'text', 'x': 110, 'y': 300, 'text': '電源', 'fs': 30, 'anchor': 'end'}]
VM = [{'t': 'line', 'pts': [[320, 30], [320, 80]], 'w': 5}, {'t': 'dot', 'c': [320, 55], 'r': 24, 'color': '#FFFDF4'}, {'t': 'text', 'x': 320, 'y': 66, 'text': 'V', 'fs': 30}]
AM = [{'t': 'dot', 'c': [160, 160], 'r': 32, 'color': '#FFFDF4'}, {'t': 'text', 'x': 160, 'y': 173, 'text': 'A', 'fs': 36}]
CIRC = WIRES + CELL + AM + VM
APP = [INS] + BLOCK + HEATER + THERM + CIRC
LOSS = [{'t': 'arrow', 'a': [700, 330], 'b': [840, 300], 'color': '#E2483D', 'w': 10}, {'t': 'arrow', 'a': [700, 480], 'b': [850, 500], 'color': '#E2483D', 'w': 10},
        {'t': 'arrow', 'a': [500, 250], 'b': [470, 170], 'color': '#E2483D', 'w': 10}, {'t': 'text', 'x': 800, 'y': 260, 'text': '熱散失', 'fs': 38, 'color': '#A3271F'}]

V = dict(slug='h03_measure_shc', title='量度比熱容', src='熱和氣體', badge='DSE 物理', say_map={'ΔT': 'delta T'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='SBA：點解計出嚟總係偏大？',
    cues=[{'id': 'a', 'text': 'SBA 量鋁嘅比熱容，點解你計出嚟個數總係偏大？'},
          {'id': 'b', 'text': '裝置、數據、誤差，'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=640, bare=True, items=APP, to='c-0.15'),
        S('c = 960 ？', 640, 380, 66, '#E2483D', '#fff', at='a@偏大', to='c-0.15', k='slam', r=4),
        S('裝置', 140, 1060, 56, '#C2571A', '#fff', at='b@裝置', to='c-0.15'), S('數據', 420, 1060, 56, '#2C4594', '#fff', at='b@數據', to='c-0.15'),
        S('誤差', 700, 1060, 56, '#A3271F', '#fff', at='b@誤差', to='c-0.15'),
        A('thermo', 880, 1040, 90, opt={'level': .5}, at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='setup', tag='裝置', short='裝置', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，裝置。鋁塊有兩個孔，一個放電熱器，一個放溫度計。'},
        {'id': 'b', 'text': '電熱器接住電流錶同伏特錶，用秒錶計時。'},
        {'id': 'c', 'text': '鋁塊外面包隔熱物料，減少熱散失。'}],
  beats=[
   ('a', [D(90, 380, 900, w=900, h=640, bare=True, items=BLOCK),
          D(90, 380, 900, w=900, h=640, bare=True, items=HEATER, at='a@電熱器'),
          D(90, 380, 900, w=900, h=640, bare=True, items=THERM, at='a@溫度計'),
          D(90, 380, 900, w=900, h=640, bare=True, items=CIRC, at='b@電流錶'),
          S('秒錶計時', 680, 1060, 54, '#2C4594', '#fff', at='b@秒錶'),
          D(90, 380, 900, w=900, h=640, bare=True, items=[INS] + BLOCK + HEATER + THERM, at='c@隔熱'),
          S('隔熱物料', 140, 1060, 58, '#C2571A', '#fff', at='c@隔熱', k='slam', r=-2)])],
  card=dict(hd='【裝置】', rows=[('鋁塊：', '電熱器 ＋ 溫度計'), ('量度：', '電流錶、伏特錶、秒錶'), ('減少熱散失：', '隔熱物料包住')])),

 dict(file='data', tag='步驟與數據', short='數據', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，步驟與數據。記錄初溫，開電熱器五分鐘，熄咗之後記錄最高溫度。'},
        {'id': 'b', 'text': '電熱器俾出嘅能量等於 I V t，十二乘四乘三百，一萬四千四百焦耳。'},
        {'id': 'c', 'text': '溫度升咗十五度，所以比熱容等於一萬四千四百除一乘十五，九百六十焦耳每千克每度。'}],
  beats=[
   ('a', [BX('<div class="ln" style="font-family:HKBlack"><span>量</span><span>數值</span></div>'
             '<div class="ln"><span>V</span><span>12 V</span></div><div class="ln"><span>I</span><span>4.0 A</span></div>'
             '<div class="ln"><span>t</span><span>300 s</span></div><div class="ln" style="border:0"><span>ΔT</span><span>15.0 °C</span></div>', 140, 360, 800, style='font-size:52px'),
          TEX(r'E=IVt=12\times4\times300=14\,400\ \mathrm{J}', 50, 900, 56, at='b@I V t'),
          TEX(r'c=\frac{E}{m\Delta T}=\frac{14\,400}{1.00\times15.0}=960', 70, 1060, 56, fg='#2C4594', at='c@比熱容'),
          S('J kg⁻¹ °C⁻¹', 680, 1220, 46, '#2C4594', '#fff', at='c@九百六十')])],
  card=dict(hd='【數據】', rows=[('能量：', 'E = IVt = 14 400 J'), ('公式：', 'c = E ÷ (mΔT)'), ('結果：', '<em>960</em> J kg⁻¹ °C⁻¹')])),

 dict(file='error', tag='誤差與改善', short='誤差', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，誤差與改善。參考值大約九百，點解偏大？'},
        {'id': 'b', 'text': '因為有熱散失去周圍，鋁塊實際吸收嘅能量少過 I V t，計出嚟嘅 c 就偏大。'},
        {'id': 'c', 'text': '改善方法：包多啲隔熱物料；孔入面加幾滴油，令接觸更好；熄電熱器後等溫度升到最高先記錄。'}],
  beats=[
   ('a', [S('960 ＞ 900', 340, 360, 76, '#E2483D', '#fff', k='slam', r=-2),
          D(90, 470, 900, w=900, h=640, bare=True, items=BLOCK + HEATER + THERM + LOSS, at='b@熱散失', to='c'),
          S('實際吸收 ＜ IVt → c 偏大', 150, 1150, 56, '#A3271F', '#fff', at='b@偏大', k='slam', to='c'),
          BX('<div class="ln"><span>✓ 包多啲隔熱物料</span></div><div class="ln"><span>✓ 孔加幾滴油：改善熱接觸</span></div>'
             '<div class="ln" style="border:0"><span>✓ 等溫度升到最高先記錄</span></div>', 100, 520, 880, style='font-size:52px', at='c@改善')])],
  card=dict(hd='【誤差與改善】', rows=[('誤差：', '熱散失 → <em>c 偏大</em>'), ('改善 1：', '加隔熱物料'), ('改善 2：', '孔加油，改善熱接觸'),
                                     ('改善 3：', '記錄最高溫度')])),
]

V['ending'] = dict(
    say=['一，能量用 I V t 計；', '二，c 等於 E 除 m ΔT；', '三，熱散失令 c 偏大，要做好隔熱。'],
    rows=[('能量 E = <em>IVt</em>', '12 × 4.0 × 300 = 14 400 J'),
          ('c = <em>E ÷ mΔT</em>', '結果 960 J kg⁻¹ °C⁻¹'),
          ('熱散失 → <em>c 偏大</em>', '隔熱、加油、記錄最高溫度')],
    els=[D(40, 1490, 300, w=900, h=640, bare=True, items=[INS] + BLOCK + HEATER + THERM),
         A('thermo', 900, 1490, 70, opt={'level': .5}, m=['bob'])])
