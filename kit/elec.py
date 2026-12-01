"""Circuit / charge helpers for specs: each returns a list of D() diagram items (viewBox pixel coords).
   Use inside a non-bare D (cream box) so the component masks hide the wire under them."""
BGC = '#FFFDF4'
INK = '#2B2140'

def wire(*pts, w=7, color=INK, dash=False):
    return [{'t': 'line', 'pts': [list(p) for p in pts], 'w': w, 'color': color, 'dash': dash}]

def loop(x0, y0, x1, y1, w=7):
    return [{'t': 'line', 'pts': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'close': True, 'w': w, 'color': INK}]

def _mask(x, y, hw, hh):
    return {'t': 'line', 'pts': [[x - hw, y - hh], [x + hw, y - hh], [x + hw, y + hh], [x - hw, y + hh]], 'close': True, 'fill': BGC, 'w': 0}

def res(x, y, lab=None, vert=False, fs=40, color='#FFFDF4', lp=None):
    hw, hh = (26, 60) if vert else (60, 26)
    it = [_mask(x, y, hw + 4, hh + 4) if vert else _mask(x, y, hw + 4, 10),
          {'t': 'line', 'pts': [[x - hw, y - hh], [x + hw, y - hh], [x + hw, y + hh], [x - hw, y + hh]], 'close': True, 'fill': color, 'w': 7, 'color': INK}]
    if lab:
        dx, dy = lp or ((70, 14) if vert else (0, -46))
        it.append({'t': 'text', 'x': x + dx, 'y': y + dy, 'text': lab, 'fs': fs, 'anchor': 'start' if vert and dx > 0 else ('end' if vert else 'middle')})
    return it

def cell(x, y, lab=None, vert=False, fs=40, lp=None):
    """long plate = +, short thick plate = −. Horizontal: + on the left."""
    if vert:
        it = [_mask(x, y, 14, 22), {'t': 'line', 'pts': [[x - 44, y - 14], [x + 44, y - 14]], 'w': 7, 'color': INK},
              {'t': 'line', 'pts': [[x - 24, y + 14], [x + 24, y + 14]], 'w': 16, 'color': INK}]
    else:
        it = [_mask(x, y, 22, 14), {'t': 'line', 'pts': [[x - 14, y - 44], [x - 14, y + 44]], 'w': 7, 'color': INK},
              {'t': 'line', 'pts': [[x + 14, y - 24], [x + 14, y + 24]], 'w': 16, 'color': INK}]
    if lab:
        dx, dy = lp or ((60, 14) if vert else (0, -62))
        it.append({'t': 'text', 'x': x + dx, 'y': y + dy, 'text': lab, 'fs': fs, 'anchor': 'start' if vert else 'middle'})
    return it

def bulb(x, y, lab=None, fs=40, on=True, lp=None):
    it = [{'t': 'dot', 'c': [x, y], 'r': 40, 'color': '#FFE97A' if on else '#E8E8F0'},
          {'t': 'line', 'pts': [[x - 27, y - 27], [x + 27, y + 27]], 'w': 6, 'color': INK},
          {'t': 'line', 'pts': [[x + 27, y - 27], [x - 27, y + 27]], 'w': 6, 'color': INK}]
    if lab:
        dx, dy = lp or (0, -58)
        it.append({'t': 'text', 'x': x + dx, 'y': y + dy, 'text': lab, 'fs': fs})
    return it

def meter(x, y, kind='A', lab=None, fs=40, lp=None):
    it = [{'t': 'dot', 'c': [x, y], 'r': 40, 'color': '#FFFFFF'},
          {'t': 'text', 'x': x, 'y': y + 15, 'text': kind, 'fs': 44}]
    if lab:
        dx, dy = lp or (0, -58)
        it.append({'t': 'text', 'x': x + dx, 'y': y + dy, 'text': lab, 'fs': fs})
    return it

def diode(x, y, fs=40):
    return [_mask(x, y, 40, 10),
            {'t': 'line', 'pts': [[x - 30, y - 32], [x + 26, y], [x - 30, y + 32]], 'close': True, 'fill': '#FFFDF4', 'w': 7, 'color': INK},
            {'t': 'line', 'pts': [[x + 28, y - 34], [x + 28, y + 34]], 'w': 8, 'color': INK}]

def junc(x, y):
    return [{'t': 'dot', 'c': [x, y], 'r': 10, 'color': INK}]

def charge(x, y, sign='+', r=52, fs=64):
    c = '#E2483D' if sign == '+' else '#4A7DFF'
    return [{'t': 'dot', 'c': [x, y], 'r': r, 'color': c},
            {'t': 'text', 'x': x, 'y': y + fs * 0.36, 'text': '+' if sign == '+' else '−', 'fs': fs, 'color': '#FFFFFF'}]

def arrow(a, b, color='#E2483D', w=8, label=None, lp=None, fs=40, dash=False):
    it = {'t': 'arrow', 'a': list(a), 'b': list(b), 'color': color, 'w': w, 'dash': dash}
    if label: it.update(label=label, lp=lp or [0, -24], fs=fs)
    return [it]

def text(x, y, t, fs=40, color=INK, anchor='middle'):
    return [{'t': 'text', 'x': x, 'y': y, 'text': t, 'fs': fs, 'color': color, 'anchor': anchor}]

BG = ['linear-gradient(180deg,#DCF2FF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#E4DCFF 0%,#FFF8E6 100%)', 'linear-gradient(180deg,#FFE3D8 0%,#FFF7E0 100%)']
WP = ['#1F6FA8', '#5B3FA8', '#A3271F']
OPEN_BG = 'linear-gradient(180deg,#CDEBFF 0%,#FFF3C4 100%)'

def TBL(rows):
    return ''.join(f'<div class="ln"{" style=border:0" if i == len(rows) - 1 else ""}><span>{a}</span><span>{b}</span><span>{c}</span></div>' for i, (a, b, c) in enumerate(rows))

def THEAD(b, c, cb='#4A6FD8', cc='#E2483D'):
    return f'<div class="ln" style="font-family:HKBlack"><span></span><span style="color:{cb}">{b}</span><span style="color:{cc}">{c}</span></div>'
