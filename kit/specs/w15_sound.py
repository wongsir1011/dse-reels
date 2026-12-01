# W15 音調、響度、分貝與超聲波｜格式：比較對決（波動 → 聲音）
# 計算（Python 核對）：聲納：海水聲速 1500 m s⁻¹，回聲 0.40 s → 深度 = 1500 × 0.40 ÷ 2 = 300 m ✓
# 課程：可聽範圍約 20 Hz – 20 kHz；超聲波 > 20 kHz；聲強級用 dB（必修只作定性，唔計 10 log）
# 示波器：原本 λ 300 px、A 60；音調高 λ 150（f × 2）；響度大 A 110
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
SCR = [{'t': 'line', 'pts': [[6, 6], [894, 6], [894, 274], [6, 274]], 'close': True, 'fill': '#1F2B2A', 'w': 6, 'color': '#2B2140'}] + \
      [{'t': 'line', 'pts': [[x, 12], [x, 268]], 'w': 2, 'color': '#3C5552'} for x in range(100, 900, 100)] + \
      [{'t': 'line', 'pts': [[12, y], [888, y]], 'w': 2, 'color': '#3C5552'} for y in (70, 140, 210)]
def scope(y, A=60, lam=300, f=0.5, **kw):
    return [D(90, y, 900, w=900, h=280, bare=True, items=SCR, **kw),
            DYN('wave', 100, y + 10, 880, 260, {'w': 880, 'h': 260, 'A': A, 'lambda': lam, 'f': f, 'color': '#5CFF9D'}, **kw)]
DBX = lambda db: 60 + 6.5 * db
DBAR = [{'t': 'line', 'pts': [[DBX(0), 300], [DBX(60), 300]], 'w': 40, 'color': '#3FAE6B'},
        {'t': 'line', 'pts': [[DBX(60), 300], [DBX(85), 300]], 'w': 40, 'color': '#F2C23D'},
        {'t': 'line', 'pts': [[DBX(85), 300], [DBX(120), 300]], 'w': 40, 'color': '#E2483D'},
        {'t': 'text', 'x': DBX(0), 'y': 370, 'text': '0', 'fs': 34}, {'t': 'text', 'x': DBX(120), 'y': 370, 'text': '120 dB', 'fs': 34}]
TICK = lambda db, t, up: [{'t': 'line', 'pts': [[DBX(db), 260], [DBX(db), 340]], 'w': 6, 'color': '#2B2140'},
                          {'t': 'text', 'x': DBX(db), 'y': 210 if up else 430, 'text': t, 'fs': 40}]
DLIM = [{'t': 'line', 'pts': [[DBX(85), 250], [DBX(85), 500]], 'w': 6, 'color': '#A3271F', 'dash': True},
        {'t': 'text', 'x': DBX(85), 'y': 560, 'text': '長期 85 dB 以上：傷聽覺', 'fs': 40, 'color': '#A3271F'}]
FBAR = [{'t': 'line', 'pts': [[60, 90], [620, 90]], 'w': 84, 'color': '#3FAE6B'},
        {'t': 'line', 'pts': [[620, 90], [860, 90]], 'w': 84, 'color': '#7A5CE0'},
        {'t': 'text', 'x': 340, 'y': 106, 'text': '人耳聽到', 'fs': 46, 'color': '#FFFFFF'},
        {'t': 'text', 'x': 740, 'y': 106, 'text': '超聲波', 'fs': 46, 'color': '#FFFFFF'},
        {'t': 'text', 'x': 80, 'y': 190, 'text': '20 Hz', 'fs': 44}, {'t': 'text', 'x': 620, 'y': 190, 'text': '20 kHz', 'fs': 44}]
