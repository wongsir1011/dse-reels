# F15 彈性與非彈性碰撞｜格式：比較對決（力和運動 → 動量）
# 計算（Python 核對）：
#   彈性：1 kg × 3 m s⁻¹ 撞靜止 1 kg → 交換速度 0、3 m s⁻¹；p 前後 = 3 ✓；KE 前後 = ½(1)(3²) = 4.5 J ✓
#   完全非彈性：2 kg × 3 m s⁻¹ 撞靜止 1 kg 黐埋 → v = 6 ÷ 3 = 2 m s⁻¹ ✓；KE 9 J → ½(3)(2²) = 6 J，損失 3 J ✓
# 動畫：DYN collide 按以上速度郁（比例 90 px 每 m）
BG = ['linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#2B7A4B', '#2C4594', '#A3271F']
EL = {'w': 960, 'h': 360, 'm1': 1, 'm2': 1, 'u1': 3, 'v1': 0, 'v2': 3, 'tc': 1.6, 'loop': 0.8, 'scale': 60, 'xc': 0.42}
IN = {'w': 960, 'h': 360, 'm1': 2, 'm2': 1, 'u1': 3, 'v1': 2, 'v2': 2, 'loop': 0.8, 'kind': 'cart', 'stick': True, 'scale': 50, 'xc': 0.5, 'tc': 1.2}
TBL = lambda rows: ''.join(f'<div class="ln"{" style=border:0" if i == len(rows) - 1 else ""}><span>{a}</span><span>{b}</span><span>{c}</span></div>' for i, (a, b, c) in enumerate(rows))

V = dict(slug='f15_collisions', title='彈性與非彈性碰撞', src='力和運動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='動量一定守恆，動能呢？',
    cues=[{'id': 'a', 'text': '桌球撞桌球，'},
          {'id': 'b', 'text': '同兩架車撞埋一齊，有咩唔同？'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('collide', 60, 380, 960, 360, dict(EL, loop=5), to='c-0.15'),
        DYN('collide', 60, 760, 960, 360, dict(IN, loop=5), at='b', to='c-0.15'),
        TX('？', 840, 1100, 150, at='b@唔同', to='c-0.15', m=['sway']),
        A('coin', 760, 1080, 200, opt={'text': 'p', 'color': '#4A6FD8', 'glow': '#9DB6FF'}, at='c', keep=True, m=['float']),
    ])])

