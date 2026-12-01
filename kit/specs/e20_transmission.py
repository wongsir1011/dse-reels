# E20 高壓輸電｜格式：生活解謎（電和磁 → 交流電）
# 計算（Python 核對）：傳送 100 kW，電纜總電阻 5.0 Ω
#   1000 V：I = 100 A，損失 I²R = 100² × 5.0 = 50 000 W = 50 kW（50%）✓
#   10 000 V：I = 10 A，損失 10² × 5.0 = 500 W（0.5%）✓；V × 10 → 損失 ÷ 100 ✓
# 香港資料（政府資料）：中電輸電 400 kV、132 kV；配電主要 33 kV、11 kV；用戶 220 V 單相／380 V 三相
TOWER = [{'t': 'line', 'pts': [[450, 40], [380, 520]], 'w': 10, 'color': '#5A5F73'}, {'t': 'line', 'pts': [[450, 40], [520, 520]], 'w': 10, 'color': '#5A5F73'},
         {'t': 'line', 'pts': [[300, 140], [600, 140]], 'w': 10, 'color': '#5A5F73'}, {'t': 'line', 'pts': [[330, 250], [570, 250]], 'w': 10, 'color': '#5A5F73'},
         {'t': 'line', 'pts': [[405, 330], [495, 330]], 'w': 8, 'color': '#5A5F73'}, {'t': 'line', 'pts': [[395, 420], [505, 420]], 'w': 8, 'color': '#5A5F73'},
         {'t': 'line', 'pts': [[0, 170], [300, 150]], 'w': 4, 'color': '#2B2140'}, {'t': 'line', 'pts': [[600, 150], [900, 170]], 'w': 4, 'color': '#2B2140'},
         {'t': 'line', 'pts': [[0, 280], [330, 260]], 'w': 4, 'color': '#2B2140'}, {'t': 'line', 'pts': [[570, 260], [900, 280]], 'w': 4, 'color': '#2B2140'}]
def box(x, w, lab, sub, col):
    return [{'t': 'line', 'pts': [[x - w / 2, 80], [x + w / 2, 80], [x + w / 2, 300], [x - w / 2, 300]], 'close': True, 'fill': col, 'w': 6, 'color': '#2B2140'}] + \
           text(x, 170, lab, 42) + text(x, 250, sub, 40, '#A3271F')
CHAIN = box(85, 160, '發電廠', '', '#FFE3D8') + box(268, 150, '升壓', '400 kV', '#DDF1FF') + box(450, 150, '電塔', '132 kV', '#E4DCFF') + \
        box(632, 150, '變電站', '11 kV', '#DDF1FF') + box(815, 150, '屋企', '220 V', '#E3F7E8') + \
        [x for a, b in ((166, 192), (344, 374), (526, 556), (708, 739)) for x in arrow((a, 190), (b, 190), '#2B2140', 6)]
LOW = '<h3 style="color:#A3271F">1000 V</h3>I = 100 A<br>損失 = 100² × 5 = <em>50 kW</em><br>一半冇咗！'
HIGH = '<h3 style="color:#2B7A4B">10 000 V</h3>I = 10 A<br>損失 = 10² × 5 = <em>500 W</em><br>只係 0.5%'

