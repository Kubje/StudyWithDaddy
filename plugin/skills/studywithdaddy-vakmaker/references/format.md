# Source format for `build_subject.py`

You write a simple JSON file (UTF-8) for each subfolder. The script converts it to the format of the app, creates ids, shuffles options and checks everything.

## Overview

```json
{
  "subject": { "name": "Automation", "description": "", "icon": "gear", "colour": "#F97316" },
  "subfolder": "2. Sensors",
  "topics": ["Inductive sensors", "Capacitive sensors", "Wiring"],
  "questions": [], "flashcards": [], "cheat_sheet": [], "calculators": [],
  "notes": "# Title\n...", "tasks": [], "links": []
}
```

- `subject.name` (max 60 characters) and `subfolder` (max 60) are required. Choose the subfolder according to the material, usually the chapter (see step 2 in SKILL.md). All lists are optional, but there has to be something in it.
- `description` (max 120), `icon`, `colour` and `exam` ("YYYY-MM-DD") only count if the subject is new.
- Several subfolders: give one source file per subfolder, each with the same `subject.name`. The order of the files is the order in the app. Sources with the same `subfolder` name are merged.
- `topics` (max 80 characters each) are the themes within the subfolder. Every question refers to one of those names with `topic`.
- A very small subject without subfolders: `"subfolder": "Content"` and `"no_subfolders": true` in `subject`.
- Source files with the Dutch field names of an earlier version (`vak`, `submap`, `vragen` and so on) still work.

## Text, formulas and code

This applies to questions, options, hints, explanations, flashcards, cheat sheet points and notes.

| You write | The app shows |
|---|---|
| `ρ · g · h`, `√2`, `Δp ≈ 5`, `m/s²`, `10⁻⁴` | exactly that. Unicode is the best choice for formulas on one line: they stay readable in lists and when searching |
| `P_abs`, `U_{L1}` | a subscript, if there are one to three letters before the `_` |
| `m^2`, `10^-3`, `x^(n+1)`, `x^n` | a power |
| `$\\frac{F}{A}$` in JSON (write each backslash twice) | a real formula in the sentence |
| `$$\\sum_{i=1}^{n} i$$` | a formula on its own line |
| `` `my_list.append(x_1)` `` | code, literally. Do this with every name from a program, otherwise `is_ok` becomes a subscript |
| `\n` | a new line |

Use `$...$` for what becomes unreadable on one line: fractions with more than one term, roots, sums, integrals, matrices. Part of LaTeX works between `$...$`:

- structure: `\frac` `\sqrt` `\sqrt[3]` `_` `^` `\text` `\mathrm` `\mathbf` `\left( \right)` `\begin{pmatrix}` `bmatrix` `vmatrix` `cases` (with `&` and `\\`)
- accents: `\vec` `\hat` `\bar` `\overline` `\dot` `\ddot` `\tilde`
- functions: `\sin` `\cos` `\tan` `\cot` `\arcsin` `\arccos` `\arctan` `\sinh` `\cosh` `\tanh` `\ln` `\log` `\exp` `\lim` `\max` `\min` `\det` `\gcd` `\mod`
- large: `\sum` `\prod` `\int` `\oint` `\iint`
- symbols: all Greek letters, `\cdot` `\times` `\div` `\pm` `\le` `\ge` `\ne` `\approx` `\equiv` `\sim` `\propto` `\to` `\rightarrow` `\Rightarrow` `\Leftrightarrow` `\in` `\notin` `\subset` `\cup` `\cap` `\forall` `\exists` `\perp` `\parallel` `\infty` `\partial` `\nabla` `\degree` `\ldots` `\cdots` `\angle`
- spaces: `\,` `\;` `\quad`

The app shows any other command or a forgotten brace as source code. The script checks every formula and warns about this.

Titles, names, topics, categories, tasks and the answers of type-in questions are plain text: no `$...$` there. Markdown only works in `notes`, HTML nowhere.

## Questions

Multiple choice, with the **correct answer always first** (the script shuffles):

```json
{ "topic": "Units", "question": "What is the SI unit of pressure?",
  "options": ["The pascal: 1 Pa = 1 N/m²", "The pascal: 1 Pa = 1 N/cm²", "The bar: 1 bar = 1 N/m²", "The atmosphere: 1 atm = 1 N/m²"],
  "explanation": "1 Pa = 1 N/m².", "hint": "" }
```

2 to 6 options, preferably 4.

Type-in question:

```json
{ "topic": "Hydrostatic pressure", "question": "What is the pressure due to the water column at a depth of 10 m, in kPa? (ρ = 1000 kg/m³, g = 9.81 m/s²)",
  "answers": ["98.1"], "tolerance": 1.5, "check": "1000*9.81*10/1000",
  "explanation": "P = ρ · g · h = 98 100 Pa = 98.1 kPa." }
```

