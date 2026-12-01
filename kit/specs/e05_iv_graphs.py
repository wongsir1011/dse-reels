# E5 電阻、歐姆定律與 I-V 圖｜格式：圖像判讀（電和磁 → 電路）
# 計算（Python 核對）：金屬導體 I = V ÷ 10：6.0 V → 0.60 A，R = 10 Ω ✓
#   燈泡模型 R = 5 + 2.5V（溫度升 R 增）→ I = V ÷ (5 + 2.5V)：2.0 V → 0.20 A（10 Ω）✓；6.0 V → 0.30 A（20 Ω）✓
#   二極管（矽）：正向約 0.7 V 先導電；反向幾乎冇電流（示意）
IV = dict(x=[0, 8], y=[0, 0.8], xt=[0, 2, 4, 6, 8], yt=[0, 0.2, 0.4, 0.6, 0.8], xl='V / V', yl='I / A')
METAL = [[0, 0], [8, 0.8]]
LAMP = [[v / 10, round((v / 10) / (5 + 2.5 * v / 10), 4)] for v in range(0, 81)]
# 二極管：自己畫軸（V 有正負），diagram 900×560，原點 (520, 470)
def dX(v): return 520 + v * 300
def dY(i): return 470 - i * 500
DPTS = [[dX(-1.5), dY(0)], [dX(0.6), dY(0)]] + [[round(dX(v / 100), 1), round(dY(min(0.8, 0.002 * (2.718 ** ((v / 100 - 0.6) * 38) - 1))), 1)] for v in range(61, 78)]
DIODE = [{'t': 'line', 'pts': [[40, 470], [860, 470]], 'w': 5, 'color': '#2B2140'}, {'t': 'line', 'pts': [[520, 520], [520, 50]], 'w': 5, 'color': '#2B2140'}] + \
        text(860, 520, 'V', 36, anchor='end') + text(540, 60, 'I', 36, anchor='start') + text(dX(0.7), 520, '0.7 V', 34) + \
        [{'t': 'line', 'pts': DPTS, 'w': 9, 'color': '#3FAE6B'}] + text(250, 430, '反向：I ≈ 0', 40, '#1F6FA8') + text(700, 160, '正向', 40, '#2B7A4B') + \
        diode(220, 160)
CIRC = loop(150, 80, 750, 480) + cell(150, 280, vert=True) + res(450, 80, 'R') + meter(750, 280, 'A') + \
       wire((390, 80), (390, 200), (420, 200)) + wire((480, 200), (510, 200), (510, 80)) + meter(450, 200, 'V')

V = dict(slug='e05_iv_graphs', title='電阻、歐姆定律與 I-V 圖', src='電和磁', badge='DSE 物理',
         say_map={'I-V': 'I V ', 'Ohm\'s law': 'Ohm\'s law'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='三條 I-V 線，邊條係邊個？',
    cues=[{'id': 'a', 'text': '三條 I-V 線，邊條係金屬線、燈泡同二極管？'},
          {'id': 'b', 'text': '三招，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        G(60, 340, 470, **IV, curves=[{'pts': METAL}], draw=1.0, to='c-0.15'),
        G(550, 340, 470, **IV, curves=[{'pts': LAMP, 'color': '#4A6FD8'}], draw=1.0, to='c-0.15'),
        D(300, 720, 480, w=900, h=560, items=DIODE, to='c-0.15'),
        S('金屬？燈泡？二極管？', 220, 1040, 56, '#2B2140', '#FFD84D', at='a@金屬線', to='c-0.15', k='slam'),
    ])])

