# N1 終端效率與能源標籤｜格式：生活解謎（選修：能量和能源的使用）
# 計算（Python 核對）：電水煲 2000 W、5 分鐘；1.5 kg 水 20 → 100 °C
#   有用 = 1.5 × 4200 × 80 = 504 000 J；輸入 = 2000 × 300 = 600 000 J；效率 = 84% ✓
#   雪櫃一級 300 kWh／年、五級 600 kWh／年；每度 $1.5（示意）→ 每年慳 $450 ✓；1 kWh = 3.6 × 10⁶ J ✓
def label(x, y, g, kwh):
    cols = ['#2B9A4B', '#7CC242', '#F2D23C', '#F29A3C', '#E2483D']
    it = [{'t': 'line', 'pts': [[x, y], [x + 300, y], [x + 300, y + 420], [x, y + 420]], 'close': True, 'fill': '#FFFFFF', 'w': 6, 'color': INK}]
    it += text(x + 150, y + 50, '能源標籤', 40)
    for i, c in enumerate(cols):
        w = 120 + i * 30
        it += [{'t': 'line', 'pts': [[x + 20, y + 80 + i * 52], [x + 20 + w, y + 80 + i * 52], [x + 40 + w, y + 102 + i * 52], [x + 20 + w, y + 124 + i * 52], [x + 20, y + 124 + i * 52]], 'close': True, 'fill': c, 'w': 3, 'color': INK}]
        it += text(x + 45, y + 116 + i * 52, str(i + 1), 34, '#fff')
    yy = y + 80 + (g - 1) * 52
    it += [{'t': 'line', 'pts': [[x + 280, yy - 4], [x + 230, yy + 22], [x + 280, yy + 48]], 'close': True, 'fill': INK, 'w': 0}]
    it += text(x + 150, y + 400, f'{kwh} kWh／年', 38, '#A3271F')
    return it
LABELS = label(100, 20, 1, 300) + label(500, 20, 5, 600)
def bar(x, y, w, c, t, fs=40):
    return [{'t': 'line', 'pts': [[x, y], [x + w, y], [x + w, y + 100], [x, y + 100]], 'close': True, 'fill': c, 'w': 5, 'color': INK}] + text(x + w / 2, y + 64, t, fs, '#fff')
FLOW = bar(40, 40, 820, '#4A6FD8', '輸入電能 600 kJ') + bar(40, 260, 689, '#E2483D', '有用：水 504 kJ', 38) + bar(729, 260, 131, '#8E96A8', '96', 34) + \
       [{'t': 'arrow', 'a': [450, 150], 'b': [450, 250], 'color': INK, 'w': 6}] + text(795, 410, '散失', 36, '#5A5F73')

