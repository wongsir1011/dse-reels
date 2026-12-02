# A8 多普勒效應、暗物質與宇宙膨脹｜格式：60 秒例題（選修：天文和航天科學）
# 計算（Python 核對）：Hα λ₀ = 656.3 nm，觀測 657.6 nm → v = (1.3 ÷ 656.3) × 3.00e8 = 5.9 × 10⁵ m s⁻¹（紅移，遠離）✓
#   徑向速度曲線：v_max = 30 km s⁻¹，T = 1.00 年 = 3.156e7 s → r = vT/2π = 1.5 × 10¹¹ m ✓
import math
def spectrum(shift=0, y=60, lab=None):
    it = [{'t': 'line', 'pts': [[60 + i * 13, y], [73 + i * 13, y], [73 + i * 13, y + 90], [60 + i * 13, y + 90]], 'close': True, 'w': 0,
           'fill': ['#7B3FD8', '#4A55E0', '#3F8BE0', '#3FC0D8', '#3FD08B', '#8BD83F', '#D8D83F', '#F2B23F', '#F27A3F', '#E2483D'][min(9, i // 6)]} for i in range(60)]
    for x in (240, 430, 690):
        it.append({'t': 'line', 'pts': [[x + shift, y], [x + shift, y + 90]], 'w': 7, 'color': '#1E1A2E'})
    if lab: it += text(450, y + 140, lab, 40)
    return it
SPEC = spectrum(0, 60, '實驗室（靜止）') + spectrum(50, 260, '遠離：紅移（λ 變長）')
SPEC2 = spectrum(0, 60, '實驗室（靜止）') + spectrum(-50, 260, '靠近：藍移（λ 變短）')
RV = dict(x=[0, 2], y=[-40, 40], xt=[0, 0.5, 1, 1.5, 2], yt=[-30, 0, 30], xl='t / 年', yl='v / km s⁻¹')
RVC = [[round(t, 3), round(30 * math.sin(2 * math.pi * t), 2)] for t in [i * 0.02 for i in range(101)]]
ROT = dict(x=[0, 50], y=[0, 300], xt=[0, 10, 20, 30, 40, 50], yt=[0, 100, 200, 300], xl='距中心 / kly', yl='v / km s⁻¹')
EXP = [[r, round(220 * min(1, r / 8) * (1 if r <= 8 else (8 / r) ** 0.5), 1)] for r in [i * 0.5 for i in range(101)]]
OBS = [[r, round(220 * min(1, r / 8) * (1 if r <= 8 else 1.02), 1)] for r in [i * 0.5 for i in range(101)]]

V = dict(slug='a08_doppler', title='多普勒效應、暗物質與宇宙膨脹', src='天文和航天科學', badge='DSE 物理 選修',
         say_map={'Δλ': 'delta lambda', 'λ₀': 'lambda 零', 'Hα': 'H alpha', 'vT': 'V T', '2π': '2 pi'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='星光都會「變色」？',
    cues=[{'id': 'a', 'text': '救護車經過會變聲，星光原來都會變色？'},
          {'id': 'b', 'text': '題目、列式、意義，'},
          {'id': 'c', 'text': '一條片幫你睇明！'}],
    beats=[('a', [
        D(90, 420, 900, w=900, h=440, bare=True, items=SPEC, to='c-0.15'),
        S('變色？', 420, 940, 64, '#E2483D', '#fff', at='a@變色', to='c-0.15', k='slam', r=-3),
        TEX(r'\frac{\Delta\lambda}{\lambda_0}=\frac{v}{c}', 340, 1020, 100, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='question', tag='題目同公式', short='公式', label='第一步', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一步，光源向住我哋行，波長變短，叫藍移；遠離我哋，波長變長，叫紅移。'},
        {'id': 'b', 'text': '速度遠細過光速時，波長變化除原本波長，等於徑向速度除光速。'},
        {'id': 'c', 'text': '題目：氫線原本六百五十六點三納米，觀測到六百五十七點六納米，星體行緊幾快？'}],
  beats=[
   ('a', [D(90, 340, 900, w=900, h=440, bare=True, items=SPEC2, to='a@遠離'),
          D(90, 340, 900, w=900, h=440, bare=True, items=SPEC, at='a@遠離', to='c-0.1'),
          TEX(r'\frac{\Delta\lambda}{\lambda_0}=\frac{v}{c}\quad(v\ll c)', 270, 850, 72, at='b'),
          BX('<h3>題目</h3>氫 Hα 線靜止波長 <em>656.3 nm</em>，觀測到 <em>657.6 nm</em>。求星體徑向速度。', 50, 820, 980, style='font-size:44px', at='c')])],
  card=dict(hd='【多普勒效應】', rows=[('公式：', 'Δλ ÷ λ₀ = v ÷ c'), ('靠近：', '藍移（λ 短）'), ('遠離：', '<em>紅移</em>（λ 長）'), ('v：', '徑向速度（沿視線）')])),

 dict(file='solve', tag='列式', short='列式', label='第二步', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二步，波長變長一點三納米，係紅移。'},
        {'id': 'b', 'text': 'v 等於一點三除六百五十六點三，乘光速，大約五點九乘十嘅五次方米每秒，遠離緊我哋。'},
        {'id': 'c', 'text': '如果細天體繞住大天體轉，而我哋喺軌道平面睇，徑向速度會好似正弦波咁變。'},
        {'id': 'd', 'text': '由最大速度同週期，r 等於 vT 除 2π：三十公里每秒、一年，就係一點五乘十嘅十一次方米，啱啱係地球軌道。',
         'say': '由最大速度同週期，r 等於 V T 除 2 pi：三十公里每秒、一年，就係一點五乘十嘅十一次方米，啱啱係地球軌道。'}],
  beats=[
   ('a', [TEX(r'v=\frac{1.3}{656.3}\times3.00\times10^8=5.9\times10^5\ \mathrm{m\,s^{-1}}', 60, 360, 52, fg='#A3271F', at='b'),
          S('紅移 → 遠離', 360, 500, 58, '#E2483D', '#fff', at='a@紅移'),
          G(90, 620, 900, **RV, curves=[{'pts': RVC}], draw=1.6, at='c', pts=[{'x': 0.25, 'y': 30, 'label': '最大 30'}]),
          TEX(r'r=\frac{vT}{2\pi}=\frac{(3.0\times10^4)(3.16\times10^7)}{2\pi}=1.5\times10^{11}\ \mathrm{m}', 40, 1290, 44, at='d')])],
  card=dict(hd='【列式】', rows=[('速度：', 'v = <em>5.9 × 10⁵ m s⁻¹</em>（遠離）'), ('徑向速度曲線：', '讀 v<sub>max</sub>、T'), ('軌道半徑：', '<em>r = vT ÷ 2π</em>')])),

 dict(file='meaning', tag='暗物質同膨脹', short='意義', label='第三步', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '第三步，兩個重要結論。量度星系入面恆星嘅速度，外圍嘅星應該轉得慢啲，'},
        {'id': 'b', 'text': '但係觀測到速度保持差唔多，即係有大量睇唔到嘅質量，叫暗物質。'},
        {'id': 'c', 'text': '另外，幾乎所有遙遠星系都紅移，而且越遠嘅離開得越快，顯示宇宙正在膨脹。'},
        {'id': 'd', 'text': '陷阱：多普勒只量到沿視線方向嘅速度。'}],
  beats=[
   ('a', [G(90, 340, 900, **ROT, curves=[{'pts': EXP, 'color': '#8E96A8'}], draw=1.2,
            labels=[{'x': 38, 'y': 115, 'text': '預期'}]),
          G(90, 340, 900, **ROT, bare=True, curves=[{'pts': OBS}], draw=1.2, at='b', labels=[{'x': 38, 'y': 250, 'text': '觀測'}]),
          S('平坦 → 暗物質', 340, 1040, 62, '#5B3FA8', '#fff', at='b@暗物質', k='slam'),
          S('越遠越快紅移 → 宇宙膨脹', 170, 1160, 56, '#E2483D', '#fff', at='c@膨脹', k='slam'),
          S('只量到徑向速度', 320, 1270, 54, '#2B2140', '#FFD84D', at='d')])],
  card=dict(hd='【意義】', rows=[('自轉曲線：', '平坦 → <em>暗物質</em>'), ('遙遠星系：', '紅移 → <em>宇宙膨脹</em>'), ('陷阱：', '只量到徑向速度')])),
]

V['ending'] = dict(
    say=['一，Δλ 除 λ₀ 等於 v 除 c，紅移即遠離；', '二，徑向速度曲線，r 等於 vT 除 2π；', '三，自轉曲線平坦指向暗物質，紅移顯示宇宙膨脹。'],
    rows=[('Δλ ÷ λ₀ = <em>v ÷ c</em>', '紅移 = 遠離'),
          ('r = <em>vT ÷ 2π</em>', '由徑向速度曲線讀 v、T'),
          ('平坦 → <em>暗物質</em>；紅移 → <em>膨脹</em>', '')],
    els=[D(40, 1480, 460, w=900, h=440, bare=True, items=SPEC), G(540, 1470, 460, **ROT, curves=[{'pts': EXP, 'color': '#8E96A8'}, {'pts': OBS}])])