V = dict(slug='e20_transmission', title='高壓輸電', src='電和磁', badge='DSE 物理',
         say_map={'I²R': 'I 平方 R', 'V²/R': 'V 平方除 R', 'kV': '千伏特', 'kW': '千瓦'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='電塔點解要用 40 萬伏特？',
    cues=[{'id': 'a', 'text': '屋企只用二百二十伏特，點解電塔要用四十萬伏特？'},
          {'id': 'b', 'text': '香港現象、背後原理、考試點用，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=560, bare=True, items=TOWER, to='c-0.15'),
        S('400 kV？', 620, 420, 66, '#E2483D', '#fff', at='a@四十萬', to='c-0.15', k='slam', r=4),
        TEX(r'P_{\mathrm{loss}}=I^2R', 340, 1000, 80, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='hk', tag='香港現象', short='現象', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '中電喺九龍同新界用四十萬伏特同十三萬二千伏特輸電，'},
        {'id': 'b', 'text': '到咗變電站，逐步降到一萬一千伏特配電，'},
        {'id': 'c', 'text': '最後去到屋企，就係二百二十伏特。'}],
  beats=[
   ('a', [D(90, 420, 900, w=900, h=320, bare=True, items=CHAIN),
          S('輸電：400 kV、132 kV', 220, 820, 58, '#5B3FA8', '#fff', at='a@四十萬', k='slam'),
          S('配電：11 kV', 340, 940, 58, '#1F6FA8', '#fff', at='b@一萬一千', k='slam'),
          S('屋企：220 V', 340, 1060, 58, '#3FAE6B', '#fff', at='c@二百二十', k='slam')])],
  card=dict(hd='【香港輸電】', rows=[('輸電：', '400 kV、132 kV'), ('配電：', '11 kV'), ('屋企：', '<em>220 V</em>')])),

 dict(file='why', tag='背後原理', short='原理', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '電纜有電阻，會發熱損失能量，損失等於 I²R。'},
        {'id': 'b', 'text': '送同樣功率，P 等於 IV，電壓越高，電流越細。'},
        {'id': 'c', 'text': '一千伏特送一百千瓦，電流一百安培，損失五十千瓦，一半冇咗！'},
        {'id': 'd', 'text': '升到一萬伏特，電流得十安培，損失只係五百瓦。'},
        {'id': 'e', 'text': '電壓加十倍，損失減到一百分之一。'}],
  beats=[
   ('a', [TEX(r'P_{\mathrm{loss}}=I^2R', 340, 340, 80),
          TEX(r'P=IV\Rightarrow V\uparrow\ I\downarrow', 270, 480, 66, at='b'),
          S('100 kW｜電纜 5.0 Ω', 280, 620, 54, '#2B2140', '#FFD84D', at='c'),
          BX(LOW, 60, 720, 460, style='font-size:44px', at='c'),
          BX(HIGH, 560, 720, 460, style='font-size:44px', at='d'),
          S('V × 10 → 損失 ÷ 100', 250, 1150, 60, '#E2483D', '#fff', at='e', k='slam', r=-2)])],
  card=dict(hd='【點解要高壓】', rows=[('損失：', 'P = I²R'), ('同一功率：', 'V ↑ → <em>I ↓</em>'), ('結果：', 'V × 10 → <em>損失 ÷ 100</em>')])),

 dict(file='exam', tag='考試點用', short='考試', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '考試計法：先用 P 除 V 計電流，再用 I²R 計損失。'},
        {'id': 'b', 'text': '陷阱：唔可以用輸電電壓代入 V²/R，因為嗰個電壓唔係跌喺電纜上面。'},
        {'id': 'c', 'text': '點解要用交流電？因為交流電先可以用變壓器升壓同降壓。'}],
  beats=[
   ('a', [TEX(r'I=\frac{P}{V}\ \Rightarrow\ P_{\mathrm{loss}}=I^2R', 220, 360, 70),
          S('✗ V²/R 代輸電電壓', 260, 560, 62, '#E2483D', '#fff', at='b@唔可以', k='slam', r=-2),
          S('電纜兩端電壓 ≠ 輸電電壓', 190, 680, 54, '#5B3FA8', '#fff', at='b@唔係跌'),
          S('交流電 → 變壓器升降壓', 210, 860, 60, '#2B2140', '#FFD84D', at='c@變壓器', k='slam')])],
  card=dict(hd='【考試點用】', rows=[('步驟：', 'I = P ÷ V → P<sub>loss</sub> = I²R'), ('陷阱：', '<em>唔好</em>用輸電電壓代 V²/R'), ('交流電：', '先可以用<em>變壓器</em>')])),
]

V['ending'] = dict(
    say=['一，高壓輸電令電流細，損失少；', '二，損失等於 I²R，電壓加十倍損失減一百倍；', '三，用交流電先可以用變壓器升降壓。'],
    rows=[('高壓 → <em>電流細</em>', '損失少'),
          ('P<sub>loss</sub> = <em>I²R</em>', 'V × 10 → 損失 ÷ 100'),
          ('<em>交流電</em> + 變壓器', '400 kV → 11 kV → 220 V')],
    els=[D(40, 1470, 420, w=900, h=560, bare=True, items=TOWER), TEX(r'P_{\mathrm{loss}}=I^2R', 560, 1510, 58)])
