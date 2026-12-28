#!/usr/bin/env python3
# საკუთარი ილუსტრაციები დოკუმენტების ფონად: img/scene-<ინსტრუმენტი>.svg. გაშვება: python3 _src/scenes.py
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img")
PINE, TEAL, CORAL, BLUE, PLUM, SUN, SKIN = "#123f3a", "#1b7467", "#b8492f", "#2a5c8a", "#6d4177", "#eaa81f", "#f6cfae"
BG = {"blue": (BLUE, "#4f82b0", "#1d4468"), "teal": (TEAL, "#439a8c", "#125549"), "plum": (PLUM, "#94659f", "#4f2d57"), "coral": (CORAL, "#d67558", "#8a3320"), "sun": (SUN, "#f6cb68", "#c48610")}
def r(x, y, w, h, f, rx=0, o=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"{o}/>'
def c(x, y, a, f, o=""): return f'<circle cx="{x}" cy="{y}" r="{a}" fill="{f}"{o}/>'
def p(d, f, o=""): return f'<path d="{d}" fill="{f}"{o}/>'
def l(d, s, w=2.5): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def g(x, y, s, *k): return f'<g transform="translate({x} {y}) scale({s})">' + "".join(k) + "</g>"
def face(): return c(-9, 2, 2.2, "#3a2a22") + c(9, 2, 2.2, "#3a2a22") + l("M-7 12q7 6 14 0", "#b8492f", 2.2) + c(-16, 10, 4, "#eba58c", ' opacity=".55"') + c(16, 10, 4, "#eba58c", ' opacity=".55"')
def person(x, y, s, shirt, hair="#4a2f27", style="short", collar=False, bust=True):
    """ბიუსტი: (x, y) თავის ცენტრია, მხრები 90 ერთეულით ქვემოთ მთავრდება"""
    back = ""
    if style == "long": back = p("M-34 0C-38-32-18-42 0-42S38-32 34 0c-3 18 6 34 1 52-20 11-50 11-70 0-5-18 4-34 1-52z", hair)
    if style == "bun": back = c(0, -38, 12, hair)
    if style == "pony": back = p("M22-20q26 2 22 40-4 14-14 16 2-26-12-40z", hair)
    top = {"long": "M-26-2c0-28 14-34 28-31 14 2 22 14 24 31-12-3-20-10-25-19-6 11-14 16-27 19z",
           "bun": "M-27 0c-2-24 10-33 27-33s29 9 27 33c-4-10-10-16-18-18-10 4-22 4-28 3-4 4-6 8-8 15z",
           "pony": "M-27 0c-2-24 10-33 27-33s29 9 27 33c-3-10-8-15-13-18-12 6-24 6-33 4-4 3-6 7-8 14z",
           "short": "M-27-2c-5-24 11-34 28-33 18 1 29 13 26 33-4-6-6-10-8-14-12 4-26 4-37 0-4 4-7 8-9 14z"}[style]
    return g(x, y, s, back, r(-10, 18, 20, 24, "#f0c3a0"), p("M-54 100c0-40 12-58 42-66 6 9 18 9 24 0 30 8 42 26 42 66z", shirt) if bust else "",
             p("m-13 35 13 11 13-11 4 5-17 14-17-14z", "#fff") if collar else "", "" if style == "long" else c(-26, 3, 5, "#f0c3a0") + c(26, 3, 5, "#f0c3a0"), f'<ellipse rx="26" ry="28" fill="{SKIN}"/>', p(top, hair), face())
def bubble(x, y, w, h, inner="", f="#fff", left=True):
    t = x + (w * .25 if left else w * .75)
    return r(x, y, w, h, f, 10) + p(f"M{t-7} {y+h-1}h14l{-10 if left else 4} 13z", f) + inner
def lines(x, y, ws, col="#9fb3af", gap=9, w=3): return "".join(l(f"M{x} {y+i*gap}h{a}", col, w) for i, a in enumerate(ws))
def tick(x, y, s=1, col=CORAL): return l(f"M{x} {y}l{5*s} {5*s} {10*s}{-10*s}", col, 3)
def star(x, y, s, f=SUN): return g(x, y, s, p("M0-10 3-3.500 10-3 4.700 1.700 6.500 9 0 5-6.500 9-4.700 1.700-10-3-3-3.500z", f))
def table(dark="#c99463", lite="#dcae7e"): return r(0, 210, 820, 50, dark) + r(0, 206, 820, 14, lite)
def sheet(x, y, w=44, h=12): return p(f"M{x} {y+h}l6-{h}h{w-12}l6 {h}z", "#fff") + l(f"M{x+11} {y+4}h{w-24}M{x+10} {y+8}h{w-22}", "#9fb3af", 1.6)
def plant(x, y, s=1): return g(x, y, s, l("M0-26q0-24-12-38M0-26q2-26 14-36M0-26v-46", "#2f6b57", 3), p("M-12-64q-22-2-24-20 20 0 24 20zM14-62q0-20 22-24 2 20-22 24zM0-70q-12-14 0-30 12 16 0 30zM-6-42q-20 2-26-12 18-4 26 12zM6-42q18 2 26-12-20-4-26 12z", "#58a487"), p("M-20-28h40l-6 28h-28z", "#e9dcc3"))
def shelf(x, y): return r(x, y, 76, 7, "#e9dcc3", 2) + r(x+6, y-32, 11, 32, "#58a487") + r(x+18, y-26, 9, 26, SUN) + r(x+28, y-36, 10, 36, "#d67558") + p(f"m{x+42} {y-29} 9-3 9 29-9 3z", "#8db6d8")
def arms(x, col, y=205, d=34): return l(f"M{x-d} {y-12}q6 16 24 14", col, 13) + c(x-d+26, y+2, 7, SKIN) + l(f"M{x+d} {y-12}q-6 16-24 14", col, 13) + c(x+d-26, y+2, 7, SKIN)

def focus_group():
    return (bubble(30, 22, 78, 40, lines(44, 36, [48, 34])) + bubble(196, 16, 70, 40, c(216, 36, 4, BLUE) + c(231, 36, 4, BLUE) + c(246, 36, 4, BLUE), left=False) + bubble(356, 26, 78, 40, lines(370, 40, [50, 30]), SUN) +
            person(72, 116, .9, SUN, style="bun") + person(178, 108, .95, "#e9dcc3", "#6b4226") + person(286, 112, .92, CORAL, style="long") + person(396, 116, .9, "#58a487", "#2b2320", collar=True) +
            table() + sheet(98, 214) + sheet(214, 216, 50) + sheet(330, 214) + "".join(arms(x, k) for x, k in ((72, SUN), (178, "#e9dcc3"), (286, CORAL), (396, "#58a487"))))
def questionnaire():
    rows = "".join(r(232, 70 + i*30, 16, 16, "#fff", 3, f' stroke="{BLUE}" stroke-width="2.500"') + lines(260, 78 + i*30, [[86, 70, 90, 60][i]]) + (tick(234, 77 + i*30, .9) if i != 2 else "") for i in range(4))
    return (person(104, 120, 1.05, SUN, style="long") + r(204, 30, 176, 190, "#e9dcc3", 10) + r(214, 44, 156, 170, "#fff", 4) + r(262, 22, 60, 18, "#50625f", 6) + rows + table() + arms(104, SUN) + sheet(66, 214, 60) +
            g(404, 150, 1, p("M0 0l12-4 22 60-10 6-12-4z", SUN), p("m22 62 2 14 10-18z", SKIN)) + plant(450, 212, .8))
def swot():
    q = "".join(r(x, y, 84, 66, k, 6) + f'<text x="{x+42}" y="{y+48}" font-family="Arial,sans-serif" font-size="42" font-weight="700" text-anchor="middle" fill="#fff">{t}</text>' for x, y, k, t in ((172, 32, "#58a487", "S"), (260, 32, "#d67558", "W"), (172, 102, SUN, "O"), (260, 102, "#94659f", "T")))
    return r(160, 20, 196, 160, "#fff", 10) + q + person(92, 112, 1.05, CORAL, style="bun") + person(412, 116, 1, "#e9dcc3", "#2b2320") + l("M138 182q24-10 34-34", CORAL, 14) + c(174, 142, 8, SKIN) + table() + sheet(66, 214, 54) + sheet(386, 214, 50)
def plan():
    return (person(84, 116, .95, TEAL, style="long") + p("M0 196q90-26 190-10 110 18 200-46 60-42 130-50 160-20 300 10v170H0z", "#c48610") + l("M40 226C130 226 120 170 200 172S290 120 350 112 400 70 430 58", "#fff", 16) + l("M40 226C130 226 120 170 200 172S290 120 350 112 400 70 430 58", SUN, 3).replace("/>", ' stroke-dasharray="2 12"/>') +
            "".join(c(x, y, 13, k) + f'<text x="{x}" y="{y+5.5}" font-family="Arial,sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="#fff">{n}</text>' for x, y, k, n in ((132, 203, CORAL, 1), (222, 171, BLUE, 2), (334, 115, PLUM, 3))) +
            l("M430 58V14", "#e9dcc3", 4) + p("M432 14h44l-10 13 10 13h-44z", SUN) + bubble(150, 30, 96, 50, tick(168, 52, 1.2) + lines(192, 48, [40, 28])))
def feedback():
    def smile(x, k, d): return c(x, 44, 17, k) + c(x-6, 40, 2.2, "#3a2a22") + c(x+6, 40, 2.2, "#3a2a22") + l(f"M{x-7} 50q7 {d} 14 0", "#3a2a22", 2.2)
    return (r(190, 16, 160, 56, "#fff", 28) + p("M214 70h16l-14 14z", "#fff") + smile(224, "#8ccbb2", 7) + smile(270, "#ffe08a", 0) + smile(316, "#f0a58d", -6) + person(96, 116, 1.02, "#58a487", "#6b4226", collar=True) + person(222, 128, .9, SUN, style="pony") +
            table() + p("M312 146h96v64h-96z", "#fff") + r(304, 136, 112, 14, "#e9dcc3", 4) + r(334, 140, 52, 5, PINE, 2) + p("m340 104 36-6 6 40h-36z", "#fff") + lines(350, 110, [18, 18], w=2) + tick(350, 180, 1.4, TEAL) + arms(96, "#58a487") + arms(222, SUN) + sheet(134, 214, 54))
def summative():
    return (r(136, 18, 190, 92, "#1d4b44", 6, ' stroke="#e9dcc3" stroke-width="6"') + lines(158, 42, [70, 54, 62], "#cfe3dc", 16) + tick(262, 58, 2.2, SUN) + person(120, 122, 1, CORAL, "#6b4226", collar=True) + person(336, 122, 1, "#58a487", style="pony", collar=True) + table() +
            arms(120, CORAL) + arms(336, "#58a487") + p("M182 212l8-24h40l-4 24zM242 212l-4-24h40l8 24z", "#fff") + lines(196, 196, [24, 22], w=2) + lines(246, 196, [24, 26], w=2) + tick(208, 205, .7) + l("M206 176q28-20 54 0m0 0-3-11m3 11-11 1", SUN, 3) + plant(444, 212, .8))
def friend():
    return (bubble(100, 14, 96, 48, lines(116, 30, [62, 44])) + bubble(262, 20, 84, 46, star(286, 43, 1.1) + star(312, 43, 1.1), "#fff", False) + shelf(396, 74) + person(116, 122, 1.05, SUN, style="long") + person(330, 122, 1.05, BLUE, "#2b2320", collar=True) + table() + arms(116, SUN) + arms(330, BLUE) +
            sheet(196, 212, 64, 14) + "".join(p(f"M{x} 192h22l-3 20h-16z", k) + l(f"M{x+22} 196q9 0 7 7t-9 4", k, 3) for x, k in ((166, "#fff"), (270, "#e9dcc3"))))
def tips():
    return (c(262, 66, 50, "#ffe9a8", ' opacity=".3"') + p("M262 28c22 0 34 15 34 33 0 16-13 21-15 35h-38c-2-14-15-19-15-35 0-18 12-33 34-33z", "#ffd45e") + r(245, 98, 34, 7, "#e9dcc3", 3) + r(249, 107, 26, 7, "#e9dcc3", 3) + l("M212 60h-12M324 60h-12M226 26l-9-9M298 26l9-9", "#ffd45e", 4) +
            person(116, 118, 1.08, CORAL, style="bun") + table() + arms(116, CORAL) + sheet(86, 214, 58) + r(214, 194, 92, 14, "#58a487", 3) + r(222, 180, 80, 14, SUN, 3) + r(218, 166, 74, 14, "#d67558", 3) + c(382, 158, 28, "#dcecf7", ' stroke="#e9dcc3" stroke-width="8"') + l("M402 180l24 24", "#e9dcc3", 11) + lines(368, 152, [28, 20], w=3))
def wall():
    n = "".join(g(x, y, 1, f'<g transform="rotate({a})">' + r(-23, -19, 46, 38, k, 3) + lines(-14, -6, [28, 20], "#50625f", w=2.5) + c(0, -19, 3.5, CORAL) + "</g>") for x, y, a, k in ((186, 56, -4, "#ffe08a"), (246, 54, 3, "#bfe3d5"), (308, 58, -3, "#f6c4b4"), (370, 54, 4, "#cfe0f2"), (216, 110, 4, "#f6c4b4"), (278, 112, -3, "#ffe08a"), (344, 110, 3, "#bfe3d5")))
    return r(146, 22, 268, 126, "#f3e3c3", 6, ' stroke="#b98a5a" stroke-width="7"') + n + person(100, 122, 1, TEAL, "#6b4226", collar=True) + person(440, 134, .9, PLUM, style="pony") + l("M132 178q20-14 34-48", TEAL, 13) + c(168, 124, 8, SKIN) + table("#a96f3a", "#c98d55") + sheet(230, 214, 54) + sheet(320, 214, 50)
def data():
    b = "".join(r(188 + i*32, 150 - h, 21, h, k, 3) for i, (h, k) in enumerate(((36, "#58a487"), (62, SUN), (48, "#d67558"), (88, "#2a5c8a"))))
    return (r(168, 22, 262, 146, "#fff", 10) + l("M180 150h134", "#50625f", 2.5) + b + l("M192 96l34-22 32 12 32-38", CORAL, 3) + c(374, 78, 36, "#8db6d8") + p("M374 78V42a36 36 0 0 1 34 48z", SUN) + p("M374 78l34 12a36 36 0 0 1-50 20z", "#d67558") + lines(346, 132, [56, 40]) + person(94, 118, 1.05, SUN, style="long") + table() + arms(94, SUN) + sheet(64, 214, 58) + sheet(250, 214, 60))
def practice():
    return (bubble(196, 18, 108, 62, star(226, 49, 1.5, SUN) + lines(248, 42, [38, 28]), left=True) + person(120, 120, 1.05, TEAL, style="bun") + person(306, 128, .95, BLUE, "#2b2320", collar=True) + person(408, 128, .95, CORAL, style="long") + table("#9a6233", "#b87d47") + arms(120, TEAL) + arms(306, BLUE) + arms(408, CORAL) +
            p("M176 212l8-30h46l8 30z", "#fff") + star(206, 194, .9) + lines(196, 206, [22], w=2) + l("M246 196h28m0 0-8-7m8 7-8 7", "#fff", 4))
def reading():
    return (shelf(26, 70) + r(320, 96, 100, 8, "#e9dcc3", 2) + "".join(r(326 + i*15, 96 - h, 12, h, k) for i, (h, k) in enumerate(((44, "#d67558"), (52, SUN), (38, "#8db6d8"), (48, "#fff"), (42, "#94659f"), (54, "#e9dcc3")))) + c(196, 92, 84, "#ffe9a8", ' opacity=".2"') + person(196, 104, 1.12, CORAL, style="long") + table() +
            p("M136 212q30-14 60-2 30-12 60 2l-10-44q-26-10-50 2-24-12-50-2z", "#fff") + l("M196 170v40", "#9fb3af", 2) + lines(154, 178, [32, 34, 34], w=2) + lines(204, 178, [32, 34, 34], w=2) + c(142, 200, 8, SKIN) + c(250, 200, 8, SKIN) + r(306, 194, 80, 14, "#58a487", 3) + r(314, 180, 66, 14, SUN, 3) + plant(448, 212, .85))
def council():
    glo = c(240, 84, 56, "#8db6d8") + p("M204 58q18-22 40-20 8 14-8 22-4 16-18 14-14 4-14-16zM250 78q22-12 40 0-2 30-22 44-14-6-12-22-12-8-6-22zM206 104q12-4 20 6-2 12-10 16-12-8-10-22z", "#58a487") + l("M184 84h112M240 28q-34 56 0 112M240 28q34 56 0 112", "#ffffff", 1.6)
    return glo + bubble(74, 20, 72, 40, lines(88, 34, [44, 30])) + bubble(336, 22, 76, 40, lines(350, 36, [46, 32]), SUN, False) + person(96, 120, 1, SUN, style="long") + person(384, 120, 1, TEAL, "#2b2320", collar=True) + person(240, 142, .82, "#e9dcc3", "#8a5a2c", "bun") + table() + arms(96, SUN) + arms(384, TEAL) + sheet(214, 214, 54)

SCENES = {"focus-group": ("blue", focus_group), "questionnaire": ("teal", questionnaire), "swot": ("blue", swot), "intervention-plan": ("teal", plan), "student-feedback": ("coral", feedback), "summative": ("plum", summative), "critical-friend": ("coral", friend),
          "teacher-tips": ("blue", tips), "wall": ("sun", wall), "data-summary": ("blue", data), "practice-card": ("sun", practice), "reading": ("teal", reading), "council-of-europe": ("plum", council)}
# ---------- სკოლების ბარათები (360x190) და მთავარი გვერდი (460x400) ----------
def cloud(x, y, s=1): return g(x, y, s, c(0, 0, 12, "#fff", ' opacity=".85"') + c(15, -6, 15, "#fff", ' opacity=".85"') + c(32, 0, 12, "#fff", ' opacity=".85"') + r(0, 0, 32, 12, "#fff", 0, ' opacity=".85"'))
def tree(x, y, s=1, f="#58a487"): return g(x, y, s, r(-3, -20, 6, 22, "#8a5a2c"), c(0, -34, 18, f), c(-11, -24, 12, f), c(11, -24, 12, f))
def geoflag(x, y):
    """საქართველოს დროშა 36x24"""
    red = "#e8112d"
    def bol(u, v): return r(u-1.1, v-3.2, 2.2, 6.4, red) + r(u-3.2, v-1.1, 6.4, 2.2, red)
    return r(x, y, 36, 24, "#fff", 0, ' stroke="#b9c6ca" stroke-width=".8"') + r(x+15.6, y, 4.8, 24, red) + r(x, y+9.6, 36, 4.8, red) + "".join(bol(x+u, y+v) for u in (7.8, 28.2) for v in (4.8, 19.2))
def school(x, y, s, wall, roof, flag=SUN):
    win = "".join(r(-78 + i*26 + (52 if i > 1 else 0), -44, 16, 18, "#cfe6f2", 2, ' stroke="#fff" stroke-width="2.500"') for i in range(4))
    return g(x, y, s, r(-88, -58, 176, 58, wall, 2), r(-94, -66, 188, 10, roof, 2), win, r(-26, -78, 52, 78, wall), p("M-34-76 0-104 34-76z", roof), c(0, -84, 7, "#fff"), l("M0-88v4l3 2", PINE, 1.6), r(-11, -30, 22, 30, roof, 2), r(-17, -62, 34, 16, "#cfe6f2", 2, ' stroke="#fff" stroke-width="2.500"'), l("M0-104v-22", "#50625f", 2.5), geoflag(1, -128) if flag == "ge" else p("M1-126h20l-5 6 5 6H1z", flag))
def land(sky, hill, near): return r(0, 0, 360, 190, sky) + p("M0 104q70-44 150-16 90-46 210 4v98H0z", hill) + p("M0 140q180-26 360 0v50H0z", near)
def bench(): return r(0, 172, 360, 18, "#c99463") + r(0, 168, 360, 8, "#dcae7e")
def fig(x, y, s, shirt, low, hair, style="short", la=(-15, -36), ra=(15, -36), legs="stand", skirt=False, child=True, collar=False):
    """მთელი ფიგურა: (x, y) ფეხებია, la და ra ხელების ბოლოები; სიმაღლე 100 ერთეული"""
    leg = {"stand": ((-5, 0), (5, 0)), "run": ((-17, -5), (13, 0)), "sit": ((-3, 0), (6, 0))}[legs]
    if legs == "sit": lo = l("M-4-24h16v22", low, 9) + l("M4-24h14v22", low, 9) + l("M12 0h5M18 0h5", "#50443c", 5)
    else: lo = "".join(l(f"M{-4 if u < 0 else 4}-38L{u} {v-3}", SKIN if skirt else low, 7 if skirt else 9) + l(f"M{u} {v-1}h{4 if legs == 'run' else (-2 if u < 0 else 2)}", "#50443c", 6) for u, v in leg)
    dy = 18 if legs == "sit" else 0
    arm = "".join(l(f"M{d} {-62+dy}L{(d+hx)/2+(3 if hx > d else -3)} {(-62+dy+hy)/2+3} {hx} {hy}", shirt, 7) + c(hx, hy, 4, SKIN) for d, (hx, hy) in ((-9, la), (9, ra)))
    body = p(f"M-12 {-36+dy}v-24q0-9 9-9h6q9 0 9 9v24z", shirt)
    if skirt and legs != "sit": body += p("M-12-42h24l6 22h-36z", low)
    k = .50 if child else .44
    return g(x, y, s, lo, body, g(0, -84+dy-(2 if child else 0), k, person(0, 0, 1, shirt, hair, style, False, False)), p(f"m-5 {-69+dy} 5 5 5-5 2 2-7 7-7-7z", "#fff") if collar else "", arm)
def yard(wall, roof):
    return land("#dcedf5", "#b1d5c0", "#86bba0") + cloud(40, 34, .9) + cloud(292, 34, .85) + tree(30, 124, .95) + tree(336, 122, .95, "#439a8c") + school(180, 112, .8, wall, roof, "ge") + p("M158 112h44l22 78h-88z", "#e9dcc3")
def ball(x, y): return c(x, y, 6, "#fff", ' stroke="#50625f" stroke-width="1.200"') + p(f"m{x} {y-3} 3 2.200-1.200 3.400h-3.600l-1.200-3.400z", "#50625f")
def seat(x, y, w): return r(x, y-14, w, 4, "#b98a5a", 1) + r(x+5, y-10, 4, 11, "#8a5a2c") + r(x+w-9, y-10, 4, 11, "#8a5a2c")
def openbook(x, y, f="#fff"): return p(f"M{x-9} {y-4}q5-2 9 1 4-3 9-1v8q-5-2-9 1-4-3-9-1z", f, ' stroke="#50625f" stroke-width=".9"')
# სამივე სკოლაში ორი მასწავლებელი და ოთხი მოსწავლეა, განსხვავდება საქმიანობა და შენობის ფერი
def obcha():
    return (yard("#f6e3bf", CORAL) + fig(112, 168, .64, SUN, PINE, "#4a2f27", "long", (-13, -38), (20, -50), child=False, skirt=True) + fig(150, 168, .66, BLUE, "#50443c", "#2b2320", "short", (-18, -48), (13, -36), child=False, collar=True) + r(125, 131, 10, 13, "#fff", 1, ' stroke="#50625f" stroke-width=".8"') + lines(127.500, 135, [5, 5], gap=4, w=1) +
            seat(186, 170, 50) + fig(200, 169, .52, "#58a487", BLUE, "#6b4226", "short", (6, -34), (18, -35), "sit") + openbook(207, 151) + fig(224, 169, .52, CORAL, PLUM, "#4a2f27", "pony", (-10, -36), (14, -34), "sit") +
            fig(272, 178, .52, SUN, BLUE, "#2b2320", "short", (-20, -52), (20, -58), "run") + fig(328, 178, .52, PLUM, PINE, "#6b4226", "bun", (-18, -66), (18, -50)) + ball(302, 174))
def dimi1():
    tab = r(117, 137, 22, 15, "#2f3f4a", 2) + r(119, 139, 18, 11, "#fff", 1) + tick(122, 144, .4) + lines(129, 143, [6, 6], gap=4, w=1.200)
    sap = l("M268 176v-26", "#8a5a2c", 3) + p("M268 160q-14-1-15-13 13 0 15 13zM268 154q12-2 13-14-13 1-13 14z", "#4c9a6d") + f'<ellipse cx="268" cy="177" rx="15" ry="4" fill="#8a5a2c"/>'
    can = p("M286 146h13v11h-13z", CORAL) + l("M286 153l-8-5", CORAL, 3) + "".join(l(f"M{276-i*3} {151+i*2}v4", "#5aa0d0", 1.500) for i in range(3))
    return (yard("#ffffff", BLUE) + fig(104, 170, .64, TEAL, "#50443c", "#4a2f27", "bun", (-13, -38), (24, -46), child=False, skirt=True) + fig(150, 174, .52, SUN, BLUE, "#6b4226", "short", (-24, -48), (14, -36)) + fig(182, 176, .52, "#d67558", PINE, "#4a2f27", "pony", (-16, -38), (15, -58), skirt=True) + tab +
            fig(238, 178, .52, BLUE, "#50443c", "#2b2320", "short", (-14, -36), (26, -42)) + sap + fig(308, 178, .52, PLUM, PINE, "#6b4226", "long", (-24, -50), (14, -36), skirt=True) + can + fig(336, 170, .64, "#58a487", "#50443c", "#2b2320", "short", (-14, -40), (12, -38), child=False, collar=True))
def dimi():
    board = l("M212 176l8-50M264 176l-8-50", "#8a5a2c", 3) + r(210, 118, 56, 36, "#1d4b44", 2, ' stroke="#b98a5a" stroke-width="3"') + l("M217 146l12-8 10 3 16-14m0 0h-6m6 0v6", "#fff", 2) + lines(217, 126, [18], w=1.800)
    return (yard("#f3d2c2", TEAL) + fig(108, 168, .52, CORAL, BLUE, "#2b2320", "short", (-20, -56), (20, -50), "run") + fig(142, 176, .52, SUN, PLUM, "#6b4226", "pony", (-18, -52), (20, -60), "run", skirt=True) + fig(182, 170, .64, BLUE, "#50443c", "#6b4226", "short", (-14, -38), (28, -56), child=False, collar=True) + board +
            fig(284, 178, .52, "#58a487", PINE, "#4a2f27", "long", (-18, -70), (13, -36), skirt=True) + fig(310, 180, .52, SUN, BLUE, "#2b2320", "short", (-13, -36), (10, -40)) + fig(338, 170, .64, PLUM, PINE, "#4a2f27", "bun", (-20, -46), (13, -38), child=False, skirt=True))
def home():
    ring = c(230, 176, 168, "#d2e6e0") + c(230, 176, 118, "#e8f0ee")
    board = r(122, 34, 216, 132, "#1d4b44", 8, ' stroke="#b98a5a" stroke-width="8"') + "".join(r(148 + i*44, 142 - h, 30, h, k, 3) for i, (h, k) in enumerate(((26, "#a9cbc4"), (46, "#c9dfd9"), (68, "#e8f0ee"), (92, SUN)))) + l("M150 104l44-20 44-14 58-26m0 0-14-1m14 1-7 12", "#fff", 3.5)
    return (ring + shelf(8, 112) + plant(430, 330, 1.15) + board + person(82, 226, 1.12, SUN, style="long") + person(188, 220, 1.08, TEAL, "#2b2320", collar=True) + person(294, 224, 1.08, CORAL, style="bun") + person(388, 236, .98, BLUE, "#6b4226") +
            r(0, 326, 460, 74, "#c99463") + r(0, 320, 460, 14, "#dcae7e") + p("M136 352l14-26h72l12 26z", "#fff") + lines(156, 334, [52, 56, 44], w=2.5) + p("M252 354l8-24h66l14 24z", "#fff") + tick(268, 342, 1.2) + lines(290, 338, [30, 34], w=2.5) + p("M40 316h28l-4 28H44z", BLUE) + l("M40 322q-13 0-9 9 2 6 12 5", BLUE, 4) + r(352, 338, 66, 12, "#58a487", 3) + r(358, 326, 56, 12, SUN, 3))
CARDS = {"school-obcha": (360, 190, obcha), "school-dimi1": (360, 190, dimi1), "school-dimi": (360, 190, dimi), "home": (460, 400, home)}
if __name__ == "__main__":
    for i, (w, h, f) in CARDS.items():
        open(os.path.join(OUT, f"scene-{i}.svg"), "w", encoding="utf8").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + f() + "</svg>\n")
    import re
    look = dict(re.findall(r'"([\w-]+)": \("(\w+)", \[', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build.py"), encoding="utf8").read()))
    for i, (_, f) in SCENES.items():
        b, lt, dk = BG[look[i]]
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 260" width="820" height="260"><path fill="{b}" d="M0 0h820v260H0z"/>' + c(240, 130, 200, lt, ' opacity=".55"') + c(700, 20, 150, lt, ' opacity=".35"') + f() + "</svg>"
        open(os.path.join(OUT, f"scene-{i}.svg"), "w", encoding="utf8").write(svg + "\n")
