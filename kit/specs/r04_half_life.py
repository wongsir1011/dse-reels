# R4 半衰期｜格式：圖像判讀（放射現象和核能）
# 計算（Python 核對）：碘-131 T½ = 8.0 日；A₀ = 800 Bq → 8 日 400、16 日 200、24 日 100、32 日 50 ✓
#   40 日 = 5 個半衰期 → (½)⁵ = 1/32 ✓；碳-14 T½ = 5730 年；剩 1/4 → 2 × 5730 = 11 460 年 ✓
#   k = ln 2 ÷ T½ = 0.693 ÷ (8 × 86400) = 1.0 × 10⁻⁶ s⁻¹ ✓
#   本底示意：本底 30 計數／分；樣本 300 → 150（T½ = 8 日）；未減本底：330 → 180（唔係一半）✓
import math
AG = dict(x=[0, 40], y=[0, 900], xt=[0, 8, 16, 24, 32, 40], yt=[0, 100, 200, 400, 800], xl='t / 日', yl='A / Bq')
DECAY = [[t, round(800 * 0.5 ** (t / 8), 1)] for t in [i * 0.5 for i in range(81)]]
STEPS = [{'x': 8 * k, 'y': 800 / 2 ** k} for k in range(1, 4)]
BG_G = dict(x=[0, 40], y=[0, 360], xt=[0, 8, 16, 24, 32, 40], yt=[0, 30, 150, 300], xl='t / 日', yl='計數率 / min⁻¹')
RAW = [[t, round(30 + 300 * 0.5 ** (t / 8), 1)] for t in [i * 0.5 for i in range(81)]]
NET = [[t, round(300 * 0.5 ** (t / 8), 1)] for t in [i * 0.5 for i in range(81)]]

V = dict(slug='r04_half_life', title='半衰期', src='放射現象和核能', badge='DSE 物理',
         say_map={'T½': 'T 半', 'ln 2': 'L N 二', 'A = kN': 'A 等於 K N', 'N₀': 'N 零'})

V['opening'] = dict(
    bg=OPEN_BG, cover_sub='放射性物質幾時衰變完？',
    cues=[{'id': 'a', 'text': '放射性物質幾時先會衰變完？'},
          {'id': 'b', 'text': '答案係：永遠都唔會。'},
          {'id': 'c', 'text': '三招，一條片幫你睇明！'}],
    beats=[('a', [
        G(90, 380, 900, **AG, curves=[{'pts': DECAY}], draw=2.0, to='c-0.15'),
        S('永遠唔會！', 600, 460, 62, '#E2483D', '#fff', at='b@永遠', to='c-0.15', k='slam', r=4),
        TEX(r'N=N_0\left(\tfrac12\right)^{t/T_{1/2}}', 260, 1080, 70, at='c', keep=True),
    ])])

