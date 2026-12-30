#!/usr/bin/env python3
"""Builds and checks an import file (.swd.json) for the StudyWithDaddy app.

  python build_subject.py source.json [source2.json ...] -o "Subject.swd.json"
  python build_subject.py --verify file.swd.json

If there are errors, nothing is written (exit code 1). Warnings do not stop anything.
"""
import argparse, ast, base64, hashlib, io, json, math, os, random, re, sys, unicodedata
from datetime import datetime, timezone

ICONS = set("gear bolt chip pulse battery scope flask layers code flag wrench warning book calc sigma pi ruler atom micro leaf tree drop flame sun cloud mountain globe map compass landmark scale chart trend brief heart cross users chat lang pencil music palette db term monitor shield lock car plane magnet hammer cube bulb target trophy clip cap dumb cup star".split())
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp", ".svg": "image/svg+xml"}
ERRORS, WARNINGS, UNVERIFIED = [], [], []
error = ERRORS.append
warn = WARNINGS.append
short = lambda s, n=60: (str(s).replace("\n", " ")[:n] + "…") if len(str(s)) > n else str(s).replace("\n", " ")
norm = lambda s: re.sub(r"\s+", "", str(s).lower()).replace(",", ".")

HALF = re.compile("[\ud800-\udfff]")
def whole(o, where, say):
    """Half an emoji cannot be saved. Reports where one is and puts a � there, so that the other checks can go on."""
    if isinstance(o, list): return [whole(x, where, say) for x in o]
    if isinstance(o, dict): return {whole(k, where, say): whole(v, where, say) for k, v in o.items()}
    if not isinstance(o, str) or not HALF.search(o): return o
    o = HALF.sub("\ufffd", o); at = o.index("\ufffd"); say(f"{where}: half an emoji or other character, shown here as �: “{short(o[max(0, at - 30):])}”"); return o

def hid(pre, *parts_):
    return pre + hashlib.sha1("|".join(map(str, parts_)).encode()).hexdigest()[:12]

def number(s):
    """Reads a number: spaces removed, the first comma becomes a point, anything after the number is ignored."""
    m = re.match(r"[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?", re.sub(r"\s", "", str(s)).replace(",", ".", 1), re.I)
    return float(m.group(0)) if m else None

# ---------- Safely evaluating 'check' ----------
MF = {k: getattr(math, k) for k in "sqrt sin cos tan asin acos atan log log10 exp radians degrees".split()}
MF.update(abs=abs, round=round, min=min, max=max)
def evaluate(expr):
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant) and type(n.value) in (int, float): return n.value
        if isinstance(n, ast.Name) and n.id in ("pi", "e"): return getattr(math, n.id)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)): return -ev(n.operand) if isinstance(n.op, ast.USub) else ev(n.operand)
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Add): return a + b
            if isinstance(n.op, ast.Sub): return a - b
            if isinstance(n.op, ast.Mult): return a * b
            if isinstance(n.op, ast.Div): return a / b
            if isinstance(n.op, ast.Pow) and abs(b) <= 100: return a ** b
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in MF and not n.keywords: return MF[n.func.id](*[ev(a) for a in n.args])
        raise ValueError("not allowed in 'check'")
    return float(ev(ast.parse(str(expr), mode="eval")))

# ---------- Calculator formulas: same rules as the app ----------
CF = {"sqrt": (1, math.sqrt), "abs": (1, abs), "sin": (1, math.sin), "cos": (1, math.cos), "tan": (1, math.tan), "asin": (1, math.asin), "acos": (1, math.acos), "atan": (1, math.atan), "atan2": (2, math.atan2),
      "ln": (1, math.log), "log": (1, math.log10), "log2": (1, math.log2), "exp": (1, math.exp), "round": (1, lambda x: math.floor(x + .5)), "floor": (1, math.floor), "ceil": (1, math.ceil),
      "min": (0, min), "max": (0, max), "pow": (2, math.pow), "sign": (1, lambda x: (x > 0) - (x < 0)), "deg": (1, math.degrees), "rad": (1, math.radians),
      "sind": (1, lambda x: math.sin(math.radians(x))), "cosd": (1, lambda x: math.cos(math.radians(x))), "tand": (1, lambda x: math.tan(math.radians(x))), "root": (2, lambda x, n: x ** (1 / n))}
