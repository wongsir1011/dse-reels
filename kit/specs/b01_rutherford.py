# B1 盧瑟福散射實驗｜格式：概念三幕（選修：原子世界）
# 定性（課程只要求描述結果、模型同局限）。dyn scatter：庫侖斥力數值積分，tan(θ/2) = d0/2b
#   d0 = 12 px：b = 2 → θ ≈ 143°（反彈）；b = 25 → θ ≈ 27°；b = 150 → θ ≈ 5°（幾乎直穿）✓
SC_ALL = {'w': 900, 'h': 700, 'bs': [-300, -230, -170, -120, -75, -40, -3, 18, 55, 95, 140, 190, 250, 310], 'stagger': 0.3}
SC_THREE = {'w': 900, 'h': 700, 'bs': [-200, 28, 2], 'stagger': 0.9}
PUD = {'w': 900, 'h': 700, 'mode': 'pudding', 'bs': [-200, -110, -30, 50, 130, 210], 'stagger': 0.3}

def apparatus():
    it = [{'t': 'arc', 'c': [450, 330], 'r': 270, 'a0': 0, 'a1': 359.9, 'color': '#8E96A8'}]
    it += [{'t': 'line', 'pts': [[440, 200], [460, 200], [460, 460], [440, 460]], 'close': True, 'fill': '#FFC93C', 'w': 4, 'color': '#B37A00'}]
    it += [{'t': 'line', 'pts': [[40, 290], [150, 290], [150, 370], [40, 370]], 'close': True, 'fill': '#AEB6C8', 'w': 5, 'color': INK}]
    it += [{'t': 'arrow', 'a': [160, 330], 'b': [420, 330], 'color': '#F2A600', 'w': 8}]
    it += [{'t': 'arc', 'c': [450, 330], 'r': 290, 'a0': -60, 'a1': 60, 'color': '#3FAE6B'}]
    it += [{'t': 'dot', 'c': [450 + 290 * 0.866, 330 - 145], 'r': 12, 'color': '#3FAE6B'}]
    it += text(95, 420, 'α 源', 40) + text(450, 510, '金箔', 40, '#B37A00') + text(760, 560, '熒光屏', 40, '#2B7A4B') + text(450, 640, '真空箱', 36, '#8E96A8')
    return it
APP = apparatus()
ATOM = nucleus(450, 300, 3, 3, 12) + orbit(450, 300, 330, 210) + electron(780, 300) + electron(120, 300) + electron(450, 90) + electron(450, 510)