SONAR = [{'t': 'line', 'pts': [[0, 130], [900, 130], [900, 560], [0, 560]], 'close': True, 'fill': '#BFE0F5', 'w': 0},
         {'t': 'line', 'pts': [[0, 500], [180, 480], [400, 510], [620, 470], [900, 500], [900, 560], [0, 560]], 'close': True, 'fill': '#C9A46B', 'w': 5, 'color': '#2B2140'},
         {'t': 'line', 'pts': [[250, 90], [470, 90], [440, 140], [280, 140]], 'close': True, 'fill': '#E2483D', 'w': 6, 'color': '#2B2140'},
         {'t': 'line', 'pts': [[330, 90], [330, 40], [390, 40], [390, 90]], 'close': True, 'fill': '#FFFFFF', 'w': 5, 'color': '#2B2140'},
         {'t': 'arrow', 'a': [340, 150], 'b': [340, 480], 'color': '#5B3FA8', 'w': 8, 'label': '去', 'lp': [-50, 0], 'fs': 40},
         {'t': 'arrow', 'a': [400, 490], 'b': [400, 160], 'color': '#1F6FA8', 'w': 8, 'label': '番', 'lp': [50, 0], 'fs': 40},
         {'t': 'text', 'x': 700, 'y': 260, 'text': 't = 0.40 s', 'fs': 46, 'color': '#A3271F'},
         {'t': 'text', 'x': 700, 'y': 340, 'text': 'v = 1500 m s⁻¹', 'fs': 40, 'color': '#1F6FA8'}]

V = dict(slug='w15_sound', title='音調、響度、分貝與超聲波', src='波動', badge='DSE 物理',
         say_map={'B 超': 'B 超', 'vt ÷ 2': 'V T 除二'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='高音同大聲，示波器點分？',
    cues=[{'id': 'a', 'text': '高音同大聲，喺示波器上點分？'},
          {'id': 'b', 'text': '音調對決響度，再加超聲波，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        *scope(380, A=50, lam=130, f=1.0, to='c-0.15'),
        *scope(760, A=115, lam=300, to='c-0.15'),
        S('高音', 760, 350, 56, '#1F6FA8', '#fff', at='a@高音', to='c-0.15', k='slam', r=3),
        S('大聲', 760, 730, 56, '#E2483D', '#fff', at='a@大聲', to='c-0.15', k='slam', r=3),
    ])])