V['acts'] = [
 dict(file='elastic', tag='彈性碰撞', short='彈性', label='第一回合', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一回合，彈性碰撞。彈性碰撞，elastic collision，動量守恆，動能都守恆。'},
        {'id': 'b', 'text': '一千克波以三米每秒，撞一個靜止、同樣一千克嘅波，'},
        {'id': 'c', 'text': '撞完速度交換：第一個停低，第二個以三米每秒飛出。'},
        {'id': 'd', 'text': '動量前後都係三，動能前後都係四點五焦耳。'}],
  beats=[
   ('a', [S('動量守恆 ✓', 120, 380, 62, '#3FAE6B', '#fff', at='a@動量守恆', k='slam', r=-2),
          S('動能守恆 ✓', 560, 380, 62, '#3FAE6B', '#fff', at='a@動能', k='slam', r=2),
          DYN('collide', 60, 540, 960, 360, EL, at='b'),
          S('交換速度', 360, 930, 66, '#2B2140', '#FFD84D', at='c@交換', k='slam', r=-2),
          BX('<div class="ln" style="font-family:HKBlack"><span></span><span>碰撞前</span><span>碰撞後</span></div>'
             + TBL([('p', '3', '3'), ('KE', '4.5 J', '4.5 J')]), 140, 1060, 800, style='font-size:46px;padding:10px 40px', at='d')])],
  card=dict(hd='【彈性碰撞】', rows=[('動量：', '守恆 ✓'), ('動能：', '<em>守恆</em> ✓'), ('等質量：', '交換速度（3 → 0、0 → 3）')])),

 dict(file='inelastic', tag='非彈性碰撞', short='非彈性', label='第二回合', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二回合，非彈性碰撞。動量一樣守恆，但動能唔守恆。'},
        {'id': 'b', 'text': '二千克車以三米每秒，撞一架靜止嘅一千克車，撞完黐埋。'},
        {'id': 'c', 'text': '動量守恆：六除三，一齊以二米每秒行。'},
        {'id': 'd', 'text': '動能由九焦耳跌到六焦耳，三焦耳變咗熱同聲。黐埋一齊嘅，叫完全非彈性碰撞，動能損失最多。'}],
  beats=[
   ('a', [S('動量守恆 ✓', 120, 380, 62, '#3FAE6B', '#fff', at='a@動量', k='slam', r=-2),
          S('動能守恆 ✗', 560, 380, 62, '#E2483D', '#fff', at='a@動能', k='slam', r=2),
          DYN('collide', 60, 520, 960, 360, IN, at='b'),
          TEX(r'(2)(3)+0=(2+1)v', 230, 900, 64, at='c@動量守恆', to='d'),
          TEX(r'v=2\ \mathrm{m\,s^{-1}}', 330, 1060, 76, fg='#2C4594', at='c@二米', to='d'),
          TEX(r'KE:\ 9\ \mathrm{J}\ \to\ 6\ \mathrm{J}', 250, 900, 70, at='d'),
          S('損失 3 J → 熱同聲', 230, 1060, 62, '#E2483D', '#fff', at='d@三焦耳', k='slam', r=-2),
          S('黐埋 ＝ 完全非彈性', 260, 1190, 58, '#2B2140', '#FFD84D', at='d@完全')])],
  card=dict(hd='【非彈性碰撞】', rows=[('動量：', '守恆 ✓（v = 2 m s⁻¹）'), ('動能：', '<em>唔守恆</em> ✗（9 J → 6 J）'),
                                      ('黐埋：', '完全非彈性，動能損失最多')])),

 dict(file='duel', tag='對決表', short='對決', label='第三回合', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三回合，對決表。記住：只要冇外力，動量一定守恆，分別只係動能。'},
        {'id': 'b', 'text': '判斷係咪彈性，就計前後總動能。'},
        {'id': 'c', 'text': '陷阱：動能唔守恆，唔代表能量唔守恆，總能量一樣守恆。'}],
  beats=[
   ('a', [BX('<div class="ln" style="font-family:HKBlack"><span></span><span style="color:#2B7A4B">彈性</span><span style="color:#2C4594">非彈性</span></div>'
             + TBL([('動量', '✓', '✓'), ('動能', '✓', '✗'), ('總能量', '✓', '✓')]), 100, 360, 880, style='font-size:58px'),
          S('冇外力 → 動量一定守恆', 150, 830, 60, '#3FAE6B', '#fff', at='a@冇外力', k='slam', r=-2),
          S('判斷：計前後總 KE', 220, 980, 62, '#2C4594', '#fff', at='b@總動能', k='slam', r=2),
          S('KE 唔守恆 ≠ 能量唔守恆', 130, 1140, 60, '#E2483D', '#fff', at='c@唔代表', k='slam', r=-2)])],
  card=dict(hd='【對決表】', rows=[('動量：', '兩種<em>都守恆</em>'), ('動能：', '彈性守恆；非彈性唔守恆'),
                                 ('判斷：', '計前後總 KE'), ('總能量：', '永遠守恆')])),
]

V['ending'] = dict(
    say=['一，碰撞冇外力，動量一定守恆；', '二，彈性碰撞動能守恆；', '三，非彈性碰撞動能減少，但總能量守恆。'],
    rows=[('冇外力：<em>動量守恆</em>', '彈性、非彈性都係'),
          ('彈性：<em>KE 守恆</em>', '等質量：交換速度'),
          ('非彈性：<em>KE 減少</em>', '黐埋：9 J → 6 J；總能量仍守恆')],
    els=[A('coin', 60, 1520, 180, opt={'text': 'p', 'color': '#4A6FD8', 'glow': '#9DB6FF'}, m=['float']),
         A('ball', 820, 1540, 140, m=['jump'])])
