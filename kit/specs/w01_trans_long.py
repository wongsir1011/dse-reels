# W1 橫波與縱波｜格式：比較對決（波動 → 波的本質）
# 冇計算；要點：橫波振動 ⊥ 傳播；縱波振動 ∥ 傳播；波傳遞能量，粒子只喺原位振動
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
TW = {'w': 960, 'h': 360, 'n': 22, 'A': 90, 'lambda': 360, 'f': 0.45, 'mark': 6}
LW = {'w': 960, 'h': 300, 'kind': 'long', 'n': 30, 'A': 22, 'lambda': 300, 'f': 0.45, 'mark': 9}
TBL = lambda rows: ''.join(f'<div class="ln"{" style=border:0" if i == len(rows) - 1 else ""}><span>{a}</span><span>{b}</span><span>{c}</span></div>' for i, (a, b, c) in enumerate(rows))

V = dict(slug='w01_trans_long', title='橫波與縱波', src='波動', badge='DSE 物理', say_map={})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='同一條彈簧，兩種波',
    cues=[{'id': 'a', 'text': '同一條彈簧，上下搖同前後推，'},
          {'id': 'b', 'text': '出嚟嘅波有咩唔同？'},
          {'id': 'c', 'text': '橫波對決縱波，三步，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('pwave', 60, 360, 960, 360, dict(TW, arrow=False), to='c-0.15'),
        S('上下搖', 120, 740, 56, '#1F6FA8', '#fff', at='a@上下', to='c-0.15', r=-3),
        DYN('pwave', 60, 830, 960, 300, dict(LW, arrow=False), at='a@前後', to='c-0.15'),
        S('前後推', 660, 1130, 56, '#5B3FA8', '#fff', at='a@前後', to='c-0.15', r=3),
        TX('VS', 430, 1100, 120, '#E2483D', at='c@對決', to='c-0.15', k='slam'),
    ])])

V['acts'] = [
 dict(file='transverse', tag='橫波', short='橫波', label='第一回合', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一回合，橫波，transverse wave。粒子振動方向同波嘅傳播方向互相垂直。'},
        {'id': 'b', 'text': '最高點叫波峰，最低點叫波谷。光同所有電磁波、水面波，都係橫波。'},
        {'id': 'c', 'text': '留意紅色呢粒粒子，佢只係喺原位上下郁，冇跟住波向右走。'}],
  beats=[
   ('a', [DYN('pwave', 60, 380, 960, 360, TW, to='b@波峰'),
          S('振動 ⊥ 傳播', 300, 800, 72, '#1F6FA8', '#fff', at='a@垂直', k='slam', r=-2, to='b'),
          DYN('pwave', 60, 380, 960, 360, dict(TW, labels=True, arrow=False), at='b@波峰', to='c'),
          S('光、電磁波、水面波', 210, 800, 60, '#2B2140', '#FFD84D', at='b@光', k='slam', to='c'),
          S('粒子只喺原位上下郁', 200, 800, 64, '#E2483D', '#fff', at='c@原位', k='slam', r=2)])],
  card=dict(hd='【橫波】', rows=[('振動：', '<em>⊥</em> 傳播方向'), ('特徵：', '波峰、波谷'), ('例子：', '光、電磁波、水面波')])),

 dict(file='longitudinal', tag='縱波', short='縱波', label='第二回合', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二回合，縱波，longitudinal wave。粒子振動方向同傳播方向互相平行，'},
        {'id': 'b', 'text': '形成密部同疏部，compression 同 rarefaction。'},
        {'id': 'c', 'text': '聲波就係縱波，所以聲音要靠介質傳播，喺真空傳唔到。'}],
  beats=[
   ('a', [DYN('pwave', 60, 400, 960, 300, LW, to='b@密部'),
          S('振動 ∥ 傳播', 300, 780, 72, '#5B3FA8', '#fff', at='a@平行', k='slam', r=-2, to='b'),
          DYN('pwave', 60, 400, 960, 300, dict(LW, labels=True, arrow=False), at='b@密部'),
          S('密部 compression', 120, 760, 52, '#E2483D', '#fff', at='b@compression'), S('疏部 rarefaction', 460, 860, 52, '#2C4594', '#fff', at='b@rarefaction'),
          S('聲波 ＝ 縱波', 330, 990, 66, '#2B2140', '#FFD84D', at='c@聲波', k='slam'),
          S('真空傳唔到', 360, 1130, 60, '#E2483D', '#fff', at='c@真空', k='slam', r=2)])],
  card=dict(hd='【縱波】', rows=[('振動：', '<em>∥</em> 傳播方向'), ('特徵：', '密部、疏部'), ('例子：', '聲波（真空傳唔到）')])),

 dict(file='duel', tag='對決表', short='對決', label='第三回合', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三回合，對決表。記住共通點：兩種波都係傳遞能量，粒子唔會跟住波走。'},
        {'id': 'b', 'text': '最常見陷阱：以為聲波係橫波。'}],
  beats=[
   ('a', [BX('<div class="ln" style="font-family:HKBlack"><span></span><span style="color:#1F6FA8">橫波</span><span style="color:#5B3FA8">縱波</span></div>'
             + TBL([('振動', '⊥ 傳播', '∥ 傳播'), ('特徵', '峰、谷', '密、疏'), ('例子', '光、水面波', '聲波'), ('真空', '電磁波得', '聲波唔得')]), 60, 360, 960, style='font-size:52px'),
          S('傳遞能量，粒子唔跟住走', 140, 930, 62, '#3FAE6B', '#fff', at='a@傳遞能量', k='slam', r=-2),
          S('聲波係橫波？✗', 270, 1090, 66, '#E2483D', '#fff', at='b@聲波', k='slam', r=2)])],
  card=dict(hd='【對決表】', rows=[('橫波：', '振動 ⊥ 傳播'), ('縱波：', '振動 ∥ 傳播'), ('共通：', '傳遞<em>能量</em>，粒子唔跟住走'),
                                 ('陷阱：', '聲波係<em>縱波</em>')])),
]

V['ending'] = dict(
    say=['一，橫波振動垂直傳播方向；', '二，縱波振動平行傳播方向，有密部疏部；', '三，波傳遞能量，粒子唔跟住走。'],
    rows=[('橫波：<em>振動 ⊥ 傳播</em>', '波峰、波谷；光、水面波'),
          ('縱波：<em>振動 ∥ 傳播</em>', '密部、疏部；聲波'),
          ('波傳遞<em>能量</em>', '粒子只喺原位振動')],
    els=[DYN('pwave', 40, 1500, 420, 160, dict(TW, w=960, h=360, arrow=False)),
         DYN('pwave', 600, 1510, 420, 140, dict(LW, arrow=False))])