V = dict(slug='n01_efficiency', title='終端效率與能源標籤', src='能量和能源的使用', badge='DSE 物理 選修',
         say_map={'kWh': '千瓦小時', 'kJ': '千焦耳'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='電費點解差一倍？',
    cues=[{'id': 'a', 'text': '兩部雪櫃睇落一樣，點解電費可以差一倍？'},
          {'id': 'b', 'text': '由效率到標籤，'},
          {'id': 'c', 'text': '一條片幫你睇明。'}],
    beats=[('a', [
        D(90, 400, 900, w=900, h=480, bare=True, items=LABELS, to='c-0.15'),
        S('差一倍？', 380, 960, 66, '#E2483D', '#fff', at='a@差一倍', to='c-0.15', k='slam', r=-3),
        S('效率 = 有用輸出 ÷ 輸入', 190, 1060, 66, '#2B2140', '#FFD84D', at='c', keep=True, k='zoom'),
    ])])

V['acts'] = [
 dict(file='label', tag='香港現象', short='標籤', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '香港賣雪櫃、冷氣機、洗衣機，都要貼能源標籤，'},
        {'id': 'b', 'text': '呢個係強制性能源效益標籤計劃。'},
        {'id': 'c', 'text': '一級最有效率，五級最差，標籤仲會寫每年耗電量。'}],
  beats=[
   ('a', [S('雪櫃', 120, 360, 56, '#4A6FD8', '#fff'), S('冷氣機', 400, 360, 56, '#3FAE6B', '#fff', at='a@冷氣機'), S('洗衣機', 720, 360, 56, '#F2A600', '#2B2140', at='a@洗衣機'),
          D(90, 490, 900, w=900, h=480, bare=True, items=LABELS, at='b'),
          S('一級最好，五級最差', 250, 1060, 60, '#E2483D', '#fff', at='c@一級', k='slam'),
          S('寫明每年耗電量', 310, 1180, 56, '#2B2140', '#FFD84D', at='c@耗電量')])],
  card=dict(hd='【能源標籤】', rows=[('等級：', '<em>1 級最有效率</em>，5 級最差'), ('內容：', '每年耗電量'), ('用法：', '同類電器之間比較')])),

 dict(file='eff', tag='背後原理', short='效率', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '終端效率等於有用能量輸出除能量輸入。'},
        {'id': 'b', 'text': '例如二千瓦電水煲，五分鐘將一點五千克水由二十度煲到一百度。'},
        {'id': 'c', 'text': '水吸收五十萬四千焦耳，輸入六十萬焦耳，效率百分之八十四，'},
        {'id': 'd', 'text': '其餘散失咗去周圍。'}],
  beats=[
   ('a', [S('效率 = 有用輸出 ÷ 輸入', 190, 370, 66, '#2B2140', '#FFD84D'),
          TEX(r'mc\Delta T=1.5\times4200\times80=504\,000\ \mathrm{J}', 60, 570, 54, at='b'),
          TEX(r'Pt=2000\times300=600\,000\ \mathrm{J}', 180, 690, 58, at='b@二十度'),
          D(90, 830, 900, w=900, h=440, bare=True, items=FLOW, at='c'),
          S('η = 84%', 420, 1240, 64, '#E2483D', '#fff', at='c@八十四', k='slam')])],
  card=dict(hd='【終端效率】', rows=[('定義：', '<em>有用輸出 ÷ 輸入</em>'), ('電水煲：', '504 kJ ÷ 600 kJ = <em>84%</em>'), ('其餘：', '散失嘅熱')])),

 dict(file='cost', tag='考試點用', short='電費', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '考試常見：一級雪櫃每年用三百度電，五級用六百度。'},
        {'id': 'b', 'text': '每度一蚊半，每年慳四百五十蚊。'},
        {'id': 'c', 'text': '所以貴少少買一級，幾年就慳番。'},
        {'id': 'd', 'text': '記住一度電即係一千瓦小時。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=480, bare=True, items=LABELS),
          TEX(r'(600-300)\times1.5=\$450', 170, 870, 66, fg='#A3271F', at='b'),
          S('貴少少，幾年慳番', 290, 1050, 60, '#3FAE6B', '#fff', at='c'),
          TEX(r'1\ \mathrm{kWh}=3.6\times10^6\ \mathrm{J}', 230, 1150, 76, at='d')])],
  card=dict(hd='【計電費】', rows=[('單位：', '1 度 = <em>1 kWh</em> = 3.6 × 10⁶ J'), ('電費：', '度數 × 每度價錢'), ('例：', '一級 vs 五級每年慳 <em>$450</em>')])),
]

V['ending'] = dict(
    say=['一，效率等於有用輸出除輸入；', '二，能源標籤一級最好；', '三，電費等於千瓦小時乘每度價錢。'],
    rows=[('<em>η = 有用輸出 ÷ 輸入</em>', '電水煲 84%'),
          ('標籤：<em>1 級最好</em>', '寫明每年耗電'),
          ('電費 = <em>kWh × 每度價錢</em>', '1 kWh = 3.6 MJ')],
    els=[D(40, 1480, 470, w=900, h=480, bare=True, items=LABELS), D(540, 1490, 470, w=900, h=440, bare=True, items=FLOW)])
