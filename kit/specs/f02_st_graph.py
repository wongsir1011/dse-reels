# F2 s-t 圖｜格式：圖像判讀（力和運動 → 位置和移動）
# 例子數據：0–4 s 由 0 行到 8 m；4–6 s 停喺 8 m；6–10 s 行番去 0 m。
#   斜率：8/4 = 2 m s⁻¹ ✓；(0−8)/4 = −2 m s⁻¹ ✓；總距離 8 + 8 = 16 m ✓；位移 0 ✓
#   曲線例子 s = t²/4：t = 2 s 時 s = 1 m，切線斜率 = t/2 = 1 m s⁻¹，切線 s = t − 1 ✓
#   相遇例子：A s = t、B s = 10 − t → t = 5 s、s = 5 m ✓
ST = dict(x=[0, 10], y=[0, 10], xt=[0, 2, 4, 6, 8, 10], yt=[0, 2, 4, 6, 8, 10], xl='t / s', yl='s / m')
CURVE = [[0, 0], [4, 8], [6, 8], [10, 0]]
GX, GY, GW = 60, 330, 960
MINI = dict(x=[0, 4], y=[0, 4], xt=[], yt=[], xl='t', yl='s')

V = dict(slug='f02_st_graph', title='s-t 圖', src='力和運動', badge='DSE 物理',
         say_map={'s-t': 'S T ', 'v-t': 'V T '})

V['opening'] = dict(
    bg='linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)',
    cues=[{'id': 'a', 'text': 's-t 圖點樣一眼睇出速度？'},
          {'id': 'b', 'text': '兩招：睇斜率、睇形狀，再避開三個陷阱！'},
          {'id': 'c', 'text': '三步，一條片幫你睇明！'}],
    beats=[('a', [
        G(GX, 330, GW, **ST, curves=[{'pts': CURVE}], draw=1.8, to='c-0.15'),
        TX('？', 860, 300, 160, at='a@速度', to='b', r=12, m=['sway']),
        S('斜率？', 120, 1080, 64, '#E2483D', '#fff', at='b@斜率', to='c-0.15', k='slam', r=-5),
        S('形狀？', 420, 1080, 64, '#4A6FD8', '#fff', at='b@形狀', to='c-0.15', k='slam', r=4),
        S('陷阱 ×3', 720, 1080, 64, '#2B2140', '#FFD84D', at='b@陷阱', to='c-0.15', k='slam', r=-3),
        PER(400, 1040, 280, hat='short', robe='#4A7BC8', face='grin', at='c', keep=True, m=['bob']),
    ])])