LET0 = "A-Za-z_\u00C0-\u024F\u0370-\u03FF"
VAR = re.compile("[" + LET0 + "][" + LET0 + "0-9]*")
def formula(src, env):
    s = src
    for a, b in (("×", "*"), ("·", "*"), ("∙", "*"), ("÷", "/"), ("−", "-"), ("–", "-"), ("—", "-"), ("²", "^2"), ("³", "^3"), ("√", "sqrt")): s = s.replace(a, b)
    T, i = [], 0
    while i < len(s):
        if s[i].isspace(): i += 1; continue
        m = re.compile(r"(?:\d+(?:[.,]\d+)?|\.\d+)(?:[eE][+-]?\d+)?").match(s, i)
        if m: T.append(("n", float(m.group(0).replace(",", ".")))); i = m.end(); continue
        m = VAR.match(s, i)
        if m: T.append(("i", m.group(0))); i = m.end(); continue
        if s[i] in "+-*/^(),;": T.append(("o", s[i])); i += 1; continue
        raise ValueError("unexpected character '%s'" % s[i])
    p = [0]
    op = lambda *o: p[0] < len(T) and T[p[0]][0] == "o" and T[p[0]][1] in o
    def nxt():
        if p[0] >= len(T): raise ValueError("the formula is incomplete")
        p[0] += 1; return T[p[0] - 1]
    def expr():
        v = term()
        while op("+", "-"): v = v + term() if nxt()[1] == "+" else v - term()
        return v
    def term():
        v = unary()
        while True:
            if op("*", "/"): v = v * unary() if nxt()[1] == "*" else v / unary()
            elif p[0] < len(T) and (T[p[0]][0] in "ni" or op("(")):
                if T[p[0]][0] == "n" and T[p[0] - 1][0] == "n": raise ValueError("an operator is missing between two numbers")
                v = v * unary()
            else: return v
    def unary():
        if op("-"): nxt(); return -unary()
        if op("+"): nxt(); return unary()
        b = prim()
        if op("^"): nxt(); return math.pow(b, unary())
        return b
    def close_():
        if not op(")"): raise ValueError("a closing bracket is missing")
        nxt()
    def prim():
        t, v = nxt()
        if t == "n": return v
        if t == "i":
            if op("(") and v in CF:
                nxt(); a = []
                if not op(")"):
                    a.append(expr())
                    while op(";", ","): nxt(); a.append(expr())
                close_(); n, f = CF[v]
                if (n and len(a) != n) or not a: raise ValueError("wrong number of values for %s()" % v)
                return float(f(*a)) if n else float(f(a))
            if v in env: return env[v]
            if v in ("pi", "e"): return getattr(math, v)
            raise ValueError("unknown variable or function '%s'" % v)
        if v == "(": r = expr(); close_(); return r
        raise ValueError("unexpected character '%s'" % v)
    if not T: raise ValueError("the formula is empty")
    r = expr()
    if p[0] < len(T): raise ValueError("unexpected character '%s'" % T[p[0]][1])
    if not math.isfinite(r): raise ValueError("no valid result")
    return r

# ---------- Images ----------
def image(spec, folder, imgs, where):
    if not spec: return ""
    o = spec if isinstance(spec, dict) else {"file": spec}
    path_ = os.path.join(folder, str(o.get("file", ""))); ext = os.path.splitext(path_)[1].lower()
    if not os.path.isfile(path_): error(f"{where}: image not found: {path_}"); return ""
    if ext not in MIME: error(f"{where}: image type {ext or '?'} is not supported (use png, jpg, gif, webp or svg)"); return ""
    data, mime = open(path_, "rb").read(), MIME[ext]
    if ext == ".svg":
        if b"<svg" not in data: error(f"{where}: {path_} is not a valid SVG"); return ""
        if re.search(rb"<script|\son\w+\s*=|(?:href|src)\s*=\s*[\"']https?:", data, re.I): error(f"{where}: SVG with a script or external source: {path_}"); return ""
    else:
        try:
            from PIL import Image, ImageOps
            im = ImageOps.exif_transpose(Image.open(io.BytesIO(data)))
            if o.get("rotate"): im = im.rotate(-float(o["rotate"]), expand=True)
            if o.get("crop"): im = im.crop(tuple(int(x) for x in o["crop"]))
            im.thumbnail((1000, 1000)); b = io.BytesIO()
            if ext in (".jpg", ".jpeg"): im.convert("RGB").save(b, "JPEG", quality=84); mime = "image/jpeg"
            else: im.save(b, "PNG", optimize=True); mime = "image/png"
            data = b.getvalue()
        except ImportError:
            if o.get("rotate") or o.get("crop"): error(f"{where}: rotating or cropping needs Pillow (pip install pillow)")
        except Exception as e: error(f"{where}: image cannot be read: {e}"); return ""
    if len(data) > 1500000: warn(f"{where}: image is {len(data) // 1024} KB; better make it smaller")
    k = f"i{len(imgs) + 1}_" + hashlib.sha1(data).hexdigest()[:8]     # every use gets its own copy: the app deletes images per question
    imgs[k] = f"data:{mime};base64," + base64.b64encode(data).decode(); return k

# ---------- Checking texts ----------
def text(v, mx, where, field, required=False):
    if v is None: v = ""
    if not isinstance(v, str): error(f"{where}: '{field}' must be text"); return ""
    v = v.strip()
    if required and not v: error(f"{where}: '{field}' is missing")
    if len(v) > mx: error(f"{where}: '{field}' is too long ({len(v)} characters, maximum {mx}); the app would cut off the rest")
    return v

# ---------- Formulas between $...$: same rules as the app (version 2.0) ----------
SYMBOLS = set("""alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi rho varrho sigma tau upsilon phi varphi chi psi omega
    Gamma Delta Theta Lambda Xi Pi Sigma Phi Psi Omega infty partial nabla hbar ell degree circ emptyset ldots cdots dots angle
    cdot times div pm mp le leq ge geq ne neq approx equiv sim propto to rightarrow Rightarrow leftarrow Leftarrow leftrightarrow Leftrightarrow in notin subset cup cap forall exists perp parallel ll gg ast star oplus land lor neg mid uparrow downarrow
    sum prod int oint iint sin cos tan cot sec csc arcsin arccos arctan sinh cosh tanh ln log exp lim max min det gcd mod quad qquad""".split())