V['acts'] = [
 dict(file='ohm', tag='歐姆定律', short='直線', label='第一招', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一招，電阻等於電壓除電流，單位歐姆。'},
        {'id': 'b', 'text': '金屬導體喺溫度不變時，電流同電壓成正比，叫 Ohm\'s law，歐姆定律。'},
        {'id': 'c', 'text': 'I-V 圖係一條經原點嘅直線，例如六伏特時零點六安培，電阻十歐姆。'}],
  beats=[
   ('a', [TEX(r'R=\frac{V}{I}\quad(\Omega)', 330, 340, 76, k='zoom'),
          D(140, 480, 800, w=900, h=560, items=CIRC, to='b-0.1'),
          G(90, 480, 900, **IV, curves=[{'pts': METAL}], draw=1.4, at='b', pts=[{'x': 6, 'y': 0.6, 'label': '(6.0, 0.60)'}], guides=[{'x': 6, 'y': 0.6}]),
          TEX(r'R=\frac{6.0}{0.60}=10\ \Omega', 300, 1170, 62, fg='#A3271F', at='c@十歐姆')])],
  card=dict(hd='【歐姆定律】', rows=[('電阻：', 'R = V ÷ I（Ω）'), ('條件：', '金屬、<em>溫度不變</em>'), ('I-V 圖：', '經原點<em>直線</em>')])),

 dict(file='lamp', tag='燈泡', short='燈泡', label='第二招', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二招，燈泡嘅線越來越平。'},
        {'id': 'b', 'text': '二伏特時電阻十歐姆，六伏特時變咗二十歐姆。因為燈絲越熱，電阻越大。'},
        {'id': 'c', 'text': '陷阱：電阻要用嗰一點嘅 V 除 I，唔係睇條線嘅斜率。'}],
  beats=[
   ('a', [G(90, 340, 900, **IV, curves=[{'pts': LAMP, 'color': '#4A6FD8'}], draw=1.4),
          G(90, 340, 900, **IV, bare=True, pts=[{'x': 2, 'y': 0.2, 'label': '10 Ω'}], guides=[{'x': 2, 'y': 0.2}], at='b@十歐姆'),
          G(90, 340, 900, **IV, bare=True, pts=[{'x': 6, 'y': 0.3, 'label': '20 Ω'}], guides=[{'x': 6, 'y': 0.3}], at='b@二十歐姆'),
          S('越熱 → R 越大', 330, 1040, 60, '#E2483D', '#fff', at='b@越熱', k='slam'),
          S('R = 該點 V ÷ I，唔係斜率！', 150, 1160, 56, '#2B2140', '#FFD84D', at='c@斜率', k='slam', r=-2)])],
  card=dict(hd='【燈泡】', rows=[('曲線：', '越熱 R 越大，<em>越來越平</em>'), ('計 R：', '<em>該點 V ÷ I</em>'), ('陷阱：', '唔係用斜率')])),

 dict(file='diode', tag='二極管', short='二極管', label='第三招', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三招，二極管只容許電流單向通過：'},
        {'id': 'b', 'text': '正向電壓過咗大約零點七伏特，電流先急升；反向幾乎冇電流，電阻好大。'},
        {'id': 'c', 'text': '燈泡同二極管都唔跟歐姆定律。'}],
  beats=[
   ('a', [D(90, 360, 900, w=900, h=560, items=DIODE),
          S('只准單向', 380, 960, 62, '#3FAE6B', '#fff', at='a@單向', k='slam'),
          S('正向約 0.7 V 先導電', 250, 1070, 56, '#E2483D', '#fff', at='b@零點七'),
          S('燈泡、二極管：非歐姆', 220, 1180, 56, '#5B3FA8', '#fff', at='c', k='slam')])],
  card=dict(hd='【二極管】', rows=[('特性：', '<em>只准單向</em>導電'), ('正向：', '約 0.7 V 先導電'), ('反向：', 'I ≈ 0，R 好大'), ('非歐姆：', '燈泡、二極管')])),
]

V['ending'] = dict(
    say=['一，直線經原點，跟歐姆定律；', '二，燈泡越熱電阻越大，R 要用該點 V 除 I；', '三，二極管只准單向導電。'],
    rows=[('直線經原點：<em>歐姆定律</em>', 'R = V ÷ I 不變'),
          ('燈泡：<em>越熱 R 越大</em>', 'R 用該點 V ÷ I，唔係斜率'),
          ('二極管：<em>單向</em>', '正向約 0.7 V 先導電')],
    els=[G(40, 1480, 320, **IV, curves=[{'pts': METAL}]), G(380, 1480, 320, **IV, curves=[{'pts': LAMP, 'color': '#4A6FD8'}]),
         D(720, 1480, 330, w=900, h=560, items=DIODE)])
