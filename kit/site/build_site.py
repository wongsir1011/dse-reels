#!/usr/bin/env python3
"""Compress finished reels into /home/claude/dse-physics/v and write index.html."""
import json, subprocess, sys
from pathlib import Path
SITE = Path('/home/claude/dse-physics'); V = SITE / 'v'; V.mkdir(parents=True, exist_ok=True)
REELS = Path('/root/reels')
YT_IDS = Path(__file__).resolve().parent.parent / 'youtube' / 'uploaded.json'   # upload_youtube.py 嘅輸出（只有影片 ID）
YT = {k: v['id'] for k, v in json.loads(YT_IDS.read_text(encoding='utf-8')).items()} if YT_IDS.exists() else {}
LIST = [  # n, slug, title, code, format, chapter
 (1, 'f01_scalar_vector', '標量與向量', 'F1', '比較對決', '力和運動'),
 (2, 'f02_st_graph', 's-t 圖', 'F2', '圖像判讀', '力和運動'),
 (3, 'vt_graph', 'v-t 圖', 'F3', '圖像判讀', '力和運動'),
 (4, 'f04_suvat', '勻加速運動方程', 'F4', '公式拆解', '力和運動'),
 (5, 'f05_vertical_throw', '自由落體與豎直拋射', 'F5', '60 秒例題', '力和運動'),
 (6, 'f06_inertia', '牛頓第一定律與慣性', 'F6', '生活解謎', '力和運動'),
 (7, 'f07_newton2', '牛頓第二定律', 'F7', '公式拆解', '力和運動'),
 (8, 'f08_newton3', '牛頓第三定律', 'F8', '常見錯誤', '力和運動'),
 (9, 'f09_incline', '力的分解與斜面', 'F9', '60 秒例題', '力和運動'),
 (10, 'f10_friction_fbd', '摩擦力與自由體圖', 'F10', '概念三幕', '力和運動'),
 (11, 'f11_moments', '力矩與重心', 'F11', '公式拆解', '力和運動'),
 (12, 'f12_work_energy_power', '功、能量與功率', 'F12', '公式拆解', '力和運動'),
 (13, 'f13_energy_conservation', '能量守恆', 'F13', '60 秒例題', '力和運動'),
 (14, 'f14_momentum_impulse', '動量與衝量', 'F14', '生活解謎', '力和運動'),
 (15, 'f15_collisions', '彈性與非彈性碰撞', 'F15', '比較對決', '力和運動'),
 (16, 'f16_projectile', '拋體運動', 'F16', '60 秒例題', '力和運動'),
 (17, 'f17_circular_motion', '勻速圓周運動與向心力', 'F17', '常見錯誤', '力和運動'),
 (18, 'f18_gravitation', '萬有引力與衛星軌道速率', 'F18', '公式拆解', '力和運動'),
 (19, 'h01_temperature_heat', '溫度、熱與內能', 'H1', '概念三幕', '熱和氣體'),
 (20, 'h02_specific_heat', '比熱容', 'H2', '公式拆解', '熱和氣體'),
 (21, 'h03_measure_shc', '量度比熱容', 'H3', '實驗 SBA', '熱和氣體'),
 (22, 'h04_heat_transfer', '傳導、對流、輻射', 'H4', '生活解謎', '熱和氣體'),
 (23, 'h05_latent_heat', '潛熱與物態轉變', 'H5', '公式拆解', '熱和氣體'),
 (24, 'h06_heating_curve', '加熱與冷卻曲線', 'H6', '圖像判讀', '熱和氣體'),
 (25, 'h07_gas_laws', '氣體定律', 'H7', '公式拆解', '熱和氣體'),
 (26, 'h08_kinetic_theory', '分子運動論', 'H8', '概念三幕', '熱和氣體'),
 (27, 'w01_trans_long', '橫波與縱波', 'W1', '比較對決', '波動'),
 (28, 'w02_wave_graphs', '位移圖：距離 vs 時間', 'W2', '圖像判讀', '波動'),
 (29, 'w03_v_f_lambda', '波速、反射與折射', 'W3', '公式拆解', '波動'),
 (30, 'w04_diffraction', '衍射', 'W4', '概念三幕', '波動'),
 (31, 'w05_interference', '干涉與路程差', 'W5', '60 秒例題', '波動'),
 (32, 'w06_standing', '駐波', 'W6', '概念三幕', '波動'),
 (33, 'w07_em_spectrum', '電磁波譜', 'W7', '概念三幕', '波動'),
 (34, 'w08_plane_mirror', '光的反射與平面鏡', 'W8', '概念三幕', '波動'),
 (35, 'w09_refraction', '折射與折射率', 'W9', '公式拆解', '波動'),
 (36, 'w10_tir', '全內反射與臨界角', 'W10', '生活解謎', '波動'),
 (37, 'w11_convex_lens', '凸透鏡成像', 'W11', '圖像判讀', '波動'),
 (38, 'w12_concave_lens', '透鏡公式與凹透鏡', 'W12', '60 秒例題', '波動'),
 (39, 'w13_young', '楊氏雙縫實驗', 'W13', '公式拆解', '波動'),
 (40, 'w14_grating', '衍射光柵', 'W14', '60 秒例題', '波動'),
 (41, 'w15_sound', '音調、響度、分貝與超聲波', 'W15', '比較對決', '波動'),
 (42, 'e01_coulomb', '電荷與庫侖定律', 'E1', '公式拆解', '電和磁'),
 (43, 'e02_field', '電場與電場強度', 'E2', '概念三幕', '電和磁'),
 (44, 'e03_current', '電流 Q = It', 'E3', '公式拆解', '電和磁'),
 (45, 'e04_emf_pd', '電勢差 vs 電動勢', 'E4', '比較對決', '電和磁'),
 (46, 'e05_iv_graphs', '電阻、歐姆定律與 I-V 圖', 'E5', '圖像判讀', '電和磁'),
 (47, 'e06_resistivity', '電阻率', 'E6', '公式拆解', '電和磁'),
 (48, 'e07_series_parallel', '串聯 vs 並聯', 'E7', '比較對決', '電和磁'),
 (49, 'e08_internal_r', '內阻', 'E8', '60 秒例題', '電和磁'),
 (50, 'e09_power', '電功率', 'E9', '公式拆解', '電和磁'),
 (51, 'e10_domestic', '家居電學與安全', 'E10', '生活解謎', '電和磁'), (52, 'e11_mag_field', '直導線與螺線管磁場', 'E11', '概念三幕', '電和磁'),
 (53, 'e12_bil', '載流導體受力 F = BIL', 'E12', '公式拆解', '電和磁'),
 (54, 'e13_qvb_hall', '移動電荷受力與霍爾效應', 'E13', '概念三幕', '電和磁'),
 (55, 'e14_dc_motor', '直流電動機', 'E14', '概念三幕', '電和磁'),
 (56, 'e15_faraday', '法拉第電磁感應定律', 'E15', '公式拆解', '電和磁'),
 (57, 'e16_lenz', '楞次定律', 'E16', '常見錯誤', '電和磁'),
 (58, 'e17_generator', '發電機與交流電', 'E17', '圖像判讀', '電和磁'),
 (59, 'e18_rms', '交流電方均根值', 'E18', '公式拆解', '電和磁'),
 (60, 'e19_transformer', '變壓器', 'E19', '60 秒例題', '電和磁'),
 (61, 'e20_transmission', '高壓輸電', 'E20', '生活解謎', '電和磁'), (62, 'r01_atom', '原子結構與同位素', 'R1', '概念三幕', '放射現象和核能'),
 (63, 'r02_abg', 'α、β、γ 輻射', 'R2', '比較對決', '放射現象和核能'),
 (64, 'r03_decay_eq', '核衰變方程', 'R3', '60 秒例題', '放射現象和核能'),
 (65, 'r04_half_life', '半衰期', 'R4', '圖像判讀', '放射現象和核能'),
 (66, 'r05_detection', '輻射探測與安全', 'R5', '生活解謎', '放射現象和核能'),
 (67, 'r06_mass_energy', '質能關係 ΔE = Δmc²', 'R6', '公式拆解', '放射現象和核能'),
 (68, 'r07_fission_fusion', '核裂變 vs 核聚變', 'R7', '比較對決', '放射現象和核能'),
 (69, 'a01_scales', '宇宙尺度：光年與天文單位', 'A1', '概念三幕', '天文和航天科學'),
 (70, 'a02_models', '地心說、日心說與伽利略', 'A2', '概念三幕', '天文和航天科學'),
 (71, 'a03_kepler', '克卜勒定律', 'A3', '公式拆解', '天文和航天科學'),
 (72, 'a04_weightless', '軌道運動與失重', 'A4', '常見錯誤', '天文和航天科學'),
 (73, 'a05_escape', '引力勢能與逃逸速度', 'A5', '公式拆解', '天文和航天科學'),
 (74, 'a06_parallax', '視差、秒差距與星等', 'A6', '公式拆解', '天文和航天科學'),
 (75, 'a07_hr', '光度、斯特藩定律與 H-R 圖', 'A7', '圖像判讀', '天文和航天科學'),
 (76, 'a08_doppler', '多普勒效應、暗物質與宇宙膨脹', 'A8', '公式拆解', '天文和航天科學'),
 (77, 'b01_rutherford', '盧瑟福散射實驗', 'B1', '概念三幕', '原子世界'),
 (78, 'b02_photo_results', '光電效應實驗結果', 'B2', '圖像判讀', '原子世界'),
 (79, 'b03_einstein', '愛因斯坦光電方程', 'B3', '公式拆解', '原子世界'),
 (80, 'b04_bohr', '線光譜與玻爾模型', 'B4', '概念三幕', '原子世界'),
 (81, 'b05_excitation', '能級、激發與電離', 'B5', '60 秒例題', '原子世界'),
 (82, 'b06_debroglie', '波粒二象性與德布羅意波長', 'B6', '公式拆解', '原子世界'),
 (83, 'b07_resolving', '分辨本領與電子顯微鏡', 'B7', '比較對決', '原子世界'),
 (84, 'b08_nano', '納米材料：特性、應用與風險', 'B8', '生活解謎', '原子世界'),
 (85, 'n01_efficiency', '終端效率與能源標籤', 'N1', '生活解謎', '能量和能源的使用'),
 (86, 'n02_lighting', '白熾燈、慳電膽、LED：光通量與照度', 'N2', '比較對決', '能量和能源的使用'),
 (87, 'n03_cookers', '電熱板、電磁爐與微波爐', 'N3', '概念三幕', '能量和能源的使用'),
 (88, 'n04_cop', '冷氣機與 COP', 'N4', '公式拆解', '能量和能源的使用'),
 (89, 'n05_uvalue', 'U 值與 OTTV', 'N5', '公式拆解', '能量和能源的使用'),
 (90, 'n06_vehicles', '電動車、混能車與公共交通', 'N6', '比較對決', '能量和能源的使用'),
 (91, 'n07_renewables', '太陽能、風能與水力發電', 'N7', '60 秒例題', '能量和能源的使用'),
 (92, 'n08_binding', '結合能曲線、核反應堆與溫室氣體', 'N8', '圖像判讀', '能量和能源的使用'),
 (93, 'm01_eye', '眼睛：調節、視細胞與分辨本領', 'M1', '概念三幕', '醫學物理'),
 (94, 'm02_defects', '近視、遠視、老花與矯正', 'M2', '圖像判讀', '醫學物理'),
 (95, 'm03_hearing', '聽覺與聲強級 dB', 'M3', '公式拆解', '醫學物理'),
 (96, 'm04_impedance', '超聲波：聲阻抗與反射系數', 'M4', '公式拆解', '醫學物理'),
 (97, 'm05_scans', 'A 掃描 vs B 掃描', 'M5', '比較對決', '醫學物理'),
 (98, 'm06_endoscope', '光纖內窺鏡', 'M6', '生活解謎', '醫學物理'),
 (99, 'm07_xray', 'X 光、半值厚度與 CT', 'M7', '圖像判讀', '醫學物理'),
 (100, 'm08_tracer', '醫用放射性核素與有效半衰期', 'M8', '公式拆解', '醫學物理'),
]
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout)
vids = []
for n, slug, title, code, fmt, ch in LIST:
    src = REELS / slug / 'final.mp4'
    if not src.exists(): continue
    out = V / f'{n:02d}_{slug}.mp4'
    if not out.exists() or out.stat().st_mtime < src.stat().st_mtime:
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '27', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', str(out)], check=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(REELS / slug / 'cover.jpg'), '-vf', 'scale=540:960', '-q:v', '4', str(V / f'{n:02d}_{slug}.jpg')], check=True)
    vids.append(dict(n=n, file=f'{n:02d}_{slug}', title=title, code=code, fmt=fmt, ch=ch, yt=YT.get(code, ''), dur=round(dur(out)), mb=round(out.stat().st_size / 1e6, 1)))
tpl = (Path(__file__).parent / 'index.tpl.html').read_text(encoding='utf-8')
(SITE / 'index.html').write_text(tpl.replace('/*VIDS*/', json.dumps(vids, ensure_ascii=False)).replace('%COUNT%', str(len(vids))), encoding='utf-8')
(SITE / '.nojekyll').write_text('')
for v in vids: print(v)
