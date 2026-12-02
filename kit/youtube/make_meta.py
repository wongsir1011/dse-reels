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
    'E1-E10': [('E1', 'e01_coulomb', '除冷衫，頭髮點解企起？'), ('E2', 'e02_field', '冇接觸，點知對方存在？'),
               ('E3', 'e03_current', '充電器 2.0 A 即係乜？'), ('E4', 'e04_emf_pd', '兩個「伏特」係咪同一樣嘢？'),
               ('E5', 'e05_iv_graphs', '三條 I-V 線，邊條係邊個？'), ('E6', 'e06_resistivity', '冷氣機點解要用粗電線？'),
               ('E7', 'e07_series_parallel', '壞一粒燈，點解成串唔着？'), ('E8', 'e08_internal_r', '6 V 電池，點解得 5 V？'),
               ('E9', 'e09_power', '60 W 點解比 100 W 光？'), ('E10', 'e10_domestic', '拖板插滿電器，點解會燒？')],
    'E11-E20': [('E11', 'e11_mag_field', '電線點解令指南針轉向？'), ('E12', 'e12_bil', '銅棒一通電點解會郁？'),
                ('E13', 'e13_qvb_hall', '電子喺磁場點解會打圈？'), ('E14', 'e14_dc_motor', '摩打點樣一直轉？'),
                ('E15', 'e15_faraday', '磁鐵停咗，點解冇電？'), ('E16', 'e16_lenz', '磁鐵跌入銅管，點解慢晒？'),
                ('E17', 'e17_generator', '踩得越快燈越光，背後係乜嘢圖？'), ('E18', 'e18_rms', '220 V 點解量到 311 V？'),
                ('E19', 'e19_transformer', '220 V 點樣變 12 V？'), ('E20', 'e20_transmission', '電塔點解要用 40 萬伏特？')],
    'R1-R7': [('R1', 'r01_atom', '原子入面係乜嘢？'), ('R2', 'r02_abg', '紙、鋁、鉛，邊種擋得住？'),
              ('R3', 'r03_decay_eq', '放出輻射，點解變咗另一種元素？'), ('R4', 'r04_half_life', '放射性物質幾時衰變完？'),
              ('R5', 'r05_detection', '坐喺屋企都受緊輻射？'), ('R6', 'r06_mass_energy', '一克物質變成幾多能量？'),
              ('R7', 'r07_fission_fusion', '核電站同太陽，做法剛好相反？')],
    'A1-A8': [('A1', 'a01_scales', '星光可能係幾千年前發出？'), ('A2', 'a02_models', '火星點解會倒退？'),
              ('A3', 'a03_kepler', '近太陽點解行快啲？'), ('A4', 'a04_weightless', '太空冇引力？'),
              ('A5', 'a05_escape', '幾快先可以離開地球？'), ('A6', 'a06_parallax', '閉一隻眼就量到星嘅距離？'),
              ('A7', 'a07_hr', '星嘅顏色話俾你知乜嘢？'), ('A8', 'a08_doppler', '星光都會「變色」？')],
    'B1-B8': [('B1', 'b01_rutherford', '原子係實心定空心？'), ('B2', 'b02_photo_results', '強紅光都打唔出電子？'),
              ('B3', 'b03_einstein', '光子能量去晒邊？'), ('B4', 'b04_bohr', '氫光點解只有幾種顏色？'),
              ('B5', 'b05_excitation', '電子得，光子唔得？'), ('B6', 'b06_debroglie', '電子都會衍射？'),
              ('B7', 'b07_resolving', '點解光學顯微鏡睇唔清病毒？'), ('B8', 'b08_nano', '荷葉點解唔會濕？')],
    'N1-N8': [('N1', 'n01_efficiency', '電費點解差一倍？'), ('N2', 'n02_lighting', '一樣光，點解差咁多瓦？'),
              ('N3', 'n03_cookers', '冇火都煮到嘢？'), ('N4', 'n04_cop', '用 1 kW 電搬走 3.5 kW 熱？'),
              ('N5', 'n05_uvalue', '玻璃幕牆點解特別食電？'), ('N6', 'n06_vehicles', '零排放就一定環保？'),
              ('N7', 'n07_renewables', '風速加倍，發電多八倍？'), ('N8', 'n08_binding', '分裂同結合都放能量？')],
    'M1-M8': [('M1', 'm01_eye', '眼睛點樣自動對焦？'), ('M2', 'm02_defects', '−0.5 D 係咩意思？'),
              ('M3', 'm03_hearing', '80 dB + 80 dB = 160 dB？'), ('M4', 'm04_impedance', '照超聲波點解要塗凝膠？'),
              ('M5', 'm05_scans', '尖峰定影像？'), ('M6', 'm06_endoscope', '唔使開刀睇到胃入面？'),
              ('M7', 'm07_xray', '點解骨頭係白色？'), ('M8', 'm08_tracer', '注射放射性藥物安全嗎？')],
}

def load_specs():
    sys.path.insert(0, str(KIT))
    sys.argv = ['gen.py']
    sp = importlib.util.spec_from_file_location('gen', KIT / 'gen.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
    import elec
    return {**{k: getattr(g, k) for k in dir(g)}, **{k: getattr(elec, k) for k in dir(elec) if not k.startswith('_')}}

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
