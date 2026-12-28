# JavaScript Tutorials (`javascript/`) — Coder & AccoTax

4K (`3840x2160 @ 60fps`) Bengali + English **JavaScript** video tutorials synced with the **Coder & AccoTax** curriculum:
**JavaScript from Zero to Ultra Expert & Enterprise Architect** (`https://codernaccotax.co.in/javascript/roadmap`).

> **Deferred-Render Ready:** This folder is prepared using the **author here, render later** workflow (see `render_workflow.html`). No final 4K MP4 is rendered until voiceover `.wav` clips are placed inside `media/audio/<slug>/`.

## Visual & Voiceover Design Standards
- **Left Panel (IDE Code Editor):** Monospace `Consolas` syntax-highlighted JavaScript with line numbers, live variable/scope annotations, and common error traps (`ReferenceError`, `TypeError`).
- **Right Panel (Visual Runtime):** Live Scope/Memory cards (`Global`, `Function`, `Block`), V8 Hoisting & TDZ timeline, and simulated Console output (`console.log`).
- **Voiceover (Bengali + English keywords):** JS keywords (`var`, `let`, `const`, `ReferenceError`, `setTimeout`, `console.log`) are spoken clearly in English inside natural Bengali narration.
- **Website Study Link & QR (optional):** Place `assets/qr_js_<topic>_notes.png` if you want a scannable QR card linking to the matching roadmap module.

## Synced Curriculum Roadmap (`codernaccotax.co.in/javascript/roadmap`)

### Segment 1 — Core Foundations & Syntax Mastery (Beginner)
1. **JS Runtime & Setup** — V8 Engine, Browser DevTools & VS Code (`js_runtime_setup_bengali`)
2. **Episode 1 (Started!) — `var`, `let`, `const`, Scope, Hoisting & TDZ** (`js_var_let_const_tdz_bengali`)
3. **Primitive Data Types & Type Coercion** (`js_data_types_coercion_bengali`)
4. **Operators, `==` vs `===`, `??`, `?.` & Logical Assignment** (`js_operators_modern_bengali`)
5. **Conditional Branching (`if-else`, `switch`, Ternary)** (`js_control_flow_bengali`)
6. **Loops & Iteration (`for`, `while`, `for...of`)** (`js_loops_algorithms_bengali`)

### Segment 2 — Functions, Scopes & Functional Programming (Intermediate)
7. **Function Declarations, Expressions & Arrow Functions**
8. **Execution Context, Lexical Scope & Closures**
9. **Higher-Order Functions, Callbacks & IIFE**
10. **Currying, Partial Application & Recursion**

### Segment 3 — Arrays, Iterables & High-Performance Data Processing
11. **Array Creation, Dense vs Sparse & V8 Packed/Holey Elements**
12. **Mutating vs Non-Mutating Methods (`push`, `slice`, `splice`)**
13. **Transformation Pipelines (`map`, `filter`, `reduce`, `flatMap`)**
14. **Sorting, Searching & Typed Arrays (`ArrayBuffer`, `Uint8Array`)**

### Later Segments (from Roadmap)
- Asynchronous JS (Event Loop, Promises, `async/await`), DOM Manipulation, ES Modules, Node.js, Microservices, WebAssembly, WebGPU & Client-side AI.

## Zero-Render Prep Check (Run Here)
```powershell
.\.venv\Scripts\python.exe -m py_compile javascript/js_var_let_const_tdz_bengali.py
.\.venv\Scripts\python.exe -c "import ast,pathlib; t=ast.parse(pathlib.Path('javascript/js_var_let_const_tdz_bengali.py').read_text('utf-8')); print([n.name for n in t.body if isinstance(n,ast.ClassDef)])"
```

## Render Later (After Placing Audio WAVs)
Place the 5 segment `.wav` clips inside `media/audio/js_var_let_const_tdz_bengali/` matching `SEGMENT_IDS`, then run:

```powershell
# Draft check (480p15)
.\.venv\Scripts\manim.exe --disable_caching -ql -p javascript/js_var_let_const_tdz_bengali.py JSVarLetConstTDZBengali

# Final 4K (2160p60) + organize into ./videos/javascript/
.\.venv\Scripts\manim.exe --disable_caching javascript/js_var_let_const_tdz_bengali.py JSVarLetConstTDZBengali
.\.venv\Scripts\python.exe common/organize_videos.py
```
