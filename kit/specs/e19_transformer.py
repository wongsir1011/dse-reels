# E19 變壓器｜格式：60 秒例題（電和磁 → 交流電）
# 計算（Python 核對）：Vp = 220 V，Np = 1100，Vs = 12 V → Ns = 1100 × 12 ÷ 220 = 60 匝 ✓
#   負載 24 W：Is = 24 ÷ 12 = 2.0 A；理想 Ip = 24 ÷ 220 = 0.109 ≈ 0.11 A ✓
#   效率 90%：輸入 = 24 ÷ 0.90 = 26.7 W ✓
def core():
    return [{'t': 'line', 'pts': [[250, 60], [650, 60], [650, 480], [250, 480]], 'close': True, 'fill': '#C9D3E8', 'w': 7, 'color': '#2B2140'},
            {'t': 'line', 'pts': [[330, 140], [570, 140], [570, 400], [330, 400]], 'close': True, 'fill': '#FFFDF4', 'w': 6, 'color': '#2B2140'}] + text(450, 40, '軟鐵芯', 40)
def winding(x, y0, y1, n, color):
    it = []
    step = (y1 - y0) / n
    for i in range(n):
        y = y0 + i * step
        it.append({'t': 'line', 'pts': [[x - 60, round(y, 1)], [x + 60, round(y + step * 0.5, 1)]], 'w': 8, 'color': color})
    return it
TRANS = core() + winding(290, 120, 420, 10, '#E2483D') + winding(610, 200, 340, 4, '#1F6FA8') + \
        wire((230, 130), (100, 130)) + wire((230, 410), (100, 410)) + wire((670, 210), (800, 210)) + wire((670, 330), (800, 330)) + \
        text(80, 280, '220 V', 44, '#A3271F', 'start') + text(820, 280, '12 V', 44, '#1F6FA8', 'start') + \
        text(290, 540, 'Np = 1100', 42, '#A3271F') + text(610, 540, 'Ns = ?', 42, '#1F6FA8')
FLUX = [{'t': 'line', 'pts': [[290, 100], [610, 100], [610, 440], [290, 440]], 'close': True, 'w': 5, 'color': '#7A5CE0', 'dash': True}] + \
       arrow((430, 100), (470, 100), '#7A5CE0', 6) + arrow((470, 440), (430, 440), '#7A5CE0', 6) + text(450, 270, '磁通量不停變', 36, '#5B3FA8')
LOSS = '<div class="ln"><span>渦電流</span><span>→ <em>疊片鐵芯</em></span></div><div class="ln"><span>線圈電阻</span><span>→ <em>粗銅線</em></span></div><div class="ln"><span>漏磁</span><span>→ <em>繞埋一齊</em></span></div><div class="ln" style="border:0"><span>磁滯</span><span>→ <em>軟鐵</em></span></div>'

V = dict(slug='e19_transformer', title='變壓器', src='電和磁', badge='DSE 物理',
         say_map={'Ns': 'N S', 'Np': 'N P', 'Vs': 'V S', 'Vp': 'V P', 'Is': 'I S', 'Ip': 'I P', 'IpVp': 'I P V P', 'IsVs': 'I S V S'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='220 V 點樣變 12 V？',
    cues=[{'id': 'a', 'text': '牆上二百二十伏特，點樣變成十二伏特？'},
          {'id': 'b', 'text': '題目、列式、答案，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=580, bare=True, items=TRANS, to='c-0.15'),
        S('220 V → 12 V？', 300, 1010, 64, '#E2483D', '#fff', at='a@十二伏特', to='c-0.15', k='slam', r=-3),
        TEX(r'\frac{V_s}{V_p}=\frac{N_s}{N_p}', 380, 1060, 80, at='c', keep=True),
    ])])

QBOX = '<h3>例題</h3>變壓器原線圈 <em>1100 匝</em>，接 <em>220 V</em>。要輸出 <em>12 V</em>，副線圈幾多匝？<br>接 24 W 電器，原線圈電流幾多？（理想）'

