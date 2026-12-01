# H7 氣體定律與 pV = nRT｜格式：公式拆解（熱和氣體 → 氣體）
# 計算（Python 核對）：輪胎 V 不變；27 °C = 300 K，2.5 × 10⁵ Pa → 57 °C = 330 K
#   p₂ = 2.5 × 10⁵ × 330 ÷ 300 = 2.75 × 10⁵ Pa ✓；錯用 °C：2.5 × 10⁵ × 57 ÷ 27 = 5.28 × 10⁵ Pa ✗
# p–T 圖（示意）：p = 100 kPa × (θ + 273) ÷ 273 → θ = 100 °C 時 136.6 kPa；延長到 p = 0 喺 θ = −273 °C ✓
BG = ['linear-gradient(180deg,#FFE9D6 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#C2571A', '#2C4594', '#A3271F']
PT = dict(x=[-300, 100], y=[0, 150], xt=[-300, -200, -100, 0, 100], yt=[0, 50, 100, 150], xl='θ / °C', yl='p / kPa')
P100 = round(100 * 373 / 273, 1)

V = dict(slug='h07_gas_laws', title='氣體定律', src='熱和氣體', badge='DSE 物理', say_map={'pV = nRT': 'p V 等於 n R T'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='pV = nRT：輪胎曬完點解氣壓升？',
    cues=[{'id': 'a', 'text': '夏天車曬完太陽，點解輪胎氣壓會升？'},
          {'id': 'b', 'text': '今日拆解氣體定律。'},
          {'id': 'c', 'text': '公式、符號、快題，三步，一條片幫你睇明！'}],
    beats=[('a', [
        A('sun', 760, 340, 220, m=['spin'], to='c-0.15'),
        A('car', 120, 620, 520, to='c-0.15'),
        DYN('counter', 560, 960, 460, 110, {'from': 2.50, 'to': 2.75, 'dur': 3, 'dp': 2, 'unit': '× 10⁵ Pa'}, at='a@氣壓', to='c-0.15',
            style='font-family:HKBlack;font-size:70px;color:#E2483D;white-space:nowrap'),
        S('氣壓 ↑', 140, 980, 70, '#E2483D', '#fff', at='a@升', to='c-0.15', k='slam', r=-3),
        TEX(r'pV=nRT', 360, 1120, 80, at='b@氣體定律', to='c-0.15'),
        A('car', 760, 1100, 240, at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，公式。固定質量嘅氣體，壓強乘體積除溫度係常數，叫普適氣體定律。'},
        {'id': 'b', 'text': '再寫成 p V 等於 n R T，n 係摩爾數，R 係通用氣體常數，八點三一。'},
        {'id': 'c', 'text': 'p 對 T 嘅圖係直線，延長到壓強係零，就係絕對零度，負二百七十三度。'}],
  beats=[
   ('a', [TEX(r'\frac{p_1V_1}{T_1}=\frac{p_2V_2}{T_2}', 250, 370, 84, k='zoom'),
          S('固定質量氣體', 330, 590, 56, '#2B2140', '#FFD84D', at='a@固定質量'),
          TEX(r'pV=nRT', 330, 730, 96, at='b'),
          S('n：摩爾數', 120, 920, 54, '#4A6FD8', '#fff', at='b@摩爾數'), S('R = 8.31 J mol⁻¹ K⁻¹', 450, 920, 50, '#3FAE6B', '#fff', at='b@八點三一'),
          ]),
   ('c', [G(60, 340, 960, **PT, curves=[{'pts': [[0, 100], [100, P100]]}, {'pts': [[-273, 0], [0, 100]], 'dash': True, 'color': '#8E96A8'}], draw=1.4,
            pts=[{'x': -273, 'y': 0, 'label': '−273 °C', 'color': '#E2483D'}]),
          S('絕對零度 −273 °C ＝ 0 K', 160, 1090, 60, '#E2483D', '#fff', at='c@絕對零度', k='slam', r=-2)])],
  card=dict(hd='【氣體定律】', rows=[('普適定律：', 'pV ÷ T = 常數'), ('理想氣體：', 'pV = nRT（R = 8.31）'), ('絕對零度：', '<em>−273 °C = 0 K</em>')])),

 dict(file='symbols', tag='每個符號', short='符號', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，每個符號。p 用帕斯卡，V 用立方米，n 用摩爾，'},
        {'id': 'b', 'text': '最重要係 T 一定要用開爾文。攝氏度加二百七十三先代入，否則全部錯晒。'},
        {'id': 'c', 'text': '仲有，定律只適用於固定質量嘅氣體。'}],
  beats=[
   ('a', [BX('<div class="ln"><b style="color:#E2483D">p</b><span>壓強</span><span>Pa</span></div>', 100, 360, 880, style='font-size:54px;padding:6px 40px'),
          BX('<div class="ln"><b style="color:#4A6FD8">V</b><span>體積</span><span>m³</span></div>', 100, 490, 880, style='font-size:54px;padding:6px 40px', at='a@立方米'),
          BX('<div class="ln"><b style="color:#3FAE6B">n</b><span>摩爾數</span><span>mol</span></div>', 100, 620, 880, style='font-size:54px;padding:6px 40px', at='a@摩爾'),
          BX('<div class="ln"><b style="color:#C2571A">T</b><span>絕對溫度</span><span><em>K</em></span></div>', 100, 750, 880, style='font-size:54px;padding:6px 40px', at='b@開爾文'),
          S('T（K）＝ θ（°C）＋ 273', 190, 920, 62, '#E2483D', '#fff', at='b@二百七十三', k='slam', r=-2),
          S('只限固定質量氣體', 270, 1080, 60, '#2B2140', '#FFD84D', at='c@固定質量')])],
  card=dict(hd='【符號】', rows=[('p、V、n：', 'Pa、m³、mol'), ('T：', '一定用 <em>K</em>（°C + 273）'), ('適用：', '固定質量氣體')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，快題。輪胎體積不變，二十七度時氣壓二點五乘十嘅五次方帕斯卡，曬到五十七度。'},
        {'id': 'b', 'text': '先轉開爾文：三百同三百三十。'},
        {'id': 'c', 'text': '壓強同溫度成正比，p 二等於二點五乘十嘅五次方乘三百三十除三百，二點七五乘十嘅五次方帕斯卡。'},
        {'id': 'd', 'text': '如果直接用五十七除二十七，就錯咗。'}],
  beats=[
   ('a', [A('car', 60, 360, 360), S('V 不變', 480, 400, 54, '#4A6FD8', '#fff', at='a@體積不變'),
          S('27 °C → 57 °C', 480, 520, 54, '#C2571A', '#fff', at='a@五十七度'),
          TEX(r'T_1=300\ \mathrm{K},\ T_2=330\ \mathrm{K}', 120, 690, 60, at='b@開爾文'),
          TEX(r'p_2=2.5\times10^5\times\frac{330}{300}', 150, 850, 62, at='c@p 二'),
          TEX(r'=2.75\times10^5\ \mathrm{Pa}', 330, 1010, 66, fg='#A3271F', at='c@二點七五'),
          S('用 °C：57 ÷ 27 → 5.28 × 10⁵ ✗', 120, 1180, 54, '#8E96A8', '#fff', at='d@五十七除', r=-2)])],
  card=dict(hd='【快題】', rows=[('先轉 K：', '300 K、330 K'), ('p ∝ T：', 'p₂ = 2.5 × 10⁵ × 330 ÷ 300'), ('答案：', '<em>2.75 × 10⁵ Pa</em>'), ('錯法：', '用 °C 計 5.28 × 10⁵ ✗')])),
]

V['ending'] = dict(
    say=['一，p V 除 T 係常數，亦即係 p V 等於 n R T；', '二，溫度一定要用開爾文；', '三，絕對零度係負二百七十三度。'],
    rows=[('pV ÷ T = 常數；<em>pV = nRT</em>', 'R = 8.31 J mol⁻¹ K⁻¹'),
          ('T 一定用 <em>K</em>', 'θ（°C）+ 273'),
          ('絕對零度 <em>−273 °C</em>', 'p–T 圖延長到 p = 0')],
    els=[A('car', 40, 1520, 260, m=['bob']),
         TEX(r'pV=nRT', 620, 1510, 64)])
