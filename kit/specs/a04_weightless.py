# A4 軌道運動與失重｜格式：常見錯誤（選修：天文和航天科學）
# 計算（Python 核對）：h = 400 km → r = 6.37e6 + 4.0e5 = 6.77 × 10⁶ m
#   g = GM/r² = 8.69 m s⁻²（地面 9.81 嘅 89%）✓；v = √(GM/r) = 7.67 × 10³ m s⁻¹ ✓；T = 2πr/v = 92 min ✓
import math
ORB = {'w': 800, 'h': 800, 'Rp': 250, 'rp': 330, 'T': 6, 'force': True, 'vel': True, 'label': '太空站'}
def cannon():
    it = [{'t': 'dot', 'c': [450, 560], 'r': 330, 'color': '#4A8BD8'}, {'t': 'line', 'pts': [[430, 230], [470, 230], [470, 190], [430, 190]], 'close': True, 'fill': '#5A5F73', 'w': 4, 'color': '#2B2140'}]
    for k, col in ((0.35, '#8E96A8'), (0.6, '#C9A6F0'), (1.0, '#E2483D')):
        pts = []
        for i in range(60):
            t = i / 59
            if k < 1:
                x = 450 + 420 * k * t; y = 210 + 300 * t * t
                if math.hypot(x - 450, y - 560) < 330: break
            else:
                a = math.pi / 2 - 2 * math.pi * 0.9 * t; x = 450 + 350 * math.cos(a); y = 560 - 350 * math.sin(a)
            pts.append([round(x, 1), round(y, 1)])
        it.append({'t': 'line', 'pts': pts, 'w': 6, 'color': col, 'dash': k < 1})
    return it + text(450, 120, '射得夠快：一路跌，一路繞', 46, '#A3271F')
CAN = cannon()

V = dict(slug='a04_weightless', title='軌道運動與失重', src='天文和航天科學', badge='DSE 物理 選修',
         say_map={'√(GM/r)': '根號 G M 除 r', 'GM': 'G M'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='太空冇引力？',
    cues=[{'id': 'a', 'text': '太空人浮喺太空站，係咪因為上面冇引力？'},
          {'id': 'b', 'text': '三個常見錯誤，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        DYN('orbit', 140, 350, 800, 800, dict(ORB, force=False, vel=False), to='c-0.15'),
        S('冇引力？', 380, 1170, 64, '#E2483D', '#fff', at='a@冇引力', to='c-0.15', k='slam', r=-3),
    ])])

V['acts'] = [
 dict(file='myth1', tag='太空冇引力？', short='錯誤一', label='錯誤一', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '以為太空冇引力？'},
        {'id': 'b', 'text': '國際太空站離地面四百公里，嗰度嘅引力加速度仲有八點六九米每二次方秒，大約係地面嘅百分之八十九。'},
        {'id': 'c', 'text': '如果冇引力，太空站早就飛走咗。'}],
  beats=[
   ('a', [S('✗ 太空冇引力', 300, 360, 62, '#8E96A8', '#fff', k='slam', to='b-0.1'),
          DYN('orbit', 140, 330, 800, 800, dict(ORB, vel=False), at='b'),
          TEX(r'g=\frac{GM}{r^2}=8.69\ \mathrm{m\,s^{-2}}', 188, 1150, 80, fg='#A3271F', at='b@八點六九'),
          S('約地面 89%', 380, 1260, 60, '#2B2140', '#FFD84D', at='c', k='slam')])],
  card=dict(hd='【錯誤一】', rows=[('以為：', '太空冇引力'), ('其實：', '太空站高度 g ≈ <em>8.7 m s⁻²</em>'), ('比例：', '約係地面 <em>89%</em>')])),

 dict(file='myth2', tag='失重 = 冇重量？', short='錯誤二', label='錯誤二', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '以為失重即係冇重量？'},
        {'id': 'b', 'text': '其實太空站同太空人都喺度自由下墜，只係佢哋向前行得夠快，跌落嘅同時地面都彎走咗，所以一路跌一路繞地球。'},
        {'id': 'c', 'text': '引力加速度同質量無關，太空人同太空站加速度一樣，地板唔使推佢，所以感覺失重，叫表觀失重。'}],
  beats=[
   ('a', [S('✗ 失重 = 冇重量', 280, 360, 62, '#8E96A8', '#fff', k='slam', to='b-0.1'),
          D(90, 360, 900, w=900, h=900, bare=True, items=CAN, at='b', draw=2.5),
          S('加速度同質量無關', 260, 1100, 58, '#5B3FA8', '#fff', at='c@無關'),
          S('表觀失重', 380, 1220, 60, '#2B2140', '#FFD84D', at='c@表觀', k='slam')])],
  card=dict(hd='【錯誤二】', rows=[('以為：', '失重即冇重量'), ('其實：', '一齊<em>自由下墜</em>'), ('原因：', '加速度同質量無關'), ('所以：', '地板唔使推 → <em>表觀失重</em>')])),

 dict(file='myth3', tag='要引擎推？', short='錯誤三', label='錯誤三', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '以為衛星要引擎一直推？其實引力啱啱好提供向心力就得。'},
        {'id': 'b', 'text': '由 GMm 除 r 平方等於 mv 平方除 r，得到 v 等於根號 GM 除 r，同衛星質量無關。',
         'say': '由 G M m 除 r 平方，等於 m v 平方除 r，得到 v 等於根號 G M 除 r，同衛星質量無關。'},
        {'id': 'c', 'text': '太空站速度大約每秒七點六七公里，九十二分鐘繞地球一圈。'},
        {'id': 'd', 'text': '軌道越高，速度越慢。'}],
  beats=[
   ('a', [S('✗ 要引擎一直推', 290, 350, 60, '#8E96A8', '#fff', k='slam', to='a@其實'),
          S('引力 = 向心力', 320, 350, 62, '#3FAE6B', '#fff', at='a@其實', k='slam'),
          TEX(r'\frac{GMm}{r^2}=\frac{mv^2}{r}\Rightarrow v=\sqrt{\frac{GM}{r}}', 170, 520, 68, at='b'),
          TEX(r'v=7.67\ \mathrm{km\,s^{-1}},\quad T=92\ \mathrm{min}', 170, 780, 62, fg='#A3271F', at='c'),
          S('軌道越高 → 越慢', 300, 960, 62, '#2B2140', '#FFD84D', at='d', k='slam', r=-2)])],
  card=dict(hd='【錯誤三】', rows=[('以為：', '要引擎推住'), ('其實：', '引力 = 向心力'), ('速度：', 'v = √(GM/r)，同衛星質量無關'), ('太空站：', '7.67 km s⁻¹，92 分鐘一圈')])),
]

V['ending'] = dict(
    say=['一，太空站高度引力仲有地面九成；', '二，失重係因為一齊自由下墜；', '三，v 等於根號 GM 除 r，軌道越高越慢。'],
    rows=[('太空站：g 仲有<em>約 89%</em>', '唔係冇引力'),
          ('一齊<em>自由下墜</em>', '表觀失重'),
          ('v = <em>√(GM/r)</em>', '軌道越高越慢')],
    els=[DYN('orbit', 40, 1460, 440, 440, ORB), TEX(r'v=\sqrt{\frac{GM}{r}}', 570, 1520, 77)])
