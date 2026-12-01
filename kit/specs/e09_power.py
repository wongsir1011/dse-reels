# E9 電功率 P = IV = I²R = V²/R｜格式：公式拆解（電和磁 → 電路）
# 計算（Python 核對）：水煲 220 V 2200 W → I = 2200 ÷ 220 = 10 A ✓；R = 220² ÷ 2200 = 22 Ω ✓
#   60 W：R = 220² ÷ 60 = 807 Ω；100 W：R = 484 Ω（假設電阻不變）✓
#   串聯接 220 V：I = 220 ÷ 1291 = 0.170 A；P₆₀ = I²R = 23 W，P₁₀₀ = 14 W → 60 W 較光 ✓
def glow(x, y, r):
    return [{'t': 'dot', 'c': [x, y], 'r': r, 'color': '#FFF1A8'}]
SERB = loop(150, 120, 750, 460) + cell(150, 290, '220 V', vert=True, lp=(-150, 14)) + glow(340, 120, 95) + glow(580, 120, 60) + \
       bulb(340, 120) + bulb(580, 120) + text(340, 250, '60 W', 44, '#A3271F') + text(580, 250, '100 W', 44, '#1F6FA8')
SERR = text(340, 320, 'R = 807 Ω', 38) + text(580, 320, 'R = 484 Ω', 38) + text(450, 420, 'I 相同 → R 大，P 大', 40, '#A3271F')
PLATE = '<div style="font-family:HKBlack;font-size:56px;text-align:center">電熱水煲<br><span style="color:#E2483D">220 V　2200 W</span></div>'

V = dict(slug='e09_power', title='電功率', src='電和磁', badge='DSE 物理',
         say_map={'I²R': 'I 平方 R', 'V²/R': 'V 平方除 R', 'IV': 'I V'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='60 W 點解比 100 W 光？',
    cues=[{'id': 'a', 'text': '六十瓦同一百瓦燈泡串聯，'},
          {'id': 'b', 'text': '點解六十瓦反而較光？'},
          {'id': 'c', 'text': '公式、符號、快題，一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 380, 900, w=900, h=520, items=SERB, to='c-0.15'),
        S('60 W 較光？', 350, 960, 70, '#E2483D', '#fff', at='b@較光', to='c-0.15', k='slam', r=-3),
        TEX(r'P=IV=I^2R=\frac{V^2}{R}', 210, 1060, 72, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='formula', tag='公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，電功率係每秒轉換嘅電能，等於電流乘電壓，單位瓦特。'},
        {'id': 'b', 'text': '代入 V 等於 I R，就得到 I 平方 R，同 V 平方除 R。'},
        {'id': 'c', 'text': '用咗幾多電能，就係功率乘時間。'}],
  beats=[
   ('a', [TEX(r'P=IV', 400, 360, 96, k='zoom'),
          S('W = J s⁻¹', 400, 540, 56, '#2B2140', '#FFD84D', at='a@瓦特'),
          TEX(r'V=IR\ \Rightarrow\ P=I^2R=\frac{V^2}{R}', 180, 680, 70, at='b'),
          TEX(r'E=Pt', 420, 900, 90, fg='#A3271F', at='c')])],
  card=dict(hd='【電功率】', rows=[('三條式：', 'P = IV = I²R = V²/R'), ('單位：', 'W = J s⁻¹'), ('電能：', '<em>E = Pt</em>')])),

 dict(file='choose', tag='點揀', short='點揀', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，三條式點揀？睇邊個量相同。'},
        {'id': 'b', 'text': '串聯電流一樣，用 I 平方 R，電阻大嘅功率大。'},
        {'id': 'c', 'text': '並聯電壓一樣，用 V 平方除 R，電阻細嘅功率大。'}],
  beats=[
   ('a', [S('睇邊個量相同', 330, 360, 62, '#2B2140', '#FFD84D'),
          BX('<h3>串聯：I 相同</h3>用 <em>I²R</em> → R 大，P 大', 60, 520, 960, style='font-size:54px', at='b'),
          BX('<h3>並聯：V 相同</h3>用 <em>V²/R</em> → R 細，P 大', 60, 820, 960, style='font-size:54px', at='c')])],
  card=dict(hd='【點揀】', rows=[('串聯：', 'I 同 → <em>I²R</em>，R 大較光'), ('並聯：', 'V 同 → <em>V²/R</em>，R 細較光')])),

 dict(file='quiz', tag='快題', short='快題', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '快題。電熱水煲寫二百二十伏特、二千二百瓦，電流等於二千二除二百二十，十安培；'},
        {'id': 'b', 'text': '電阻等於 V 平方除 P，二十二歐姆。'},
        {'id': 'c', 'text': '番去開場：六十瓦燈泡電阻八百零七歐姆，一百瓦得四百八十四歐姆。'},
        {'id': 'd', 'text': '串聯電流一樣，電阻大嘅六十瓦功率大啲，所以較光。'}],
  beats=[
   ('a', [BX(PLATE, 210, 350, 660),
          TEX(r'I=\frac{P}{V}=\frac{2200}{220}=10\ \mathrm{A}', 210, 620, 64, at='a@十安培'),
          TEX(r'R=\frac{V^2}{P}=\frac{220^2}{2200}=22\ \Omega', 200, 800, 64, fg='#A3271F', at='b')]),
   ('c', [D(90, 350, 900, w=900, h=520, items=SERB),
          D(90, 350, 900, w=900, h=520, bare=True, items=SERR, at='c@八百零七'),
          S('串聯：60 W 較光（假設 R 不變）', 110, 940, 54, '#E2483D', '#fff', at='d@較光', k='slam', r=-2)])],
  card=dict(hd='【快題】', rows=[('水煲：', 'I = 10 A，R = 22 Ω'), ('60 W：', 'R = 807 Ω'), ('100 W：', 'R = 484 Ω'), ('串聯：', '<em>60 W 較光</em>')])),
]

V['ending'] = dict(
    say=['一，P 等於 IV，等於 I²R，等於 V²/R；', '二，串聯用 I²R，並聯用 V²/R；', '三，銘牌功率只係喺額定電壓下先成立。'],
    rows=[('P = <em>IV = I²R = V²/R</em>', 'E = Pt'),
          ('串聯 <em>I²R</em>；並聯 <em>V²/R</em>', '睇邊個量相同'),
          ('銘牌：<em>額定電壓</em>下先成立', '220 V 2200 W → 10 A，22 Ω')],
    els=[D(40, 1490, 480, w=900, h=520, items=SERB), TEX(r'P=I^2R', 620, 1520, 62)])
