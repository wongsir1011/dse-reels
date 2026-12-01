# W6 駐波｜格式：概念三幕（波動 → 波的本質）
# 計算（Python 核對）：L = 1.2 m，v = 48 m s⁻¹；基音 λ = 2L = 2.4 m ✓，f₁ = 48 ÷ 2.4 = 20 Hz ✓；第二諧音 λ = 1.2 m，f₂ = 40 Hz
# 相鄰波節距離 = λ ÷ 2
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
SW = {'w': 960, 'h': 400, 'A': 70, 'loops': 3, 'f': 0.5}
TBL = lambda rows: ''.join(f'<div class="ln"{" style=border:0" if i == len(rows) - 1 else ""}><span>{a}</span><span>{b}</span><span>{c}</span></div>' for i, (a, b, c) in enumerate(rows))

V = dict(slug='w06_standing', title='駐波', src='波動', badge='DSE 物理', say_map={'λ': 'lambda'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='結他弦點解有啲點唔郁？',
    cues=[{'id': 'a', 'text': '結他弦振動，點解有啲位置完全唔郁？'},
          {'id': 'b', 'text': '呢個就係駐波。'},
          {'id': 'c', 'text': '三幕，一條片幫你睇明！'}],
    beats=[('a', [
        DYN('standing', 60, 420, 960, 400, SW, to='c-0.15'),
        S('唔郁？', 420, 880, 70, '#E2483D', '#fff', at='a@完全唔郁', to='c-0.15', k='slam', r=-3),
        S('駐波 stationary wave', 200, 1030, 62, '#2B2140', '#FFD84D', at='b@駐波', to='c-0.15', k='slam'),
    ])])

V['acts'] = [
 dict(file='form', tag='點樣形成', short='形成', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一幕，點樣形成。駐波，stationary wave，由兩列振幅、頻率相同，但方向相反嘅行波疊加而成。'},
        {'id': 'b', 'text': '結他弦上面，波去到兩端反射番轉頭，就同原本嘅波疊加，形成駐波。'}],
  beats=[
   ('a', [DYN('standing', 60, 400, 960, 400, dict(SW, parts=True, ghost=False)),
          S('→ 行波', 120, 860, 56, '#E2483D', '#fff', at='a@方向相反'), S('← 行波', 420, 860, 56, '#3FAE6B', '#fff', at='a@方向相反+0.3'),
          S('＝ 駐波', 720, 860, 56, '#4A6FD8', '#fff', at='a@疊加', k='slam'),
          S('入射波 ＋ 反射波', 280, 1020, 66, '#2B2140', '#FFD84D', at='b@反射', k='slam', r=-2)])],
  card=dict(hd='【形成】', rows=[('兩列波：', '振幅、頻率相同，<em>方向相反</em>'), ('結他弦：', '入射波 ＋ 反射波'), ('例子：', '弦樂器、管樂器')])),

 dict(file='nodes', tag='波節與波腹', short='波節', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二幕，完全唔郁嘅點叫波節，node；振幅最大嘅點叫波腹，antinode。'},
        {'id': 'b', 'text': '相鄰兩個波節之間嘅距離，係半個波長。'},
        {'id': 'c', 'text': '一點二米長、兩端固定嘅弦，基音時中間得一個波腹，波長係二點四米；波速四十八米每秒，頻率就係二十赫茲。'}],
  beats=[
   ('a', [DYN('standing', 60, 400, 960, 400, dict(SW, labels=True)),
          S('N：波節（唔郁）', 90, 880, 54, '#2B2140', '#FFD84D', at='a@node'), S('A：波腹（最大）', 560, 880, 54, '#E2483D', '#fff', at='a@antinode'),
          S('相鄰 N 距離 ＝ λ ÷ 2', 230, 1020, 62, '#5B3FA8', '#fff', at='b@半個波長', k='slam', r=-2, to='c')]),
   ('c', [DYN('standing', 60, 380, 960, 400, dict(SW, loops=1, labels=True)),
          S('L = 1.2 m', 400, 840, 56, '#2B2140', '#FFD84D', at='c@一點二'),
          TEX(r'L=\frac{\lambda}{2}\Rightarrow\lambda=2.4\ \mathrm{m}', 170, 960, 64, at='c@二點四'),
          TEX(r'f=\frac{v}{\lambda}=\frac{48}{2.4}=20\ \mathrm{Hz}', 200, 1110, 64, fg='#5B3FA8', at='c@二十赫茲')])],
  card=dict(hd='【波節與波腹】', rows=[('波節 N：', '唔郁'), ('波腹 A：', '振幅最大'), ('相鄰 N：', '距離 <em>λ ÷ 2</em>'), ('呢題：', 'λ = 2.4 m，f = 20 Hz')])),

 dict(file='compare', tag='駐波 vs 行波', short='比較', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三幕，駐波同行波有三個分別：駐波冇淨能量傳遞；'},
        {'id': 'b', 'text': '各點振幅唔同，由零到最大；相鄰兩個波節之間嘅點，全部同相，過咗波節就反相。'},
        {'id': 'c', 'text': '行波就相反：傳遞能量，各點振幅一樣，相位逐點唔同。'}],
  beats=[
   ('a', [BX('<div class="ln" style="font-family:HKBlack"><span></span><span style="color:#4A6FD8">駐波</span><span style="color:#E2483D">行波</span></div>'
             + TBL([('能量', '冇淨傳遞', '傳遞'), ('振幅', '0 至最大', '一樣'), ('相位', '節間同相', '逐點唔同')]), 60, 360, 960, style='font-size:54px'),
          DYN('standing', 60, 820, 960, 360, dict(SW, h=360, labels=True), at='b'),
          S('節間同相，過節反相', 250, 1200, 54, '#5B3FA8', '#fff', at='b@同相')])],
  card=dict(hd='【駐波 vs 行波】', rows=[('能量：', '駐波<em>冇淨傳遞</em>'), ('振幅：', '駐波逐點唔同（0 至最大）'), ('相位：', '相鄰波節之間同相'),
                                      ('行波：', '傳能量、振幅一樣')])),
]

V['ending'] = dict(
    say=['一，駐波由兩列方向相反嘅相同波疊加；', '二，相鄰波節相距半個波長；', '三，駐波冇淨能量傳遞。'],
    rows=[('兩列<em>方向相反</em>嘅相同波疊加', '入射波 ＋ 反射波'),
          ('相鄰波節 ＝ <em>λ ÷ 2</em>', '1.2 m 弦基音：λ = 2.4 m，f = 20 Hz'),
          ('駐波<em>冇淨能量傳遞</em>', '振幅逐點唔同；節間同相')],
    els=[DYN('standing', 40, 1500, 440, 180, dict(SW, ghost=False))])
