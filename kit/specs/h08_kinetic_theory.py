# H8 分子運動論｜格式：概念三幕（熱和氣體 → 氣體分子運動論）
# 計算（Python 核對）：N₂：m = 0.028 ÷ 6.02 × 10²³ = 4.65 × 10⁻²⁶ kg
#   300 K 平均 KE = 3RT ÷ 2N_A = 3 × 8.31 × 300 ÷ (2 × 6.02 × 10²³) = 6.21 × 10⁻²¹ J ✓
#   c_rms = √(3RT ÷ (N_A m)) = 516.8 ≈ 517 m s⁻¹ ✓；600 K：c_rms = 731 m s⁻¹（= 517 × √2）✓
BG = ['linear-gradient(180deg,#FFE9D6 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#C2571A', '#2C4594', '#A3271F']
HIT = [{'t': 'line', 'pts': [[700, 20], [740, 20], [740, 380], [700, 380]], 'close': True, 'fill': '#8E96A8', 'w': 5},
       {'t': 'dot', 'c': [660, 200], 'r': 28, 'color': '#4A8BD8'},
       {'t': 'arrow', 'a': [300, 140], 'b': [610, 140], 'color': '#E2483D', 'w': 12, 'label': '+mu', 'lp': [0, -36], 'fs': 40},
       {'t': 'arrow', 'a': [610, 270], 'b': [300, 270], 'color': '#4A6FD8', 'w': 12, 'label': '−mu', 'lp': [0, 56], 'fs': 40},
       {'t': 'text', 'x': 170, 'y': 215, 'text': 'Δp = 2mu', 'fs': 44, 'color': '#2B2140'}]

V = dict(slug='h08_kinetic_theory', title='分子運動論', src='熱和氣體', badge='DSE 物理',
         say_map={'r.m.s.': 'R M S', 'N_A': 'N A'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='冇人推，點解有壓強？',
    cues=[{'id': 'a', 'text': '氣體入面根本冇人推，點解會有壓強？'},
          {'id': 'b', 'text': '答案係分子亂撞！'},
          {'id': 'c', 'text': '三幕，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('particles', 190, 360, 700, 700, {'w': 700, 'h': 700, 'n': 26, 'speed': 260, 'seed': 9}, to='c-0.15'),
        TX('？', 900, 360, 150, at='a@壓強', to='b', m=['sway']),
        S('分子亂撞！', 330, 1090, 80, '#E2483D', '#fff', at='b@亂撞', to='c-0.15', k='slam', r=-3),
        A('coin', 860, 1080, 180, opt={'text': 'p', 'color': '#4A8BD8', 'glow': '#9DB6FF'}, at='c', keep=True, m=['float']),
    ])])