V['acts'] = [
 dict(file='pitch', tag='音調 vs 響度', short='音調響度', label='第一回合', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一回合。音調，pitch，由頻率決定，頻率越高，音調越高，示波器上波形越密。'},
        {'id': 'b', 'text': '響度，loudness，由振幅決定，振幅越大越大聲，波形越高。'},
        {'id': 'c', 'text': '女仔把聲通常音調高啲，但唔一定大聲啲，兩樣嘢唔好撈亂。'}],
  beats=[
   ('a', [*scope(340), S('原本', 100, 330, 44, '#2B2140', '#FFD84D'),
          *scope(660, lam=150, f=1.0, at='a@頻率越高'), S('f ↑ → 音調高（密）', 100, 650, 44, '#1F6FA8', '#fff', at='a@頻率越高'),
          *scope(980, A=110, at='b@振幅'), S('A ↑ → 響度大（高）', 100, 970, 44, '#E2483D', '#fff', at='b@振幅'),
          S('兩者獨立！', 700, 1210, 56, '#2B2140', '#FFD84D', at='c@唔好撈亂', k='slam', r=3)])],
  card=dict(hd='【音調 vs 響度】', rows=[('音調：', '← <em>頻率</em>（波形密）'), ('響度：', '← <em>振幅</em>（波形高）'), '>兩者獨立，唔好撈亂'])),

 dict(file='db', tag='分貝與噪音', short='分貝', label='第二回合', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二回合，聲音有幾強，用聲強級，單位係分貝，dB。', 'say': '第二回合，聲音有幾強，用聲強級，單位係分貝，D B。'},
        {'id': 'b', 'text': '耳語大約三十分貝，平時傾偈六十，香港街道交通七八十，地盤打樁過一百。'},
        {'id': 'c', 'text': '長期聽太大聲會損害聽覺，所以要減噪音：隔音屏障、雙層玻璃、耳塞。'}],
  beats=[
   ('a', [S('聲強級：單位 dB', 270, 360, 62, '#5B3FA8', '#fff', k='slam'),
          D(90, 460, 900, w=900, h=600, bare=True, items=DBAR, at='a@分貝'),
          D(90, 460, 900, w=900, h=600, bare=True, items=TICK(30, '耳語 30', True), at='b@耳語'),
          D(90, 460, 900, w=900, h=600, bare=True, items=TICK(60, '傾偈 60', False), at='b@傾偈'),
          D(90, 460, 900, w=900, h=600, bare=True, items=TICK(75, '交通 70–80', True), at='b@交通'),
          D(90, 460, 900, w=900, h=600, bare=True, items=TICK(100, '打樁 100+', False), at='b@打樁'),
          D(90, 460, 900, w=900, h=600, bare=True, items=DLIM, at='c@損害'),
          S('隔音屏｜雙層玻璃｜耳塞', 170, 1150, 54, '#3FAE6B', '#fff', at='c@隔音', k='slam')])],
  card=dict(hd='【分貝】', rows=[('聲強級：', '單位 <em>dB</em>'), ('例子：', '耳語 30｜傾偈 60｜交通 70–80｜打樁 100+'), ('健康：', '長期太大聲傷聽覺'), ('減噪：', '隔音屏、雙層玻璃、耳塞')])),

 dict(file='ultra', tag='超聲波', short='超聲波', label='第三回合', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三回合。人耳聽到大約二十赫茲到兩萬赫茲。'},
        {'id': 'b', 'text': '高過兩萬赫茲就係超聲波，ultrasound，波長短，衍射少，可以準確咁定位。'},
        {'id': 'c', 'text': '用途有 B 超、清洗眼鏡、聲納。'},
        {'id': 'd', 'text': '快題：船向海床發超聲波，零點四秒後收到回聲，海水聲速一千五百米每秒，'},
        {'id': 'e', 'text': '深度係一千五乘零點四除二，三百米。'},
        {'id': 'f', 'text': '陷阱：一定要除二，因為聲音行咗一去一番。'}],
  beats=[
   ('a', [D(90, 380, 900, w=900, h=220, bare=True, items=FBAR),
          S('λ 短 → 衍射少 → 定位準', 170, 680, 56, '#5B3FA8', '#fff', at='b@波長短', k='slam'),
          S('B 超', 140, 840, 60, '#1F6FA8', '#fff', at='c@B 超', k='slam'),
          S('清洗眼鏡', 400, 840, 60, '#3FAE6B', '#fff', at='c@清洗', k='slam'),
          S('聲納', 760, 840, 60, '#E2483D', '#fff', at='c@聲納', k='slam')]),
   ('d', [D(90, 340, 900, w=900, h=560, bare=True, items=SONAR),
          TEX(r'\mathrm{depth}=\frac{vt}{2}=\frac{1500\times0.40}{2}=300\ \mathrm{m}', 70, 960, 60, at='e'),
          S('一定要 ÷ 2：一去一番！', 200, 1130, 60, '#E2483D', '#fff', at='f@除二', k='slam', r=-2)])],
  card=dict(hd='【超聲波】', rows=[('可聽：', '20 Hz – 20 kHz'), ('超聲波：', '<em>> 20 kHz</em>：B 超、聲納、清洗'), ('回聲：', '距離 = <em>vt ÷ 2</em>'), ('呢題：', '1500 × 0.40 ÷ 2 = 300 m')])),
]

V['ending'] = dict(
    say=['一，音調睇頻率，響度睇振幅；', '二，聲強級用分貝，長期太大聲傷耳；', '三，超聲波高過兩萬赫茲，回聲計距離要除二。'],
    rows=[('音調 ← <em>頻率</em>；響度 ← <em>振幅</em>', '示波器：密 vs 高'),
          ('聲強級：<em>dB</em>', '長期 85 dB 以上傷聽覺'),
          ('超聲波 <em>> 20 kHz</em>', '回聲：距離 = vt ÷ 2')],
    els=[D(60, 1490, 520, w=900, h=280, bare=True, items=SCR),
         DYN('wave', 66, 1496, 508, 148, {'w': 880, 'h': 260, 'A': 60, 'lambda': 150, 'f': 1.0, 'color': '#5CFF9D'}),
         S('> 20 kHz', 660, 1540, 50, '#7A5CE0', '#fff')])