V['acts'] = [
 dict(file='question', tag='題目', short='題目', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，題目。變壓器原線圈一千一百匝，接二百二十伏特。'},
        {'id': 'b', 'text': '要輸出十二伏特，副線圈要幾多匝？'},
        {'id': 'c', 'text': '接一個二十四瓦嘅電器，原線圈電流係幾多？假設係理想變壓器。'}],
  beats=[
   ('a', [BX(QBOX, 40, 340, 1000, style='font-size:42px'),
          D(90, 680, 900, w=900, h=580, bare=True, items=TRANS, at='a@原線圈')])],
  card=dict(hd='【題目】', rows=[('原線圈：', 'Np = 1100，Vp = 220 V'), ('副線圈：', 'Vs = 12 V，負載 24 W'), ('求：', 'Ns、Ip（理想）')])),

 dict(file='solve', tag='畫圖列式', short='列式', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，原線圈嘅交流電令鐵芯入面磁通量不停變化，副線圈就感應出電動勢。'},
        {'id': 'b', 'text': '電壓比等於匝數比，副線圈等於一千一百乘十二除二百二十，六十匝。'},
        {'id': 'c', 'text': '理想變壓器冇能量損失，輸入功率等於輸出功率，'},
        {'id': 'd', 'text': '所以原線圈電流等於二十四除二百二十，大約零點一一安培。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=580, bare=True, items=TRANS),
          D(90, 340, 900, w=900, h=580, bare=True, items=FLUX, at='a@磁通量'),
          TEX(r'N_s=\frac{1100\times12}{220}=60', 260, 960, 66, at='b@副線圈等於', to='c-0.1'),
          TEX(r'I_pV_p=I_sV_s\Rightarrow I_p=\frac{24}{220}=0.11\ \mathrm{A}', 90, 960, 60, fg='#A3271F', at='c'),
          S('理想：冇損失', 360, 1140, 56, '#3FAE6B', '#fff', at='c@冇能量', k='slam')])],
  card=dict(hd='【列式】', rows=[('電壓比：', 'Vs ÷ Vp = Ns ÷ Np → <em>Ns = 60</em>'), ('理想：', 'IpVp = IsVs'), ('答案：', 'Ip = <em>0.11 A</em>')])),

 dict(file='answer', tag='陷阱＋答案', short='答案', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '答案：副線圈六十匝，原線圈電流零點一一安培。'},
        {'id': 'b', 'text': '陷阱一：變壓器一定要用交流電，直流電磁通量唔變，冇感應。'},
        {'id': 'c', 'text': '陷阱二：真實變壓器有損失：鐵芯渦電流，用疊片鐵芯減少；線圈電阻，用粗銅線；漏磁，將兩個線圈繞埋一齊。'},
        {'id': 'd', 'text': '如果效率九成，輸入就要二十六點七瓦。'}],
  beats=[
   ('a', [BX('<h3>答案</h3>Ns = <em>60 匝</em>｜Ip = <em>0.11 A</em>', 60, 340, 960, style='font-size:52px'),
          S('直流電：冇用！', 330, 600, 62, '#E2483D', '#fff', at='b@交流電', k='slam', r=-2),
          BX(LOSS, 110, 740, 860, style='font-size:48px', at='c'),
          TEX(r'24\div0.90=26.7\ \mathrm{W}', 300, 1150, 60, fg='#A3271F', at='d')])],
  card=dict(hd='【答案】', rows=[('結果：', 'Ns = 60 匝，Ip = 0.11 A'), ('陷阱：', '<em>只可以用交流電</em>'), ('減損失：', '疊片鐵芯、粗銅線、繞埋一齊'), ('效率 90%：', '輸入 26.7 W')])),
]

V['ending'] = dict(
    say=['一，Vs 除 Vp 等於 Ns 除 Np；', '二，理想變壓器 IpVp 等於 IsVs；', '三，只可以用交流電，疊片鐵芯減渦電流。'],
    rows=[('Vs ÷ Vp = <em>Ns ÷ Np</em>', '升壓：Ns > Np'),
          ('理想：<em>IpVp = IsVs</em>', '冇能量損失'),
          ('<em>只用交流電</em>', '疊片鐵芯減渦電流')],
    els=[D(40, 1480, 460, w=900, h=580, bare=True, items=TRANS), TEX(r'\frac{V_s}{V_p}=\frac{N_s}{N_p}', 620, 1490, 56)])