RAIN = ['#7B3FD8', '#4A55E0', '#3F8BE0', '#3FC0D8', '#3FD08B', '#8BD83F', '#D8D83F', '#F2B23F', '#F27A3F', '#E2483D']
LX = lambda lam: round(60 + (lam - 400) / 300 * 780, 1)
LC = lambda lam: RAIN[max(0, min(9, int((lam - 400) / 30)))]
H_LINES = (410, 434, 486, 656)
def band(y, mode, lams=(), lab=None, h=90):
    it = []
    if mode == 'emit':
        it.append({'t': 'line', 'pts': [[60, y], [840, y], [840, y + h], [60, y + h]], 'close': True, 'w': 0, 'fill': '#1E1A2E'})
    else:
        it += [{'t': 'line', 'pts': [[60 + i * 13, y], [73 + i * 13, y], [73 + i * 13, y + h], [60 + i * 13, y + h]], 'close': True, 'w': 0,
                'fill': RAIN[min(9, i // 6)]} for i in range(60)]
    for lam in lams:
        it.append({'t': 'line', 'pts': [[LX(lam), y], [LX(lam), y + h]], 'w': 9, 'color': LC(lam) if mode == 'emit' else '#1E1A2E'})
    if lab: it += text(450, y + h + 50, lab, 40)
    return it
SPEC_LINES = band(30, 'cont', lab='古典預測：連續光譜') + [{'t': 'line', 'pts': [[60, 20], [840, 130]], 'w': 8, 'color': '#E2483D'}, {'t': 'line', 'pts': [[60, 130], [840, 20]], 'w': 8, 'color': '#E2483D'}] + \
    band(230, 'emit', H_LINES, '實際：線光譜')

V = dict(slug='b01_rutherford', title='盧瑟福散射實驗', src='原子世界', badge='DSE 物理 選修',
         say_map={'α': 'alpha'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='原子係實心定空心？',
    cues=[{'id': 'a', 'text': '原子入面究竟係實心定係空心？'},
          {'id': 'b', 'text': '用 α 粒子射一塊金箔就知！'},
          {'id': 'c', 'text': '由實驗到模型，一條片幫你睇明盧瑟福散射。'}],
    beats=[('a', [
        DYN('scatter', 90, 380, 900, 700, PUD, to='c-0.15'),
        S('實心？空心？', 330, 1110, 66, '#E2483D', '#fff', at='a@實心', to='c-0.15', k='slam', r=-3),
        S('α → 金箔', 380, 1080, 76, '#2B2140', '#FFD84D', at='c', keep=True, k='zoom'),
    ])])

V['acts'] = [
 dict(file='result', tag='實驗結果', short='結果', label='第一幕', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '盧瑟福用 α 粒子射向好薄嘅金箔，周圍放熒光屏數閃光。'},
        {'id': 'b', 'text': '結果：大部分 α 粒子直穿過去；'},
        {'id': 'c', 'text': '少數偏轉；'},
        {'id': 'd', 'text': '極少數，大約幾千粒先有一粒，會反彈番轉頭。'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=680, bare=True, items=APP, to='b-0.1'),
          DYN('scatter', 90, 340, 900, 700, SC_ALL, at='b'),
          S('大部分：直穿', 120, 1080, 56, '#3FAE6B', '#fff', at='b@直穿'),
          S('少數：偏轉', 560, 1080, 56, '#F2A600', '#2B2140', at='c'),
          S('極少數：反彈', 330, 1200, 60, '#E2483D', '#fff', at='d@反彈', k='slam')])],
  card=dict(hd='【實驗結果】', rows=[('大部分：', '<em>直穿</em>'), ('少數：', '偏轉'), ('極少數：', '<em>反彈</em>（約幾千分之一）')])),

 dict(file='model', tag='盧瑟福模型', short='模型', label='第二幕', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '直穿代表原子大部分係空嘅。'},
        {'id': 'b', 'text': '反彈代表正電荷同幾乎全部質量集中喺一個好細嘅核，'},
        {'id': 'c', 'text': 'α 粒子正面撞埋去，俾好強嘅斥力彈番轉頭。'},
        {'id': 'd', 'text': '所以盧瑟福提出：電子圍住細小嘅原子核轉。'}],
  beats=[
   ('a', [DYN('scatter', 90, 340, 900, 700, SC_THREE, to='d-0.1'),
          S('原子大部分係空', 280, 1080, 58, '#3FAE6B', '#fff', at='a@空', to='d-0.1'),
          S('核：細、正電、集中質量', 190, 1190, 56, '#E2483D', '#fff', at='b@集中', to='d-0.1'),
          D(90, 360, 900, w=900, h=600, bare=True, items=ATOM, at='d'),
          S('電子圍住核轉', 320, 1100, 60, '#4A6FD8', '#fff', at='d@圍住', k='slam')])],
  card=dict(hd='【盧瑟福模型】', rows=[('空間：', '原子<em>大部分係空</em>'), ('核：', '細、帶正電、<em>集中質量</em>'), ('電子：', '圍住核轉')])),

 dict(file='limit', tag='模型局限', short='局限', label='第三幕', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '但呢個模型有兩個問題。'},
        {'id': 'b', 'text': '第一，電子做圓周運動有加速度，按古典理論會不停輻射能量，螺旋式跌入核，原子就唔穩定。'},
        {'id': 'c', 'text': '第二，佢解釋唔到點解原子只會發出某幾種波長，即係線光譜。'},
        {'id': 'd', 'text': '呢兩個問題，就要靠玻爾模型解決。'}],
  beats=[
   ('a', [S('兩個問題', 380, 360, 64, '#2B2140', '#FFD84D', k='slam', to='b-0.1'),
          DYN('spiral', 190, 380, 700, 700, {'w': 800, 'h': 800, 'R': 330, 'T': 5.5, 'turns': 7}, at='b', to='c-0.1'),
          S('加速電子會輻射 → 跌入核', 170, 1130, 54, '#E2483D', '#fff', at='b@螺旋', to='c-0.1'),
          D(90, 420, 900, w=900, h=420, bare=True, at='c', items=SPEC_LINES),
          S('→ 玻爾模型', 370, 1080, 64, '#5B3FA8', '#fff', at='d@玻爾', k='slam')])],
  card=dict(hd='【局限】', rows=[('一：', '加速電子會輻射 → <em>跌入核</em>'), ('二：', '解釋唔到<em>線光譜</em>'), ('出路：', '玻爾模型')])),
]

V['ending'] = dict(
    say=['一，大部分直穿、少數偏轉、極少數反彈；', '二，原子大部分係空，核細而集中質量；', '三，解釋唔到原子穩定同線光譜。'],
    rows=[('大部分<em>直穿</em>，極少數<em>反彈</em>', '少數偏轉'),
          ('原子大部分係空', '核：<em>細、正電、集中質量</em>'),
          ('局限：<em>原子穩定</em>、<em>線光譜</em>', '→ 玻爾模型')],
    els=[DYN('scatter', 40, 1480, 480, 373, SC_THREE), D(560, 1500, 460, w=900, h=900, bare=True, items=ATOM)])
