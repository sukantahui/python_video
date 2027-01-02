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

## Season 2 — 20 More Mind-Benders (`#21`–`#40`)

### Series E — Numbers, Strings & Parsing Madness
| # | Title / Hook | What Students Actually Learn |
|---|---|---|
| 21 | `parseInt(0.0000005)` → `5`?! | Scientific notation `"5e-7"` coerced to string first |
| 22 | `9999999999999999 === 10000000000000000` → `true` | IEEE 754 `MAX_SAFE_INTEGER` & when to use `BigInt` |
| 23 | `typeof (typeof 1)` → `"string"` | `typeof` always returns a lowercase type-name string |
| 24 | `(![] + [])[+[]]` → `"f"` | How JSFuck builds strings from booleans & arrays |
| 25 | `0 == "0"` & `0 == []`, yet `"0" == []` is `false`! | Why loose equality `==` is NOT transitive |

### Series F — Arrays, Sparse Holes & Object Tricks
| # | Title / Hook | What Students Actually Learn |
|---|---|---|
| 26 | `[,,,].length` → `3` | Trailing comma rule & sparse array holes |
| 27 | `[, , ,].map(() => 1)` → `[ <3 empty items> ]` | Array methods skip uninitialized sparse slots |
| 28 | `[1, 2] + [3, 4]` → `"1,23,4"` | `+` calls `Array.prototype.toString()` & joins strings |
| 29 | `new Array(3)` vs `new Array("3")` | Overloaded `Array` constructor gotcha |
| 30 | `Object.is(NaN, NaN)` vs `Object.is(+0, -0)` | `SameValue` equality vs `===` |

### Series G — Functions, `this` & Async Mind-Benders
| # | Title / Hook | What Students Actually Learn |
|---|---|---|
| 31 | `log(1); setTimeout(log(2), 0); log(3)` → `1, 3, 2` | Call stack finishes before timer callbacks run |
| 32 | `Promise.resolve().then(...)` beats `setTimeout(..., 0)` | Microtask queue priority over macrotask queue |
| 33 | `let x = 1; { log(x); let x = 2; }` → `ReferenceError` | Block-level TDZ shadows outer variable |
| 34 | `((a, b = 2, c) => {}).length` → `1` | `Function.length` stops at the first default param |
| 35 | `{ x: 42, f: () => this.x }.f()` → `undefined` | Arrow functions capture lexical `this`, not caller |

### Series H — Deep JS Gotchas & Season 2 Finale
| # | Title / Hook | What Students Actually Learn |
|---|---|---|
| 36 | `delete arr[1]` keeps `arr.length` unchanged! | `delete` creates sparse holes; use `splice()` instead |
| 37 | `try { return 1; } finally { return 2; }` → `2` | `finally` silently overrides pending returns & throws |
| 38 | `Math.round(-1.5)` → `-1` (NOT `-2`!) | JS rounds half-integers toward `+Infinity` |
| 39 | `"foo" instanceof String` is `false` | Primitive values vs boxed `new String()` wrappers |
| 40 | **Season 2 Finale:** `1 / 0 === 1 / -0` is `false`! | `+Infinity`, `-Infinity`, signed zero & `Infinity - Infinity` |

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
