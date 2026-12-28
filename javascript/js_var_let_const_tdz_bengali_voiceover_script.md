# Bengali Voiceover Script: JavaScript `var` vs `let` vs `const`, Hoisting & TDZ

**Series:** Coder & AccoTax — JavaScript from Zero to Ultra Expert (Segment 1)  
**Web Roadmap:** `https://codernaccotax.co.in/javascript/roadmap`  
**Recommended Voice:** AI Awaaz — `Sukanta Hui Bengali new` (`AIA-K8H7-N9JZ-5AKE`, `v2`, `auto`)  
**Python Script:** `javascript/js_var_let_const_tdz_bengali.py` (`JSVarLetConstTDZBengali`)  
**Audio Folder:** `media/audio/js_var_let_const_tdz_bengali/` (5 `.wav` clips, exact filenames below)

> **Pronunciation Note:** Keep JavaScript keywords (`var`, `let`, `const`, `undefined`, `ReferenceError`, `TypeError`, `TDZ`, `setTimeout`, `console.log`, `V8 Engine`, `window`) in crisp English inside natural Bengali narration.

---

| Segment ID (WAV filename) | Visual Cue | Bengali Voiceover Script |
| --- | --- | --- |
| `seg_01_intro.wav` | Title banner + 3-column comparison cards (`var`, `let`, `const`) appear; Scope, Redeclare, Reassign & `window` badges light up. | *"Coder & AccoTax-এর JavaScript মাস্টারক্লাসে স্বাগতম! আমাদের রোডম্যাপের প্রথম কোর টপিক হলো — `var`, `let`, আর `const`-এর আসল পার্থক্য। শুরুতেই দেখুন: `var` হলো function-scoped, তাই ব্লকের বাইরেও চলে আসে। কিন্তু `let` আর `const` হলো block-scoped, মানে curly braces-এর ভেতরেই সীমাবদ্ধ থাকে। `let`-এ মান বদলানো যায়, `const`-এ reassignment করলে `TypeError` আসে, আর একই scope-এ `let` বা `const` আবার declare করলে `SyntaxError` হয়!"* |
| `seg_02_hoisting_tdz.wav` | IDE highlights `testTDZ()` function (`legacyTax` & `taxRate`). Right panel splits into **Creation Phase** and **Execution Phase**, showing `legacyTax = undefined` vs `taxRate = <uninitialized>` in red TDZ zone. | *"এবার চলুন V8 Engine-এর ভেতরে দেখি Hoisting আর Temporal Dead Zone বা TDZ কীভাবে কাজ করে। কোড চলার আগেই engine সব declaration খুঁজে মেমরিতে জায়গা তৈরি করে। `var legacyTax`-কে শুরুতেই `undefined` দিয়ে initialize করা হয়, তাই আগে `console.log` করলে `undefined` প্রিন্ট হয়। কিন্তু `let taxRate` আর `const` hoist হলেও initialize হয় না! declaration লাইনের আগের এই বিপজ্জনক জায়গাটাই হলো TDZ — এখানে access করলেই `ReferenceError` ছুড়ে দেবে!"* |
| `seg_03_loop_trap.wav` | Two side-by-side `for` loops with `setTimeout`: top loop (`var i`) shows ONE shared box turning `5` → prints `5, 5, 5, 5, 5`. Bottom loop (`let i`) spawns 5 separate memory boxes `0..4` → prints `0, 1, 2, 3, 4`. | *"ক্লাসরুম ল্যাবের সবচেয়ে বিখ্যাত ট্র্যাপ হলো loop-এর ভেতর `setTimeout`! `var i` দিয়ে লুপ চালালে মেমরিতে মাত্র একটিই `i` থাকে। লুপ শেষ হয়ে `i`-এর মান `5` হয়ে গেলে, পরে callback চলে আর পাঁচবারই `5` প্রিন্ট করে! কিন্তু `let i` ব্যবহার করলে প্রতিটি iteration-এর জন্য আলাদা আলাদা মেমরি instance তৈরি হয় — তাই আউটপুট একদম ঠিকঠাক `0, 1, 2, 3, 4` আসে!"* |
| `seg_04_window_module.wav` | Right panel compares Classic Script (`window.x` polluted by `var`) vs ES Module (`type="module"` isolated module scope + automatic strict mode). | *"আরেকটি জরুরি পার্থক্য মনে রাখুন: সাধারণ browser script-এ global `var` লিখলে সেটি `window` object-এ যুক্ত হয়ে global scope নোংরা করে। কিন্তু `let` আর `const` `window`-তে যুক্ত হয় না। আর আধুনিক ES Module, অর্থাৎ `type="module"`-এ প্রতিটি ফাইলের নিজস্ব module scope থাকে এবং strict mode স্বয়ংক্রিয়ভাবে চালু থাকে!"* |
| `seg_05_summary_qr.wav` | Green **Best Practice Rule** card appears (`const` by default → `let` if reassigning → avoid `var`), followed by study roadmap URL `codernaccotax.co.in/javascript/roadmap`. | *"তাহলে সেরা নিয়ম কী? সবসময় default হিসেবে `const` ব্যবহার করুন। মান বদলাতে হলে `let` নিন। আর পুরোনো `var` এড়িয়ে চলুন, যাতে hoisting বা loop bug না আসে। পুরো জাভাস্ক্রিপ্ট রোডম্যাপ, ল্যাব ও নোটসের জন্য ভিজিট করুন `codernaccotax.co.in/javascript/roadmap`। দেখা হচ্ছে পরের পর্বে!"* |

---

## Quick Checklist Before Rendering Later
1. Generate the 5 `.wav` clips using the exact names above into:
   `media/audio/js_var_let_const_tdz_bengali/`
2. (Optional) Save a QR code for `https://codernaccotax.co.in/javascript/roadmap` as:
   `assets/qr_js_var_let_const_notes.png`
3. Run the render command:
   ```powershell
   .\.venv\Scripts\manim.exe --disable_caching javascript/js_var_let_const_tdz_bengali.py JSVarLetConstTDZBengali
   ```
   Manim will automatically measure each WAV's exact duration, align subtitles, and update `javascript/js_var_let_const_tdz_bengali.srt`!
