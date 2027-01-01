# JavaScript Funny Tricks — Vertical Social Media Shorts (`9:16`)

Short-form (**~25–35s**), high-energy, educational **JavaScript mind-benders** designed for **Instagram Reels, YouTube Shorts, TikTok, LinkedIn, and WhatsApp Status**.

Every trick looks funny or broken at first glance — then reveals the **exact ECMAScript rule** behind it so students become sharper debuggers and ace interviews.

## Format & Quality Spec
- **Aspect Ratio:** `9:16` Vertical Portrait (`frame_width = 9.0`, `frame_height = 16.0`)
- **Draft Check:** `540x960 @ 15fps` (fast layout & safe-zone verification)
- **Standard Social HD:** `1080x1920 @ 60fps` (native upload size for Reels / Shorts / TikTok)
- **4K Vertical Master:** `2160x3840 @ 60fps` (true 4K vertical mastering — `4x` pixels of `1080x1920`)
- **Target Duration:** `25–35 seconds` per Short
- **Voice:** `AIA-NZ54-BTS3-VZW5` (*Sukanta English v3*, `model: "v2"`, `language: "en-IN"`)
- **Safe Zone:** Core visuals inside `x ∈ [-3.9, +3.9]`, `y ∈ [-5.8, +6.6]` so app UI never overlaps code or captions.

## 20-Episode Curriculum List

### Series A — Type Coercion Comedy
| # | Title / Hook | What Students Actually Learn |
|---|---|---|
| 01 | `[] == ![]` is `true`?! | `ToBoolean`, `ToPrimitive`, `ToNumber` & why `===` saves lives |
| 02 | `"b" + "a" + +"a" + "a"` → `"baNaNa"` | Unary `+` numeric conversion and `NaN` propagation |
| 03 | `0.1 + 0.2 === 0.3` is `false`! | IEEE 754 binary floating-point precision |
| 04 | `typeof NaN === "number"` (and `NaN !== NaN`) | Spec definition of `NaN` and why `Number.isNaN()` exists |
| 05 | `[] + {}` vs `{} + []` | Block vs object literal parsing & string coercion |

### Series B — Operators, Comparisons & Sorting Traps
| # | Title / Hook | What Students Actually Learn |
|---|---|---|
| 06 | `1 < 2 < 3` is `true`, `3 > 2 > 1` is `false`! | Left-to-right chaining converts booleans to `1`/`0` |
| 07 | `Math.max() < Math.min()` is `true`! | Identity elements (`-Infinity` vs `Infinity`) |
| 08 | `[10, 2, 1].sort()` → `[1, 10, 2]` | Default UTF-16 string sort vs numeric comparator |
| 09 | `null >= 0` is `true`, `null == 0` is `false`! | Relational vs abstract equality coercion rules |
| 10 | `"11" + 1 === "111"`, `"11" - 1 === 10` | `+` concatenation priority vs `-` numeric coercion |

### Series C — Functions, Scope & Array Surprises
| # | Title / Hook | What Students Actually Learn |
|---|---|---|
| 11 | `for (var i = 0; i < 3; i++) setTimeout(...)` → `3, 3, 3` | Function-scoped `var` closure trap vs block-scoped `let` |
| 12 | `return\n{ ok: true }` returns `undefined`! | Automatic Semicolon Insertion (ASI) |
| 13 | `[1, 2, 3].map(parseInt)` → `[1, NaN, NaN]` | Callback arguments (`value, index`) colliding with `radix` |
| 14 | `const arr = [1, 2]; arr.length = 0;` | `const` protects the binding, not the object; sparse arrays |
| 15 | Calling a function before its line: works vs crash! | Hoisting vs Temporal Dead Zone (TDZ) |

### Series D — Quirky Built-ins & Interview Party Tricks
| # | Title / Hook | What Students Actually Learn |
|---|---|---|
| 16 | `typeof null === "object"` | The historic 1995 type-tag bug preserved for web compat |
| 17 | `true + true + true === 3` | Booleans coerce to `1` and `0` in arithmetic |
| 18 | `"🚀".length === 2` | UTF-16 surrogate pairs & why `Array.from()` matters |
| 19 | `{ a: 1 } === { a: 1 }` is `false` | Reference identity vs value equality |
| 20 | Making `a == 1 && a == 2 && a == 3` be `true`! | Custom `valueOf()` / `Symbol.toPrimitive` hooks |

## Output Folder Layout (Zero Extra Disk Space via Hardlinks)
After rendering, run `.\.venv\Scripts\python.exe common/organize_videos.py` to keep final outputs neatly sorted in `./videos/`:
```
videos/
  js_funny_tricks/
    4k_vertical/   # True 4K 2160x3840 @ 60fps (01_JSShort01EmptyArray.mp4 + .srt)
    hd_vertical/   # Full HD 1080x1920 @ 60fps (when rendered)
```

## Render Commands
```powershell
# Fast draft check (540x960 @ 15fps)
.\.venv\Scripts\manim.exe --disable_caching -r 540,960 --fps 15 js_funny_tricks/01_empty_array_eq_not_array.py JSShort01EmptyArray

# Standard Social Media Full HD Vertical (1080x1920 @ 60fps)
.\.venv\Scripts\manim.exe --disable_caching -r 1080,1920 --fps 60 js_funny_tricks/01_empty_array_eq_not_array.py JSShort01EmptyArray

# True 4K Vertical Master (2160x3840 @ 60fps)
.\.venv\Scripts\manim.exe --disable_caching -r 2160,3840 --fps 60 js_funny_tricks/01_empty_array_eq_not_array.py JSShort01EmptyArray

# Organize all final videos + SRTs into ./videos/
.\.venv\Scripts\python.exe common/organize_videos.py
```