ACCENT, TEXTGROUP, ENVIRONMENTS = set("vec hat bar overline dot ddot tilde".split()), set("text mathrm textrm operatorname mathbf textbf mathit".split()), set("pmatrix bmatrix vmatrix cases matrix".split())
TEXRX = re.compile(r"\\[a-zA-Z]+|\\[^a-zA-Z]|[0-9]+(?:[.,][0-9]+)?|[a-zA-Z\u0370-\u03ff]|\s+|[^\s]")
def tex(src):
    """Reads a formula like the app does. Returns "" or what is wrong with it."""
    T, i = TEXRX.findall(src), 0
    def peek():
        nonlocal i
        while i < len(T) and T[i].isspace(): i += 1
        return T[i] if i < len(T) else None
    def take():
        nonlocal i
        t = peek(); i += 1; return t
    def expect(x, name):
        if take() != x: raise ValueError(f"is missing {name}")
    def group():
        if peek() == "{": take(); sequence("}"); expect("}", "a closing brace")
        else: atom()
    def raw():
        nonlocal i
        if peek() != "{": return take() or ""
        i += 1; d, out = 1, ""
        while i < len(T):
            t = T[i]; i += 1; d += (t == "{") - (t == "}")
            if not d: return out
            out += t
        raise ValueError("is missing a closing brace")
    def sequence(end_):
        while peek() is not None and T[i] not in (end_, "}", "\\right") and not (end_ == "cell" and T[i] in ("&", "\\\\", "\\end")): piece()
    def piece():
        atom(); had = set()
        while peek() in ("_", "^", "'"):
            t = take()
            if t == "'": continue
            if t in had: raise ValueError(f"has '{t}' twice in a row; add braces")
            had.add(t); group()
    def atom():
        t = take()
        if t is None: raise ValueError("is incomplete")
        if t == "{": sequence("}"); expect("}", "a closing brace"); return
        if t in ("}", "&", "_", "^"): raise ValueError(f"has a '{t}' in the wrong place")
        if t[0] != "\\": return
        n = t[1:]
        if n in ("frac", "dfrac", "tfrac"): group(); group()
        elif n == "sqrt":
            if peek() == "[": take(); sequence("]"); expect("]", "a ]")
            group()
        elif n in TEXTGROUP: raw()
        elif n in ACCENT: group()
        elif n == "left":
            if take() is None: raise ValueError("is incomplete")
            while peek() not in (None, "\\right"): piece()
            expect("\\right", "\\right"); 
            if take() is None: raise ValueError("is missing a bracket after \\right")
        elif n == "begin":
            o = raw()
            if o not in ENVIRONMENTS: raise ValueError(f"uses \\begin{{{o}}}, which the app does not know")
            while True:
                sequence("cell"); t = take()
                if t in ("&", "\\\\"): continue
                if t == "\\end": raw(); return
                raise ValueError("is missing \\end")
        elif n not in SYMBOLS and n not in set(",;:! {}%$#&_"): raise ValueError(f"uses {t}, which the app does not know")
    try:
        sequence(None)
        return "" if i >= len(T) else f"has one '{T[i]}' too many"
    except (ValueError, RecursionError) as e: return str(e) or "is nested too deeply"

MARKUP = re.compile(r"`([^`\n]{1,200})`|\$\$([^$]{1,600})\$\$|\$([^$\n]{1,300})\$")
def split_markup(v):
    """Returns (formulas, text without formulas and code), with the same rules as the app."""
    fs, rest, k, p = [], "", 0, 0
    while True:
        m = MARKUP.search(v, p)
        if not m: return fs, rest + v[k:]
        if m[3] is not None and re.search(r"^\s|\s$", m[3]) and "\\" not in m[3]: p = m.start() + 1; continue     # "$ 5 and 6 $" is money
        rest += v[k:m.start()] + " "; k = p = m.end()
        if m[1] is None: fs.append((m[2] or m[3]).strip())
LITERAL = [(re.compile(r"\\[a-zA-Z]{2,}"), "LaTeX outside $...$ (or a formula of more than 300 characters)"), (re.compile(r"\*\*[^*\n]+\*\*|^#{1,3} ", re.M), "Markdown"), (re.compile(r"</?(?:b|i|br|p|sub|sup|strong|em|ul|li|div|span)\b[^>]*>", re.I), "HTML")]
CODENAME = re.compile(r"(?<![A-Za-z0-9_À-ɏ])[a-z]{2,3}_[a-z][A-Za-z0-9]*(?![_A-Za-z0-9(])")
def check_plain(where, *vs, md=False):
    for v in vs:
        fs, rest = split_markup(v)
        for x in fs:
            w = tex(x)
            if w: warn(f"{where}: formula ${short(x, 50)}$ {w}; the app will not show it properly")
        for rx, name in LITERAL:
            if rx.search(rest) and not (md and name == "Markdown"): warn(f"{where}: contains {name}, which the app shows literally")
        c = CODENAME.search(rest)
        if c: warn(f"{where}: '{c[0]}' will get a subscript; if it is program code, put it between backticks")