V['acts'] = [
 dict(file='slope', tag='睇斜率', short='斜率', label='第一招', bg='linear-gradient(180deg,#DFF5EA 0%,#FFF8E6 100%)', wipe='#2B7A4B',
  cues=[{'id': 'a', 'text': '第一招，睇斜率。s-t 圖嘅斜率，就係速度。'},
        {'id': 'b', 'text': '頭四秒行咗八米，八除四，即係二米每秒；'},
        {'id': 'c', 'text': '最後四秒條線向下斜，斜率係負二，即係向反方向行番轉頭。'}],
  beats=[
   ('a', [G(GX, GY, GW, **ST, curves=[{'pts': CURVE}], draw=1.4),
          S('斜率 ＝ 速度', 320, 1090, 72, '#3FAE6B', '#fff', at='a@就係', k='slam', r=-3)]),
   ('b', [G(GX, GY, GW, **ST, curves=[{'pts': CURVE}]),
          G(GX, GY, GW, **ST, bare=True, fill=[{'pts': [[0, 0], [4, 0], [4, 8]], 'color': '#3FAE6B', 'op': .35}],
            labels=[{'x': 2.6, 'y': 0.8, 'text': 'Δt = 4 s'}, {'x': 5.3, 'y': 4.5, 'text': 'Δs = 8 m'}], at='b@四秒'),
          PER(60, 1050, 200, hat='short', robe='#4A7BC8', mv=[[440, 0, 'b', 2.4]], m=['bob'], to='b@八除四'),
          TEX(r'v=\frac{\Delta s}{\Delta t}=\frac{8}{4}=2\ \mathrm{m\,s^{-1}}', 150, 1060, 74, at='b@八除四')]),
   ('c', [G(GX, GY, GW, **ST, curves=[{'pts': CURVE}]),
          G(GX, GY, GW, **ST, bare=True, fill=[{'pts': [[6, 0], [6, 8], [10, 0]], 'color': '#E2483D', 'op': .35}],
            labels=[{'x': 7.4, 'y': 9.2, 'text': 'v = −2 m s⁻¹', 'color': '#E2483D'}], at='c@向下斜'),
          PER(860, 1060, 180, hat='short', robe='#4A7BC8', flip=True, mv=[[-300, 0, 'c@反方向', 2.2]], m=['bob']),
          S('向下斜 ＝ 反方向', 50, 1100, 62, '#E2483D', '#fff', at='c@反方向', k='slam', r=3)])],
  card=dict(hd='【睇斜率】', rows=[('s-t 圖斜率：', '＝ <em>速度 v</em>'), ('正斜率：', '向前行'),
                                  ('負斜率：', '向反方向行'), ('呢題：', '8 ÷ 4 = <em>2 m s⁻¹</em>')])),

 dict(file='shape', tag='睇形狀', short='形狀', label='第二招', bg='linear-gradient(180deg,#DCE4FF 0%,#FFF8E6 100%)', wipe='#2C4594',
  cues=[{'id': 'a', 'text': '第二招，睇形狀。水平線，即係位置冇變，靜止；'},
        {'id': 'b', 'text': '斜直線係勻速；'},
        {'id': 'c', 'text': '曲線就係變速，越彎越斜，即係越行越快。'},
        {'id': 'd', 'text': '曲線上某一點嘅速度，要睇切線嘅斜率。'}],
  beats=[
   ('a', [G(30, 480, 320, **MINI, curves=[{'pts': [[0, 2.5], [4, 2.5]], 'color': '#F2A600'}], draw=0.8),
          S('靜止', 110, 790, 60, '#F2A600', '#fff', at='a@靜止', k='slam'),
          G(380, 480, 320, **MINI, curves=[{'pts': [[0, 0.3], [4, 3.6]], 'color': '#4A6FD8'}], draw=0.8, at='b'),
          S('勻速', 460, 790, 60, '#4A6FD8', '#fff', at='b@勻速', k='slam'),
          G(730, 480, 320, **MINI, curves=[{'fn': 'x*x/4.5'}], draw=0.8, at='c'),
          S('變速', 810, 790, 60, '#E2483D', '#fff', at='c@變速', k='slam'),
          S('越彎越斜 ＝ 越行越快', 160, 1020, 66, '#2B2140', '#FFD84D', at='c@越彎', k='slam', r=-2)]),
   ('d', [G(90, 360, 900, x=[0, 4], y=[0, 4], xt=[0, 1, 2, 3, 4], yt=[0, 1, 2, 3, 4], xl='t / s', yl='s / m',
            curves=[{'fn': 'x*x/4'}], pts=[{'x': 2, 'y': 1, 'label': '某一點'}]),
          G(90, 360, 900, x=[0, 4], y=[0, 4], bare=True, curves=[{'pts': [[1, 0], [4, 3]], 'color': '#4A6FD8', 'dash': True}], draw=0.9, at='d@切線'),
          S('瞬時速度 ＝ 切線斜率', 170, 1100, 66, '#4A6FD8', '#fff', at='d@斜率', k='slam', r=-2)])],
  card=dict(hd='【睇形狀】', rows=[('水平線：', '靜止'), ('斜直線：', '勻速'), ('曲線：', '變速（越斜越快）'),
                                  ('瞬時速度：', '<em>切線斜率</em>')])),

 dict(file='traps', tag='避陷阱', short='陷阱', label='第三招', bg='linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)', wipe='#A3271F',
  cues=[{'id': 'a', 'text': '第三招，避陷阱。第一，s-t 圖唔係路線圖，佢畫嘅係位置點樣隨時間變。'},
        {'id': 'b', 'text': '第二，兩條線相交，代表兩件物體同一時間喺同一位置，即係相遇。'},
        {'id': 'c', 'text': '第三，呢個人總共行咗十六米，但最後番到原點，位移係零。'}],
  beats=[
   ('a', [G(GX, GY, GW, **ST, curves=[{'pts': CURVE}]),
          S('行山路線？', 680, 420, 52, '#2B2140', '#fff', at='a@路線圖', r=4), A('cross', 760, 500, 150, at='a@唔係', k='slam'),
          S('s-t 圖 ≠ 路線圖', 250, 1090, 70, '#E2483D', '#fff', at='a@唔係', k='slam', r=-3)]),
   ('b', [G(GX, GY, GW, **ST, curves=[{'pts': [[0, 0], [10, 10]], 'color': '#4A6FD8'},
                                      {'pts': [[0, 10], [10, 0]], 'color': '#3FAE6B'}], draw=1.0,
            labels=[{'x': 8.6, 'y': 7.4, 'text': 'A', 'color': '#4A6FD8', 'fs': 44}, {'x': 1.4, 'y': 7.4, 'text': 'B', 'color': '#3FAE6B', 'fs': 44}]),
          G(GX, GY, GW, **ST, bare=True, pts=[{'x': 5, 'y': 5, 'label': '相遇', 'color': '#FFD84D'}], at='b@相交'),
          A('star', 410, 600, 110, at='b@相遇', k='slam', m=['spin']),
          S('兩線相交 ＝ 相遇', 270, 1090, 70, '#3FAE6B', '#fff', at='b@相遇', k='slam', r=2)]),
   ('c', [G(GX, GY, GW, **ST, curves=[{'pts': CURVE}],
            labels=[{'x': 1.3, 'y': 5.6, 'text': '去 8 m'}, {'x': 8.9, 'y': 5.6, 'text': '番 8 m'}]),
          S('總距離 ＝ 16 m', 90, 1090, 62, '#4A6FD8', '#fff', at='c@十六米', k='slam', r=-3),
          S('位移 ＝ 0', 640, 1090, 62, '#E2483D', '#fff', at='c@位移', k='slam', r=3)])],
  card=dict(hd='【三大陷阱】', rows=[('陷阱一：', 's-t 圖 ≠ 路線圖'), ('陷阱二：', '兩線相交 ＝ <em>相遇</em>'),
                                    ('陷阱三：', '總距離 16 m，<em>位移 0</em>')])),
]

V['ending'] = dict(
    say=['一，s-t 圖斜率係速度；', '二，水平靜止、直線勻速、曲線變速；', '三，相交即係相遇，距離唔等於位移。'],
    rows=[('斜率 ＝ <em>速度</em>', 'v = Δs ÷ Δt，負斜率即反方向'),
          ('睇形狀', '水平 ＝ 靜止；直線 ＝ 勻速；曲線 ＝ 變速'),
          ('相交 ＝ <em>相遇</em>', '總距離 16 m ≠ 位移 0')],
    els=[PER(60, 1520, 220, hat='short', robe='#4A7BC8', face='grin', m=['bob']),
         G(700, 1470, 320, **ST, curves=[{'pts': CURVE}])])