- `answers`: every form that is correct. The first one is shown as the correct answer. Capitals, accents, spaces and decimal comma or point do not matter. For words, also give synonyms and abbreviations.
- Write numbers as text, with the decimal sign that the course uses ("98.1" or "98,1"), and never with a separator for thousands: the app reads "98,100" as 98.1.
- `tolerance`: permitted deviation in per cent, only for numbers. Choose 1 to 2 for calculations, 0 or nothing for exact numbers and years.
- `check`: Python expression with a decimal point. Available: `+ - * / **`, `sqrt sin cos tan asin acos atan log log10 exp radians degrees pi e abs round min max`. It is only used to verify the answer.
- Do not put the unit in the answer; the unit is in the question.

Both kinds can have an `image` (see below).

## Flashcards

One card tests one thing: the app plans each card separately.

```json
{ "category": "Pressure · exam question", "front": "State ...", "back": "1. ...\n2. ...", "front_image": "photo.jpg", "back_image": "diagram.svg" }
```

Max 80 characters for the category, 2000 for the front, 3000 for the back. Above about 900 characters a card gets long; better split it. Cards with a front of up to 95 and a back of up to 80 characters, without an image, take part in the Match game.

## Cheat sheet

```json
{ "title": "Units of pressure", "label": "Pressure", "points": ["1 atm = 101.3 kPa", "1 bar = 10⁵ Pa"] }
```

Keep `label` short (one or two words).

## Calculators

```json
{ "name": "Pressure at a depth", "explanation": "P = P₀ + ρ · g · h",
  "inputs": [ { "var": "rho", "label": "Density ρ", "unit": "kg/m³", "start": "1000" }, { "var": "h", "label": "Depth", "unit": "m", "start": "10" } ],
  "outputs": [ { "var": "pv", "label": "Liquid column", "unit": "kPa", "formula": "rho*9.81*h/1000", "decimals": 1, "expected": 98.1 } ] }
```

- Formulas: `+ - * / ^`, brackets, `pi`, `e` and `sqrt abs sin cos tan asin acos atan atan2 ln log log2 exp round floor ceil min max pow sign deg rad sind cosd tand root`. `log` is base 10, `sin` uses radians, `sind` uses degrees. Separate arguments with `;`.
- A decimal comma or point is allowed. A later output may use an earlier `var`.
- `expected` is optional: the result with the start values. The script evaluates every formula.
- Variables: letters (Greek too), digits and `_`, starting with a letter. Do not use the name of a function or constant.

## Notes, tasks, links

- `notes`: Markdown with `#`, `##`, `###`, lists, `**bold**`, `*italic*`, `` `code` ``, `> quote`, `---` and `- [ ] task`, plus formulas as above. No tables and no images.
- `tasks`: `{ "text": "Book p. 416: exercises 2 and 4", "date": "2026-06-01" }`. `date` is optional. Max 300 characters.
- `links`: `{ "title": "...", "url": "https://..." }`. Only addresses from the material or ones you have checked.

## Images

Give a path to a file (png, jpg, gif, webp, svg), relative to the source file. The script reduces photos to at most 1000 px and includes them in the file. Extra options: `{ "file": "scan.png", "rotate": 90, "crop": [left, top, right, bottom] }`, with `rotate` in degrees clockwise and `crop` in pixels of the rotated image.

Give an SVG a white background and a `width` and `height`, because the app also has a dark theme.

## Icons

bolt lightning · chip · pulse signal · battery · scope measuring instrument · flask chemistry · layers layers/materials · code programming · flag project · wrench engineering · warning statics · book general · calc arithmetic · sigma mathematics · pi · ruler geometry · atom physics · micro biology · leaf nature · tree · drop water · flame heat · sun energy · cloud weather · mountain geography · globe world · map · compass · landmark history · scale law · chart statistics · trend economics · brief business · heart health · cross care · users psychology · chat communication · lang languages · pencil writing · music · palette art · db database · term terminal · monitor computer · shield security · lock · car vehicles · plane aviation · magnet magnetism · hammer construction · cube 3D · bulb idea · target goal · trophy · clip planning · cap study · dumb sport · cup catering · star · gear mechanics/automation

## Colours

#2563EB #0EA5E9 #06B6D4 #14B8A6 #10B981 #16A34A #84CC16 #EAB308 #F59E0B #F97316 #DC2626 #F43F5E #DB2777 #D946EF #A855F7 #8B5CF6 #6366F1 #64748B #A8763E