def check_bare(where, field, *vs):
    for v in vs:
        if split_markup(v)[0] or "`" in v: warn(f"{where}: '{field}' is plain text; the app shows a formula or code between $...$ or backticks literally there")
REFERS = re.compile(r"\b(?:vorige|voorgaande|volgende) (?:vraag|oefening)\b|\bbovenstaande (?:vraag|figuur|gegevens)\b|\b(?:de|het)zelfde \w+ als (?:hierboven|daarnet)|\b(?:previous|above|next|preceding) (?:question|exercise)\b|\b(?:question|figure|data) above\b|\bsame \w+ as (?:above|before)\b", re.I)
OPTION_REFERS = re.compile(r"\b(?:alle|geen(?: van)?(?: de)?|(?:both|all|none)(?: of)?(?: the)?) (?:bovenstaande|bovengenoemde|above)\b|\b(?:antwoord|optie|answer|option) [A-F]\b|\b[A-D] (?:en|and) [A-D]\b", re.I)

def items(b, field, where):
    v = b.get(field, [])
    if v is None: return []
    if not isinstance(v, list): error(f"{where}: '{field}' must be a list"); return []
    good = [x for x in v if isinstance(x, dict)]
    if len(good) != len(v): error(f"{where}: '{field}' contains items that are not objects")
    return good

KEYS = {"source": "subject subfolder topics questions flashcards cheat_sheet calculators notes tasks links", "question": "topic question options answers tolerance check explanation hint image", "flashcard": "category front back front_image back_image",
        "cheat_sheet": "title label points", "calculator": "name explanation inputs outputs", "task": "text date", "link": "title url"}
def check_keys(o, kind, where):
    x = set(o) - set(KEYS[kind].split())
    if x: error(f"{where}: unknown field {', '.join(sorted(map(repr, x)))} (allowed: {KEYS[kind]})")

DUTCH = dict(x.split(":") for x in """vak:subject submap:subfolder deel:subfolder onderdelen:topics hoofdstukken:topics onderdeel:topic hoofdstuk:topic vragen:questions vraag:question opties:options antwoorden:answers
    marge:tolerance reken:check uitleg:explanation afbeelding:image categorie:category voor:front achter:back afbeelding_voor:front_image afbeelding_achter:back_image spiekkaart:cheat_sheet titel:title punten:points
    naam:name invoer:inputs uitvoer:outputs eenheid:unit formule:formula decimalen:decimals verwacht:expected notities:notes taken:tasks tekst:text datum:date beschrijving:description icoon:icon kleur:colour color:colour
    examen:exam zonder_submappen:no_subfolders een_deel:no_subfolders bestand:file draai:rotate uitsnede:crop""".split())
def modern(o, where):
    """Accepts the Dutch and older field names too, and turns them into the current ones."""
    if isinstance(o, list): return [modern(x, where) for x in o]
    if not isinstance(o, dict): return o
    n = {}
    for k, v in o.items():
        m = DUTCH.get(k, k)
        if m in n: error(f"{where}: '{m}' is given twice (once as '{k}')")
        n[m] = modern(v, where)
    return n

