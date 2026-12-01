#!/usr/bin/env python3
"""由 spec 生成 YouTube 標題／描述／標籤 → videos_<batch>.json（交 upload_youtube.py 用）。
用法：python3 youtube/make_meta.py F1-F10      （喺 kit/ 入面行；新一批就改 BATCHES）"""
import importlib.util, json, re, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SITE = 'https://wongsir1011.github.io/dse-physics/'
CHAPTER = {'F': '必修「力和運動」', 'H': '必修「熱和氣體」', 'W': '必修「波動」', 'E': '必修「電和磁」', 'R': '必修「放射現象和核能」',
           'A': '選修「天文和航天科學」', 'B': '選修「原子世界」', 'N': '選修「能量和能源的使用」', 'M': '選修「醫學物理」'}
BATCHES = {
    'F1-F10': [('F1', 'f01_scalar_vector', '跑一圈，位移係零？'), ('F2', 'f02_st_graph', '點樣一眼睇出速度？'),
               ('F3', 'vt_graph', '斜率、面積點樣睇？'), ('F4', 'f04_suvat', '四條公式點揀？'),
               ('F5', 'f05_vertical_throw', '最高點 a = 0？'), ('F6', 'f06_inertia', '巴士急煞點解向前衝？'),
               ('F7', 'f07_newton2', 'F = ma 個 F 係咩力？'), ('F8', 'f08_newton3', '作用反作用會抵消？'),
               ('F9', 'f09_incline', 'sin 定 cos？'), ('F10', 'f10_friction_fbd', '推唔郁，摩擦力有幾大？')],
    'F11-F18': [('F11', 'f11_moments', '門柄點解唔裝喺門鉸隔籬？'), ('F12', 'f12_work_energy_power', '拖喼做咗幾多功？'),
                ('F13', 'f13_energy_conservation', '滑梯彎定直，速率一樣？'), ('F14', 'f14_momentum_impulse', '氣袋點樣救命？'),
                ('F15', 'f15_collisions', '動量守恆，動能呢？'), ('F16', 'f16_projectile', '水平拋同直跌，邊個先落地？'),
                ('F17', 'f17_circular_motion', '速率唔變，有冇加速度？'), ('F18', 'f18_gravitation', '太空站點解唔會跌落嚟？')],
    'H1-H8': [('H1', 'h01_temperature_heat', '奶茶同泳池，邊個內能大？'), ('H2', 'h02_specific_heat', '點解煲水咁耐？'),
              ('H3', 'h03_measure_shc', 'SBA 點解總係偏大？'), ('H4', 'h04_heat_transfer', '保溫瓶點樣保溫？'),
              ('H5', 'h05_latent_heat', '100 °C 之後能量去咗邊？'), ('H6', 'h06_heating_curve', '斜線同平台代表咩？'),
              ('H7', 'h07_gas_laws', '輪胎曬完點解氣壓升？'), ('H8', 'h08_kinetic_theory', '冇人推，點解有壓強？')],
    'W1-W8': [('W1', 'w01_trans_long', '同一條彈簧，兩種波？'), ('W2', 'w02_wave_graphs', '一模一樣嘅圖，讀出唔同嘢？'),
              ('W3', 'w03_v_f_lambda', '入淺水，邊個量變？'), ('W4', 'w04_diffraction', '聽到講嘢，見唔到人？'),
              ('W5', 'w05_interference', '兩個喇叭，點解忽大忽細？'), ('W6', 'w06_standing', '結他弦點解有啲點唔郁？'),
              ('W7', 'w07_em_spectrum', '手機到 X 光係同一種波？'), ('W8', 'w08_plane_mirror', '救護車啲字點解倒轉寫？')],
    'W9-W15': [('W9', 'w09_refraction', '筷子落水點解「斷」？'), ('W10', 'w10_tir', '光纖點樣令光轉彎？'),
               ('W11', 'w11_convex_lens', '放大鏡：近放大，遠倒轉？'), ('W12', 'w12_concave_lens', '防盜眼望出去點解變細？'),
               ('W13', 'w13_young', '兩條縫點解變一排光紋？'), ('W14', 'w14_grating', 'CD 點解反出彩虹？'),
               ('W15', 'w15_sound', '高音同大聲，示波器點分？')],
}

def load_specs():
    sys.argv = ['gen.py']
    sp = importlib.util.spec_from_file_location('gen', KIT / 'gen.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
    return {k: getattr(g, k) for k in dir(g)}

def clean(s):
    s = re.sub('<sub>(.*?)</sub>', r'_\1', s)
    s = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', s)).strip()
    return s.replace('>', '＞').replace('<', '＜')   # YouTube 唔准 < >

def main(batch):
    ns = load_specs(); out = []
    for code, slug, hook in BATCHES[batch]:
        d = dict(ns); exec((KIT / 'specs' / f'{slug}.py').read_text(encoding='utf-8'), d); V = d['V']
        t = V['title']
        pts = '\n'.join(f'{i}. {clean(a)}——{clean(b)}' for i, (a, b) in enumerate(V['ending']['rows'], 1))
        desc = (f"{hook}\n一條片睇明《{t}》，2027 HKDSE 物理・{CHAPTER[code[0]]}。\n\n【三個重點】\n{pts}\n\n"
                f"【全部影片＋下載】\n{SITE}\n\n#DSE #DSE物理 #HKDSE #物理 #一條片睇明 #Shorts")
        v = dict(code=code, file=f'{t}.mp4', title=f'{t}｜{hook}｜一條片睇明 DSE 物理 {code}', description=desc,
                 tags=['DSE', 'DSE物理', 'HKDSE', 'HKDSE Physics', '物理', CHAPTER[code[0]][3:-1], t, 'DSE溫習', '一條片睇明'])
        assert len(v['title']) <= 100 and len(v['description']) <= 5000 and sum(len(x) + 1 for x in v['tags']) <= 500, code
        assert '<' not in v['title'] + v['description'] and '>' not in v['title'] + v['description'], code   # YouTube 唔准 < >
        out.append(v)
    meta = dict(playlist=dict(title='一條片睇明 DSE 物理', description=f'2027 HKDSE 物理溫習短片，每條約 90 秒。全部影片＋下載：{SITE}'),
                defaults=dict(privacy='public', categoryId='27', language='zh-HK', madeForKids=False, syntheticMedia=False),
                videos=out)
    p = Path(__file__).parent / f'videos_{batch}.json'
    p.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding='utf-8')
    print('→', p)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'F1-F10')