V['acts'] = [
 dict(file='read', tag='讀半衰期', short='讀圖', label='第一招', bg=BG[0], wipe=WP[0],
  cues=[{'id': 'a', 'text': '第一招，半衰期係放射性核子數目減到一半所需嘅時間，放射強度都同樣減半。'},
        {'id': 'b', 'text': '睇圖：由八百跌到四百用咗八日，四百跌到二百又係八日，'},
        {'id': 'c', 'text': '所以碘一三一嘅半衰期係八日。'},
        {'id': 'd', 'text': '每過一個半衰期剩一半，曲線永遠唔會去到零。'}],
  beats=[
   ('a', [G(90, 340, 900, **AG, curves=[{'pts': DECAY}], draw=1.4),
          G(90, 340, 900, **AG, bare=True, pts=[STEPS[0]], guides=[STEPS[0]], at='b@四百'),
          G(90, 340, 900, **AG, bare=True, pts=[STEPS[1]], guides=[STEPS[1]], at='b@二百'),
          S('T½ = 8 日', 380, 1040, 64, '#E2483D', '#fff', at='c@八日', k='slam'),
          S('永遠唔到零', 360, 1160, 58, '#2B2140', '#FFD84D', at='d@零')])],
  card=dict(hd='【讀半衰期】', rows=[('定義：', '減到<em>一半</em>所需時間'), ('碘-131：', 'T½ = 8 日'), ('讀法：', '揀一點，搵佢一半')])),

 dict(file='calc', tag='計剩幾多', short='計算', label='第二招', bg=BG[1], wipe=WP[1],
  cues=[{'id': 'a', 'text': '第二招，計剩幾多：剩餘量等於原本乘二分一嘅 t 除 T 次方。'},
        {'id': 'b', 'text': '四十日即係五個半衰期，剩三十二分之一。'},
        {'id': 'c', 'text': '碳年代測定：古木嘅碳十四放射強度只有生物嘅四分一，即係過咗兩個半衰期，一萬一千四百六十年。'},
        {'id': 'd', 'text': '放射強度 A 等於衰變常數 k 乘核子數 N，k 等於 ln 2 除半衰期。', 'say': '放射強度 A 等於衰變常數 K 乘核子數 N，K 等於 L N 二除半衰期。'}],
  beats=[
   ('a', [TEX(r'N=N_0\left(\tfrac12\right)^{t/T_{1/2}}', 260, 350, 76),
          TEX(r'\left(\tfrac12\right)^{40/8}=\left(\tfrac12\right)^5=\frac{1}{32}', 220, 540, 68, at='b'),
          TEX(r'\tfrac14=\left(\tfrac12\right)^2\Rightarrow t=2\times5730=11\,460\ \text{yr}', 70, 740, 50, at='c@四分一'),
          TEX(r'A=kN,\quad k=\frac{\ln 2}{T_{1/2}}', 260, 940, 70, fg='#A3271F', at='d')])],
  card=dict(hd='【計剩幾多】', rows=[('公式：', 'N = N₀(½)^(t/T½)'), ('碳年代：', '剩 1/4 → <em>2 個半衰期</em>'), ('放射強度：', 'A = kN，k = ln 2 ÷ T½')])),

 dict(file='trap', tag='避陷阱', short='陷阱', label='第三招', bg=BG[2], wipe=WP[2],
  cues=[{'id': 'a', 'text': '陷阱：實驗量到嘅計數率包括本底輻射。'},
        {'id': 'b', 'text': '一定要先減咗本底，先至用嚟搵半衰期，否則曲線會平喺本底嗰度，計錯半衰期。'},
        {'id': 'c', 'text': '仲有，半衰期同溫度、壓力、化學狀態都冇關，加熱都改變唔到。'}],
  beats=[
   ('a', [G(90, 340, 900, **BG_G, curves=[{'pts': RAW, 'color': '#8E96A8'}, {'pts': [[0, 30], [40, 30]], 'color': '#E2483D'}], draw=1.2),
          G(90, 340, 900, **BG_G, bare=True, curves=[{'pts': NET}], at='b@先減', draw=1.0),
          S('本底 = 30', 640, 650, 50, '#E2483D', '#fff', at='a@本底'),
          S('先減本底！', 360, 1050, 64, '#E2483D', '#fff', at='b@先減', k='slam', r=-2),
          S('溫度、壓力改變唔到 T½', 190, 1180, 54, '#2B2140', '#FFD84D', at='c@溫度')])],
  card=dict(hd='【陷阱】', rows=[('計數率：', '<em>先減本底</em>'), ('半衰期：', '唔受溫度、壓力影響'), ('曲線：', '永遠唔到零')])),
]

V['ending'] = dict(
    say=['一，半衰期係減到一半嘅時間；', '二，N 等於 N₀ 乘二分一嘅 t 除 T 次方；', '三，計半衰期前要先減本底。'],
    rows=[('T½：<em>減到一半</em>嘅時間', '永遠唔到零'),
          ('N = <em>N₀(½)^(t/T½)</em>', 'A = kN'),
          ('<em>先減本底</em>', '溫度改變唔到 T½')],
    els=[G(40, 1480, 460, **AG, curves=[{'pts': DECAY}]), TEX(r'N=N_0\left(\tfrac12\right)^{t/T_{1/2}}', 520, 1510, 48)])