def build_part(b, folder, imgs, file):
    check_keys(b, "source", file); tops = b.get("topics") or []
    if not isinstance(tops, list) or not all(isinstance(t, str) and t.strip() for t in tops): error(f"{file}: 'topics' must be a list of names"); tops = []
    tops = [text(t, 80, file, "topic") for t in tops]
    d = {"topics": tops, "q": [], "fc": [], "cs": [], "calc": [], "notes": "", "todo": [], "links": []}
    for n, q in enumerate(items(b, "questions", file), 1):
        vr = text(q.get("question"), 3000, f"{file} question {n}", "question", True); w = f"{file} question {n} “{short(vr)}”"; check_keys(q, "question", w)
        o = {"topic": text(q.get("topic"), 80, w, "topic", True), "question": vr, "hint": text(q.get("hint"), 1500, w, "hint"), "explanation": text(q.get("explanation"), 3000, w, "explanation")}
        check_bare(w, "topic", o["topic"])
        if tops and o["topic"] and o["topic"] not in tops: error(f"{w}: topic '{o['topic']}' is not in 'topics'")
        if not o["explanation"]: warn(f"{w}: no explanation")
        if REFERS.search(vr): warn(f"{w}: refers to another question, but the app shuffles the order")
        if "options" in q and "answers" in q: error(f"{w}: give 'options' or 'answers', not both"); continue
        if "options" in q:
            op = q["options"]
            if not isinstance(op, list) or not 2 <= len(op) <= 6 or not all(isinstance(x, str) and x.strip() for x in op): error(f"{w}: 'options' must contain 2 to 6 texts"); continue
            op = [text(x, 800, w, "option") for x in op]
            if len({norm(x) for x in op}) < len(op): error(f"{w}: two options are the same")
            if any(OPTION_REFERS.search(x) for x in op): warn(f"{w}: an option refers to other options, but the app shuffles them")
            for field in ("tolerance", "check"):
                if field in q: error(f"{w}: '{field}' only belongs to a type-in question")
            check_plain(w, *op); order = list(range(len(op))); random.Random(hid("", vr)).shuffle(order)
            o.update(type="mc", options=[op[i] for i in order], correctIndex=order.index(0)); o["id"] = hid("q", vr, *sorted(op))
        elif "answers" in q:
            an = q["answers"]; an = an if isinstance(an, list) else [an]
            an = [str(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else x for x in an]
            if not an or len(an) > 30 or not all(isinstance(x, str) and x.strip() for x in an): error(f"{w}: 'answers' must contain 1 to 30 texts"); continue
            an = [text(x, 300, w, "answer") for x in an]; check_bare(w, "answers", *an); o.update(type="input", acceptedAnswers=an); m = q.get("tolerance", 0)
            if isinstance(m, bool) or not isinstance(m, (int, float)) or not 0 <= m <= 100: error(f"{w}: 'tolerance' is a percentage from 0 to 100"); m = 0
            if m: o["tol"] = m
            is_num = re.fullmatch(r"[-+]?[\d\s.,]+(e[-+]?\d+)?", an[0].strip(), re.I); g = number(an[0]) if is_num else None
            if m and g is None: error(f"{w}: 'tolerance' only works if the first answer is a number")
            if g is not None and re.search(r"\d\.\d{3}\b.*,|\d\.\d{3}\.\d{3}|\d,\d{3}[.,]", an[0]): error(f"{w}: write '{an[0]}' without separators for thousands")
            if g is not None and re.fullmatch(r"[-+]?[1-9]\d{0,2},\d{3}", an[0].strip()): warn(f"{w}: the app reads '{an[0]}' as {g:g}; if you mean thousands, leave out the comma")
            if g is not None and abs(g) >= 100000: warn(f"{w}: large number; better choose a larger unit")
            if "check" in q:
                try:
                    r = evaluate(q["check"]); margin = max(m, 0.05) / 100
                    vs = [x for x in map(number, an) if x is not None]
                    if not any(abs(r - x) <= abs(x) * margin + 1e-9 for x in vs): error(f"{w}: 'check' gives {r:.6g}, but the answer is {an[0]}" + (f" and that is outside the tolerance of {m}%" if vs else " and that is not a number"))
                except Exception as e: error(f"{w}: 'check' fails: {e}")
            elif m: UNVERIFIED.append(f"{file} question {n}")
            o["id"] = hid("q", vr)
        else: error(f"{w}: 'options' or 'answers' is missing"); continue
        check_plain(w, vr, o["hint"], o["explanation"]); im = image(q.get("image"), folder, imgs, w)
        if im: o["img"] = im
        d["q"].append(o)
    for n, c in enumerate(items(b, "flashcards", file), 1):
        w = f"{file} flashcard {n} “{short(c.get('front', ''))}”"; check_keys(c, "flashcard", w)
        o = {"cat": text(c.get("category"), 80, w, "category"), "front": text(c.get("front"), 2000, w, "front", True), "back": text(c.get("back"), 3000, w, "back", True)}
        if len(o["back"]) > 1100: warn(f"{w}: long back ({len(o['back'])} characters); consider splitting it")
        check_plain(w, o["front"], o["back"]); check_bare(w, "category", o["cat"]); o.update(id=hid("f", o["cat"], o["front"]), img=image(c.get("front_image"), folder, imgs, w), img2=image(c.get("back_image"), folder, imgs, w)); d["fc"].append(o)
    for n, c in enumerate(items(b, "cheat_sheet", file), 1):
        w = f"{file} cheat sheet {n}"; check_keys(c, "cheat_sheet", w); pt = c.get("points")
        if not isinstance(pt, list) or not pt or len(pt) > 200: error(f"{w}: 'points' must be a list of 1 to 200 texts"); pt = []
        pt = [text(x, 1200, w, "point", True) for x in pt]; check_plain(w, *pt); t = text(c.get("title"), 200, w, "title", True); check_plain(w, t)
        d["cs"].append({"id": hid("c", t), "title": t, "badge": text(c.get("label"), 80, w, "label"), "points": pt})
    for n, c in enumerate(items(b, "calculators", file), 1):
        nm = text(c.get("name"), 120, f"{file} calculator {n}", "name", True); w = f"{file} calculator “{nm}”"; check_keys(c, "calculator", w); env, inp, out = {}, [], []
        for i in items(c, "inputs", w):
            v = str(i.get("var", ""))
            if not VAR.fullmatch(v) or len(v) > 40 or v in CF or v in ("pi", "e"): error(f"{w}: invalid name for an input: '{v}'"); continue
            if v in env: error(f"{w}: '{v}' appears twice")
            st = str(i.get("start", "")); g = re.fullmatch(r"[-+]?(\d+[.,]?\d*|[.,]\d+)(e[-+]?\d+)?", st.strip(), re.I)
            if not g: error(f"{w}: input '{v}' needs a valid 'start'"); continue
            env[v] = float(st.replace(",", ".")); inp.append({"k": v, "label": text(i.get("label"), 100, w, "label", True), "unit": text(i.get("unit"), 20, w, "unit"), "def": st.strip()})
        for i in items(c, "outputs", w):
            v, fm = str(i.get("var", "") or ""), text(i.get("formula"), 400, w, "formula", True); dec = i.get("decimals", 2)
            if v and (not VAR.fullmatch(v) or v in CF or v in env or v in ("pi", "e")): error(f"{w}: invalid or duplicate name for an output: '{v}'")
            if not isinstance(dec, int) or not 0 <= dec <= 10: error(f"{w}: 'decimals' must be 0 to 10"); dec = 2
            try:
                r = formula(fm, env); env.update({v: r} if v else {}); vw = i.get("expected")
                if vw is not None and abs(r - float(vw)) > max(abs(float(vw)) * .005, .5 * 10 ** -dec + 1e-9): error(f"{w}: '{fm}' gives {r:.6g}, expected {vw}")
            except Exception as e: error(f"{w}: formula '{fm}' fails with the start values: {e}")
            out.append({"k": v, "label": text(i.get("label"), 100, w, "label", True), "unit": text(i.get("unit"), 20, w, "unit"), "f": fm, "dec": dec})
        if not out: error(f"{w}: no outputs")
        expl = text(c.get("explanation"), 500, w, "explanation"); check_plain(w, expl); check_bare(w, "name", nm)
        d["calc"].append({"id": hid("k", nm), "name": nm, "desc": expl, "inputs": inp, "outputs": out})
    d["notes"] = text(b.get("notes"), 200000, file, "notes"); check_plain(f"{file} notes", d["notes"], md=True)
    if re.search(r"^\s*\|.*\|\s*$", d["notes"], re.M): warn(f"{file}: the notes contain a table, which the app does not show as a table")
    for t in items(b, "tasks", file):
        check_keys(t, "task", file); x = text(t.get("text"), 300, f"{file} task", "text", True); dt = t.get("date", "") or ""
        if dt and not valid_date(dt): error(f"{file} task “{short(x)}”: date must be YYYY-MM-DD"); dt = ""
        d["todo"].append({"id": hid("t", x), "t": x, "due": dt, "done": False})
    for l in items(b, "links", file):
        check_keys(l, "link", file); u = text(l.get("url"), 1000, f"{file} link", "url", True)
        if not re.match(r"https?://", u, re.I): error(f"{file} link: '{u}' must start with https://")
        d["links"].append({"id": hid("l", u), "t": text(l.get("title"), 200, f"{file} link", "title") or u[:200], "u": u})
    return d

def valid_date(s):
    try: datetime.strptime(str(s), "%Y-%m-%d"); return bool(re.fullmatch(r"\d{4}-\d\d-\d\d", str(s)))
    except ValueError: return False

def merge(a, b):
    for k, v in b.items():
        if k == "topics": a[k] += [t for t in v if t not in a[k]]
        elif k == "notes": a[k] = "\n\n---\n\n".join(x for x in (a[k], v) if x)
        else: a[k] += v

SIG = {"q": lambda q: norm(q["question"]) + "|" + "|".join(sorted(map(norm, q.get("options", [])))), "fc": lambda c: norm(c["cat"]) + "|" + norm(c["front"]), "cs": lambda c: norm(c["title"]), "calc": lambda c: norm(c["name"]), "todo": lambda t: norm(t["t"]), "links": lambda l: l["u"]}
NAMES = {"q": "question", "fc": "flashcard", "cs": "cheat sheet title", "calc": "calculator", "todo": "task", "links": "link"}
TEXTS = {"q": "topic question hint explanation img", "fc": "cat front back img img2", "cs": "title badge", "calc": "name desc", "todo": "t", "links": "t u"}
def sound(f):
    """For --verify: a file from elsewhere can be damaged. Reports what is wrong and leaves it out, like the app does, so that the rest can still be checked."""
    def listed(o, k, kind, where):
        v = o.get(k); good = [x for x in v if isinstance(x, kind)] if isinstance(v, list) else []
        if v is not None and (not isinstance(v, list) or len(good) < len(v)): error(f"{where}: '{k}' is damaged" + (f" ({len(v) - len(good)} of {len(v)} items)" if isinstance(v, list) else ""))
        o[k] = good; return good
    def texts(o, ks, where):
        for k in ks.split():
            if not isinstance(o.get(k, ""), str): error(f"{where}: '{k}' must be text")
            if not isinstance(o.get(k), str): o[k] = ""
    def holder(o, k, where):
        if not isinstance(o.get(k), dict): error(f"{where}: '{k}' is missing or damaged"); o[k] = {}
        return o[k]
    if not isinstance(f, dict) or f.get("app") != "StudyWithDaddy" or f.get("kind") != "subject": error("this is not a StudyWithDaddy subject file"); return None
    texts(holder(f, "subject", "file"), "name", "subject"); f.setdefault("imgs", {}); holder(f, "imgs", "file")
    for n, p in enumerate(listed(f, "parts", dict, "file"), 1):
        texts(p, "name", f"subfolder {n}"); w = f"subfolder '{p['name'] or n}'"; d = holder(p, "data", w); listed(d, "topics", str, w); texts(d, "notes", w)
        for k, ks in TEXTS.items():
            for i, x in enumerate(listed(d, k, dict, w), 1):
                u = f"{w}, {NAMES[k]} {i}"; texts(x, ks, u)
                if not isinstance(x.get("id"), (str, int)): x["id"] = f"{k}~{i}"     # the app then makes one itself
                if k == "cs": listed(x, "points", str, u)
                if k == "q":
                    x["type"] = "input" if x.get("type") == "input" else "mc"; listed(x, "acceptedAnswers" if x["type"] == "input" else "options", str, u); c = x.get("correctIndex")
                    if x["type"] == "mc" and type(c) is not int: x["correctIndex"] = -1
    return f

def verify(f, building=True):
    """Checks the final result; also works on an export from the app."""
    if not f.get("parts"): error("the file has no content")
    for p in f.get("parts", []):
        d, sub = p["data"], p["name"]
        if not any(d.get(k) for k in SIG) and not d.get("notes"): (error if building else warn)(f"subfolder '{sub}' is empty")
        for k, sig in SIG.items():
            z, ids = {}, set()
            for x in d.get(k, []):
                g = sig(x)
                if g in z: error(f"subfolder '{sub}': duplicate {NAMES[k]}: {short(g)}")
                z[g] = 1
                if x["id"] in ids: error(f"subfolder '{sub}': duplicate id {x['id']}")
                ids.add(x["id"])
        for q in d.get("q", []):
            v, what = q["question"], ""
            if not v.strip(): what = "a question without text"
            elif q["type"] == "input": what = "" if any(x.strip() for x in q["acceptedAnswers"]) else "a type-in question without an answer"
            elif len(q["options"]) < 2 or not all(x.strip() for x in q["options"]): what = "a multiple-choice question with an empty option or fewer than two options"
            elif not 0 <= q["correctIndex"] < len(q["options"]): what = "a multiple-choice question without a correct answer"
            if what: error(f"subfolder '{sub}': {what}, so the app leaves it out of practice: “{short(v)}”")
            if not building: check_plain(f"subfolder '{sub}', question “{short(q.get('question'), 45)}”", *[x for x in [q.get("question"), q.get("hint"), q.get("explanation"), *(q["options"] if isinstance(q.get("options"), list) else [])] if isinstance(x, str)])
        if not building:
            for c in d.get("fc", []): check_plain(f"subfolder '{sub}', flashcard “{short(c.get('front'), 45)}”", c.get("front") or "", c.get("back") or "")
            for c in d.get("cs", []): check_plain(f"subfolder '{sub}', cheat sheet “{short(c.get('title'), 45)}”", c.get("title") or "", *c.get("points", []))
        ims = [q["img"] for q in d.get("q", []) if q.get("img")] + [c[k] for c in d.get("fc", []) for k in ("img", "img2") if c.get(k)]
        for i in ims:
            if i not in f.get("imgs", {}): error(f"subfolder '{sub}': image {i} is missing")
        mc = [q for q in d.get("q", []) if q.get("type") == "mc" and isinstance(q.get("options"), list) and 0 <= q.get("correctIndex", -1) < len(q["options"])]
        longest = [q for q in mc if len(q["options"][q["correctIndex"]]) > 1.12 * max([len(o) for i, o in enumerate(q["options"]) if i != q["correctIndex"]] or [0])]
        if len(mc) >= 8 and len(longest) > .4 * len(mc):
            warn(f"subfolder '{sub}': in {len(longest)} of {len(mc)} multiple-choice questions the correct answer is clearly the longest; make the options more alike. E.g.: " + "; ".join(short(q["question"], 45) for q in longest[:5]))
        ht = set(q.get("topic") for q in d.get("q", []))
        for t in d.get("topics", []):
            if t not in ht: warn(f"subfolder '{sub}': topic '{t}' has no questions")

def report(f):
    print(f"\nSubject: {f['subject']['name']}")
    for p in f["parts"]:
        d = p["data"]; print(f"  Subfolder: {p['name']}")
        for t in list(dict.fromkeys(d.get("topics", []) + [q["topic"] for q in d["q"]])):
            qs = [q for q in d["q"] if q["topic"] == t]; print(f"    {t}: {len(qs)} questions ({sum(q['type'] == 'mc' for q in qs)} multiple choice, {sum(q['type'] == 'input' for q in qs)} type-in)")
        cat = {}
        for c in d["fc"]: cat[c["cat"] or "no category"] = cat.get(c["cat"] or "no category", 0) + 1
        print(f"    {len(d['fc'])} flashcards" + (": " + ", ".join(f"{k} {v}" for k, v in cat.items()) if cat else ""))
        print(f"    {len(d['cs'])} cheat sheet items, {len(d['calc'])} calculators, {len(d['todo'])} tasks, {len(d['links'])} links, notes: {'yes' if d['notes'] else 'no'}")
    print(f"  Images: {len(f.get('imgs', {}))}")

def finish(ok):
    if UNVERIFIED: warn(f"{len(UNVERIFIED)} calculated questions without 'check' were not verified: " + ", ".join(UNVERIFIED[:15]) + (" ..." if len(UNVERIFIED) > 15 else ""))
    for x in WARNINGS: print("WARNING:", x)
    for x in ERRORS: print("ERROR:", x)
    print(f"\n{len(ERRORS)} errors, {len(WARNINGS)} warnings." + (" " + ok if not ERRORS else " Nothing was written." if ok else "")); sys.exit(1 if ERRORS else 0)

def main():
    for s in (sys.stdout, sys.stderr):
        try: s.reconfigure(encoding="utf-8", errors="replace")
        except Exception: pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sources", nargs="*"); ap.add_argument("-o", "--out"); ap.add_argument("--verify", metavar="FILE"); a = ap.parse_args()
    def load(p, say=error):
        try: return whole(json.load(open(p, encoding="utf-8-sig")), os.path.basename(p), say)
        except Exception as e: print(f"ERROR: {p} cannot be read: {e}"); sys.exit(1)
    if a.verify:
        f = sound(load(a.verify, warn))
        if f: verify(f, False); report(f)
        finish("")
    if not a.sources or not a.out: ap.error("give at least one source file and -o OUTPUT")
    subject, parts, imgs = {}, {}, {}
    for p in a.sources:
        b, nm = load(p), os.path.basename(p)
        if not isinstance(b, dict): error(f"{nm}: must be an object"); continue
        b = modern(b, nm); v = b.get("subject") if isinstance(b.get("subject"), dict) else {}
        if subject and v.get("name") and str(v["name"]).strip() != str(subject.get("name") or "").strip(): error(f"{nm}: subject name '{v['name']}' differs from '{subject.get('name')}'")
        subject = {**v, **subject}; sub = text(b.get("subfolder"), 60, nm, "subfolder", True); check_bare(nm, "subfolder", sub); d = build_part(b, os.path.dirname(os.path.abspath(p)), imgs, nm)
        similar = [k for k in parts if k != sub and norm(k) == norm(sub)]
        if similar: error(f"{nm}: subfolders '{sub}' and '{similar[0]}' differ only in spelling; use one name")
        if sub in parts: merge(parts[sub], d)
        else: parts[sub] = d
    unknown = set(subject) - set("name description icon colour exam no_subfolders".split())
    if unknown: error(f"subject: unknown field {', '.join(sorted(unknown))}")
    ic, col, ex = subject.get("icon") or "book", subject.get("colour") or "#2563EB", subject.get("exam") or ""
    if not isinstance(ic, str) or ic not in ICONS: error(f"icon '{ic}' does not exist (see references/format.md)")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(col)): error(f"colour '{col}' must look like #RRGGBB")
    if ex and not valid_date(ex): error("exam must be YYYY-MM-DD")
    if subject.get("no_subfolders") and len(parts) > 1: error("'no_subfolders' is not possible with several subfolders")
    name = text(subject.get("name"), 60, "subject", "name", True)
    f = {"app": "StudyWithDaddy", "kind": "subject", "v": 1, "exported": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
         "subject": {"name": name, "desc": text(subject.get("description"), 120, "subject", "description"), "icon": ic, "color": col, "sh": int(hashlib.sha1(name.encode()).hexdigest(), 16) % 4, "flat": bool(subject.get("no_subfolders")), "exam": ex},
         "parts": [{"name": k, "data": v} for k, v in parts.items()], "imgs": imgs}
    verify(f)
    for k, d in parts.items():
        nq, th = len(d["q"]), {q["topic"] for q in d["q"]}
        if re.match(r"\s*(?:\d+\s*(?:e|de|ste)?\s*)?(?:sem(?:ester)?|module|trimester|term)\b[\s.]*\d*\s*$", k, re.I): warn(f"subfolder '{k}' does not say what it is about; divide the material by chapter, unless the user asked for this name")
        if len(k) > 45: warn(f"subfolder '{k}' has a long name ({len(k)} characters); shorten it, because it is shown in the narrow sidebar")
        if nq > 60: warn(f"subfolder '{k}' has {nq} questions on {len(th)} topics; consider splitting it")
        if len(parts) > 2 and 0 < nq < 6: warn(f"subfolder '{k}' has only {nq} questions; consider merging it with a related one")
    size = len(json.dumps(f["parts"], ensure_ascii=False))
    if size > 1500000: warn(f"a lot of text ({size // 1024} KB); the app has limited storage, consider splitting it")
    out = a.out if a.out.endswith(".swd.json") else re.sub(r"(\.swd)?(\.json)?$", "", a.out) + ".swd.json"
    if not ERRORS:
        data, h = json.dumps(f, ensure_ascii=False).encode("utf-8"), None     # complete before the file is opened
        try:
            with open(out, "wb") as h: h.write(data)
        except OSError as e:
            error(f"{out} cannot be written: {e.strerror or e}")
            if h:     # the disk is full, for example: do not leave half a file behind
                try: os.remove(out)
                except OSError: warn(f"{out} is incomplete; delete it")
        else: report(f); print(f"  Written: {out} ({len(data) // 1024 + 1} KB)\n")
    finish("Ready to import.")

if __name__ == "__main__": main()
