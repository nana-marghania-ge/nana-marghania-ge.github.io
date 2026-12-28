"""თვითშეფასების ოთხი დიაგრამა. საკუთარი ნახატებია; იდეა: How good is our school?, დიაგრამები 2-5."""
import math
PINE, TEAL, SUN, BLUE, RED, INK = "#123f3a", "#1b7467", "#f2b632", "#2a5c8a", "#a8432b", "#1b2b29"
def t(x, y, lines, fill="#fff", size=14, bold=0, gap=18, anchor="middle"):
    """lines: სტრიქონები; პირველი bold ცალი სქელია"""
    return "".join(f'<text x="{x}" y="{y + i * gap}" text-anchor="{anchor}" font-size="{size + (1 if i < bold else 0)}" font-weight="{700 if i < bold else 500}" fill="{fill}">{s}</text>' for i, s in enumerate(lines))
def cycle():
    cx, cy, r, o = 180, 188, 120, ""
    pt = lambda a, k=r: (cx + k * math.cos(math.radians(a)), cy + k * math.sin(math.radians(a)))
    for a in (-90, 30, 150):
        x1, y1 = pt(a + 36); x2, y2 = pt(a + 80); e = a + 80
        o += f'<path d="M{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{SUN}" stroke-width="9" stroke-linecap="round"/>'
        p = [pt(e, r - 15), pt(e, r + 15), pt(e + 9)]
        o += f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in p)}z" fill="{SUN}"/>'
    for a, c, l in ((-90, TEAL, ["შიგნით", "როგორ", "ვმუშაობთ"]), (30, BLUE, ["გარეთ", "რას ვისწავლით", "სხვებისგან"]), (150, RED, ["წინ", "რა გვინდა", "მომავალში"])):
        x, y = pt(a); o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="63" fill="{c}"/>' + t(round(x, 1), round(y - 14, 1), l, size=13.5, bold=1)
    return o + t(cx, cy + 4, ["მოსწავლის", "წინსვლა"], INK, 14, 2)
def venn():
    o = "".join(f'<circle cx="{x}" cy="{y}" r="98" fill="{c}" fill-opacity=".95"/>' for x, y, c in ((112, 108, TEAL), (248, 108, BLUE), (180, 224, RED)))
    return (o + f'<circle cx="180" cy="148" r="50" fill="{SUN}"/>' + t(180, 146, ["სანდო", "დასკვნა"], INK, 14, 2)
            + t(80, 88, ["მონაცემები", "შედეგები,", "დასწრება"], size=13.5, bold=1) + t(280, 88, ["აზრი", "კითხვარი,", "ფოკუს-ჯგუფი"], size=13.5, bold=1) + t(180, 238, ["დაკვირვება", "გაკვეთილზე,", "კრიტერიუმებით"], size=13.5, bold=1))
def steps():
    rows = [("მასწავლებელი", "აფასებს საკუთარ გაკვეთილს", TEAL), ("კათედრა", "თანხმდება პრიორიტეტებზე", BLUE), ("სკოლის ხელმძღვანელობა", "გეგმავს ცვლილებას", RED), ("პარტნიორი სკოლები", "ეხმარებიან ერთმანეთს", "#6d4177"), ("რესურსცენტრი", "აზიარებს გამოცდილებას", PINE)]
    o = ""
    for i, (a, b, c) in enumerate(rows):
        x, y = 6 + i * 16, 6 + i * 65
        o += f'<rect x="{x}" y="{y}" width="284" height="56" rx="10" fill="{c}"/><circle cx="{x + 28}" cy="{y + 28}" r="15" fill="{SUN}"/>' + t(x + 28, y + 33, [str(i + 1)], INK, 14, 1) + t(x + 54, y + 24, [a, b], size=13.5, bold=1, anchor="start")
    return o
def nested():
    o = "".join(f'<circle cx="180" cy="{331 - r}" r="{r}" fill="{c}"/>' for r, c in ((163, PINE), (125, TEAL), (88, BLUE), (52, SUN)))
    return o + t(180, 38, ["ვინ მოგვცემს", "მტკიცებულებას?"], size=14) + t(180, 117, ["რა კრიტერიუმით", "ვაფასებთ?"], size=13.5) + t(180, 188, ["რა კითხვას", "ვიკვლევთ?"], size=13.5) + t(180, 276, ["ვინ", "გვიძღვება?"], INK, 13.5, 2)
DIAGRAMS = [
 (cycle, "შიგნით, გარეთ, წინ", "სკოლა ჯერ საკუთარ მუშაობას აანალიზებს, შემდეგ სხვის გამოცდილებას ეცნობა და ბოლოს ცვლილებას გეგმავს. წრე მუდმივად გრძელდება.", "დიაგრამა 2, გვ. 9", 10),
 (venn, "სამი წყარო, ერთი დასკვნა", "დასკვნა სანდოა, როცა მონაცემები, ადამიანების აზრი და დაკვირვება ერთსა და იმავეს გვაჩვენებს.", "დიაგრამა 4, გვ. 11", 12),
 (steps, "ვინ რას აკეთებს", "თვითშეფასება ერთი გაკვეთილიდან იწყება და სკოლების თანამშრომლობამდე მიდის.", "დიაგრამა 3, გვ. 10", 11),
 (nested, "ოთხი კითხვა დაწყებამდე", "დაიწყეთ შუა წრიდან: ვინ უძღვება პროცესს, რას ვიკვლევთ, რომელი კრიტერიუმით და ვისგან მივიღებთ მტკიცებულებას.", "დიაგრამა 5, გვ. 12", 13)]
def svg(f, title): return f'<svg class="dia" viewBox="0 0 360 336" role="img" aria-label="{title}">{f()}</svg>'
