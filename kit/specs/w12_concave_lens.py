# W12 透鏡公式與凹透鏡｜格式：60 秒例題（波動 → 光）
# 計算（Python 核對，實正虛負）：凹透鏡 f = −15 cm，u = 30 cm
#   1/v = 1/(−15) − 1/30 = −1/10 → v = −10 cm ✓（虛像，同物體同一邊）
#   m = |v| ÷ u = 10 ÷ 30 = 1/3 ✓ → 像高 = 6.0 × 1/3 = 2.0 cm ✓
#   陷阱：f 當 +15 → 1/v = 1/15 − 1/30 = 1/30 → v = +30 cm ✗
# 光線圖：kit lens art，12 px = 1 cm（f = 180 px，u = 360 px），物高 150 px（像高 50 px = 1/3 ✓）
BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
CC = dict(kind='concave', f=180, u=360, h=150, w=900, H=520, fs=42)

V = dict(slug='w12_concave_lens', title='透鏡公式與凹透鏡', src='波動', badge='DSE 物理',
         say_map={'1/u + 1/v = 1/f': 'U 分之一加 V 分之一等於 F 分之一'})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)', cover_sub='防盜眼望出去點解變細？',
    cues=[{'id': 'a', 'text': '門口防盜眼同近視眼鏡，望出去點解啲嘢變細？'},
          {'id': 'b', 'text': '題目、列式、答案，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        A('lens', 90, 400, 900, opt=CC, draw=1.4, to='c-0.15'),
        S('防盜眼', 150, 990, 60, '#1F6FA8', '#fff', at='a@防盜眼', to='c-0.15', k='slam', r=-3),
        S('近視眼鏡', 560, 990, 60, '#5B3FA8', '#fff', at='a@近視', to='c-0.15', k='slam', r=3),
        S('變細？', 400, 1110, 64, '#E2483D', '#fff', at='a@變細', to='c-0.15', k='slam'),
    ])])

QBOX = '<h3>例題</h3><em>凹透鏡</em>焦距 15 cm。6.0 cm 高嘅物體放喺透鏡前 30 cm。<br>求像嘅位置、高度同性質。'

V['acts'] = [
 dict(file='question', tag='題目', short='題目', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，題目。一塊凹透鏡，焦距十五厘米，'},
        {'id': 'b', 'text': '六厘米高嘅物體，放喺前面三十厘米。'},
        {'id': 'c', 'text': '像喺邊、有幾高、係咩像？'}],
  beats=[
   ('a', [BX(QBOX, 50, 340, 980, style='font-size:42px'),
          A('lens', 90, 680, 900, opt=CC, draw=1.6, at='b'),
          S('v？像高？性質？', 280, 1230, 58, '#E2483D', '#fff', at='c', k='slam', r=-2)])],
  card=dict(hd='【題目】', rows=[('凹透鏡：', 'f = 15 cm'), ('物體：', '高 6.0 cm，u = 30 cm'), ('求：', 'v、像高、性質')])),

 dict(file='solve', tag='畫圖列式', short='列式', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，用透鏡公式：u 分之一加 v 分之一，等於 f 分之一。'},
        {'id': 'b', 'text': '記住實正虛負，凹透鏡嘅焦距係負十五。'},
        {'id': 'c', 'text': '代入，v 等於負十厘米。負號代表虛像，喺物體同一邊。'},
        {'id': 'd', 'text': '放大率等於 v 除 u，十除三十，三分之一，所以像高二厘米。'}],
  beats=[
   ('a', [A('lens', 90, 340, 900, opt=CC),
          TEX(r'\frac{1}{u}+\frac{1}{v}=\frac{1}{f}', 330, 890, 84),
          S('凹透鏡：f = −15 cm', 300, 1030, 54, '#E2483D', '#fff', at='b@負十五', to='c-0.1', k='slam'),
          TEX(r'\frac{1}{30}+\frac{1}{v}=\frac{1}{-15}\ \Rightarrow\ v=-10\ \mathrm{cm}', 70, 1020, 58, at='c', to='d-0.1'),
          S('v 負 → 虛像（同一邊）', 220, 1170, 54, '#1F6FA8', '#fff', at='c@負號', to='d-0.1'),
          TEX(r'm=\frac{10}{30}=\frac{1}{3}\ \Rightarrow\ h_i=2.0\ \mathrm{cm}', 110, 1050, 62, fg='#A3271F', at='d')])],
  card=dict(hd='【列式】', rows=[('公式：', '1/u + 1/v = 1/f'), ('凹透鏡：', 'f = <em>−15 cm</em>'), ('結果：', 'v = −10 cm（虛像）'), ('放大率：', 'm = 1/3 → 像高 <em>2.0 cm</em>')])),

 dict(file='answer', tag='陷阱＋答案', short='答案', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '最常見陷阱：唔記得凹透鏡 f 係負數，計出正三十，變咗實像，成題錯晒。'},
        {'id': 'b', 'text': '答案：像喺透鏡前十厘米，同物體同一邊，高二厘米，虛像、正立、縮小。'},
        {'id': 'c', 'text': '記住，凹透鏡無論物體放邊，都只會出虛像、正立、縮小，所以望出去啲嘢都細咗。'}],
  beats=[
   ('a', [S('f 冇負號 → v = +30 cm ✗', 140, 380, 60, '#E2483D', '#fff', k='slam', r=-2, to='b-0.1'),
          BX('<h3>答案</h3>v = <em>−10 cm</em>：透鏡前 10 cm（同物體同一邊）<br>像高 <em>2.0 cm</em>｜虛像、正立、縮小', 50, 360, 980, style='font-size:46px', at='b'),
          A('lens', 90, 680, 900, opt=CC, at='b'),
          S('凹透鏡：永遠虛、正、縮小', 150, 1220, 58, '#2B2140', '#FFD84D', at='c@無論', k='slam', r=-2)])],
  card=dict(hd='【答案】', rows=[('位置：', 'v = −10 cm，透鏡前 10 cm'), ('像高：', '<em>2.0 cm</em>'), ('性質：', '虛、正、縮小'), ('陷阱：', '凹透鏡 <em>f 取負</em>')])),
]

V['ending'] = dict(
    say=['一，u 分之一加 v 分之一等於 f 分之一，實正虛負；', '二，凹透鏡 f 取負，v 負即係虛像；', '三，凹透鏡永遠虛像、正立、縮小。'],
    rows=[('1/u + 1/v = <em>1/f</em>', '實正虛負'),
          ('凹透鏡 <em>f 取負</em>', 'v 負 = 虛像，同物體同一邊'),
          ('凹透鏡：<em>虛、正、縮小</em>', '防盜眼、近視眼鏡')],
    els=[A('lens', 60, 1480, 460, opt=CC), TEX(r'\frac{1}{u}+\frac{1}{v}=\frac{1}{f}', 600, 1500, 56)])