V['acts'] = [
 dict(file='pressure', tag='壓強點嚟', short='壓強', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一幕，分子點樣產生壓強。分子運動論假設：氣體分子不停隨機運動，同容器壁作彈性碰撞，'},
        {'id': 'b', 'text': '分子本身體積可以忽略，除咗碰撞之外，分子之間冇作用力。'},
        {'id': 'c', 'text': '每粒分子撞牆，動量改變，牆就受力；大量分子撞，平均力除面積就係壓強。'}],
  beats=[
   ('a', [DYN('particles', 240, 350, 600, 560, {'w': 600, 'h': 560, 'n': 20, 'speed': 220, 'seed': 21}),
          S('隨機運動', 40, 960, 46, '#4A6FD8', '#fff', at='a@隨機'), S('彈性碰撞', 370, 960, 46, '#E2483D', '#fff', at='a@彈性碰撞'),
          S('體積可忽略', 700, 960, 46, '#3FAE6B', '#fff', at='b@體積'), S('碰撞以外冇作用力', 260, 1090, 52, '#2B2140', '#FFD84D', at='b@冇作用力')]),
   ('c', [D(90, 380, 900, w=900, h=400, bare=True, items=HIT),
          S('動量改變 → 牆受力', 200, 860, 62, '#E2483D', '#fff', at='c@動量改變', k='slam', r=-2),
          TEX(r'p=\frac{F}{A}', 390, 1010, 84, at='c@壓強')])],
  card=dict(hd='【分子運動論假設】', rows=[('運動：', '不停隨機運動'), ('碰撞：', '同器壁<em>彈性碰撞</em>'), ('分子：', '體積可忽略；碰撞以外冇作用力'),
                                         ('壓強：', '撞壁動量改變 → 平均力 ÷ 面積')])),

 dict(file='formula', tag='pV＝⅓Nmc²', short='公式', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二幕，公式。由呢啲假設推導出：p V 等於三分一 N m c 二次方平均值。'},
        {'id': 'b', 'text': 'N 係分子數目，m 係每粒分子質量，c 二次方平均值叫方均速率。'},
        {'id': 'c', 'text': '開方之後，就係方均根速率，r.m.s. speed。'}],
  beats=[
   ('a', [TEX(r'pV=\tfrac{1}{3}Nm\overline{c^2}', 200, 400, 110, k='zoom'),
          S('N：分子數目', 100, 700, 56, '#4A6FD8', '#fff', at='b@分子數目'), S('m：一粒分子質量', 520, 700, 56, '#3FAE6B', '#fff', at='b@每粒'),
          S('c² 平均：方均速率', 260, 840, 60, '#E2483D', '#fff', at='b@方均速率', k='slam', r=-2),
          TEX(r'c_{\mathrm{rms}}=\sqrt{\overline{c^2}}', 290, 1010, 80, fg='#2C4594', at='c@開方')])],
  card=dict(hd='【公式】', rows=[('分子運動論：', 'pV = ⅓Nm⟨c²⟩'), ('N、m：', '分子數目、一粒分子質量'), ('⟨c²⟩：', '方均速率；c<sub>rms</sub> = √⟨c²⟩')])),

 dict(file='temperature', tag='溫度＝平均動能', short='動能', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三幕，溫度等於平均動能。同 p V 等於 n R T 一比，就得出分子平均動能等於三 R T 除二 N A，同絕對溫度成正比。'},
        {'id': 'b', 'text': '三百開爾文嘅氮分子，平均動能大約六點二一乘十嘅負二十一次方焦耳，方均根速率大約每秒五百一十七米。'},
        {'id': 'c', 'text': '溫度加倍，平均動能加倍，但速率只係乘開方二。'}],
  beats=[
   ('a', [TEX(r'\tfrac{1}{2}m\overline{c^2}=\frac{3RT}{2N_A}', 190, 380, 90, k='zoom'),
          S('KE ∝ T（K）', 380, 620, 62, '#E2483D', '#fff', at='a@成正比', k='slam', r=-2, to='b'),
          TEX(r'\overline{KE}\approx6.21\times10^{-21}\ \mathrm{J}', 120, 620, 62, at='b@六點二一'),
          TEX(r'c_{\mathrm{rms}}\approx517\ \mathrm{m\,s^{-1}}', 230, 780, 66, fg='#2C4594', at='b@五百一十七', to='c'),
          DYN('particles', 60, 760, 460, 340, {'w': 460, 'h': 340, 'n': 12, 'speed': 120, 'seed': 31}, at='c'),
          DYN('particles', 560, 760, 460, 340, {'w': 460, 'h': 340, 'n': 12, 'speed': 170, 'seed': 31, 'color': '#E2483D'}, at='c'),
          S('300 K', 220, 1120, 48, '#4A8BD8', '#fff', at='c'), S('600 K', 720, 1120, 48, '#E2483D', '#fff', at='c'),
          S('T 加倍：KE × 2，速率 × √2', 190, 1225, 52, '#2B2140', '#FFD84D', at='c@加倍', k='slam')])],
  card=dict(hd='【溫度與動能】', rows=[('平均 KE：', '= 3RT ÷ 2N<sub>A</sub>'), ('關係：', 'KE ∝ T（K）'), ('300 K 氮：', '6.21 × 10⁻²¹ J；c<sub>rms</sub> ≈ 517 m s⁻¹'),
                                      ('T 加倍：', 'KE × 2，c<sub>rms</sub> × √2')])),
]

V['ending'] = dict(
    say=['一，壓強來自分子撞壁嘅動量改變；', '二，p V 等於三分一 N m c 二次方平均值；', '三，平均動能同絕對溫度成正比。'],
    rows=[('壓強：<em>撞壁動量改變</em>', '隨機運動、彈性碰撞'),
          ('pV = <em>⅓Nm⟨c²⟩</em>', 'c<sub>rms</sub> = √⟨c²⟩'),
          ('平均 KE = <em>3RT ÷ 2N<sub>A</sub></em>', 'KE ∝ T；T 加倍 → c<sub>rms</sub> × √2')],
    els=[DYN('particles', 40, 1490, 260, 220, {'w': 260, 'h': 220, 'n': 8, 'speed': 120, 'r': 10}),
         A('coin', 860, 1500, 160, opt={'text': 'p', 'color': '#4A8BD8', 'glow': '#9DB6FF'}, m=['float'])])
