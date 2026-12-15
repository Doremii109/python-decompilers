# Python Decompiler Comparison

[Русский](README.ru.md) | English

A quick comparison of some Python decompilers I've come across.

> Telegram channel: https://t.me/doratools_channel

## Quick Overview

| Name | Python Versions | try/except Handling | Rating |
|---|---|---|---|
| [pylingual](https://pylingual.io/) | 3.8-3.15 | Poor | Weak decompiler |
| [pychaos](https://pychaos.io/) | 3.11-3.15 | Better than pylingual, but not by much | Slightly better than pylingual |
| [pycrune](https://github.com/hngocuyen/pycrune) | 3.8-3.15 | Needs testing. I'm too lazy to do it right now | ? |
| [pycdc-rs](https://github.com/ejfkdev/pycdc) | 2.0-3.15 | Better handling than the other candidates | Best among these, but not the best overall |
| [pycrefine](https://github.com/sahebbiswas/pycrefine) | 3.9-3.14 | Mediocre editing | Better than PyChaos in some ways |

---

## Detailed Overview

### 1. [Pylingual](https://pylingual.io/)

**Rating:** Weak decompiler.

- Supported Python versions: `3.8-3.15`.
- Poor decompilation quality.
- Struggles with `try/except` blocks.

**Verdict:** One of the weakest options on this list. Not the best choice when dealing with complex bytecode or exception-handling structures.

### 2. [PyChaos](https://pychaos.io/)

**Rating:** Average decompiler.

- Supported Python versions: `3.11-3.15`.
- Better decompilation quality than Pylingual.
- Handles `try/except` noticeably better.

**Verdict:** A more solid option than Pylingual. Still, don't expect perfect decompilation.

### 3. [PyCrune](https://github.com/hngocuyen/pycrune)

**Rating:** Honestly, no idea yet. Needs testing, but I'm too lazy for that right now.

- Supported Python versions: `3.8-3.15`.
- Written in C#.
- `try/except` handling quality is still unknown.

**Verdict:** This is a new project, so it definitely needs more testing. So far, it hasn't been performing very well. It failed to pass `tester.py` — while the other decompilers at least tried to decompile the bytecode, PyCrune simply crashed. Hopefully, the project gets more development and improves over time.

### 4. [pycdc-rs](https://github.com/ejfkdev/pycdc)

**Rating:** Good decompiler, but far from perfect.

- Supported Python versions: `2.0-3.15`.
- Written in Rust.
- Better decompilation quality than [pycdc](https://github.com/zrax/pycdc).
- Best `try/except` handling among the decompilers reviewed here.
- Despite its advantages, some code structures still get decompiled incorrectly.

**Verdict:** The best decompiler among the ones reviewed here, but not necessarily the best overall. It's also worth mentioning that it's the only one that managed to decompile `tester.py` without errors. Apparently, this is a completely standalone project rather than a rewrite of [pycdc](https://github.com/zrax/pycdc), but I'm not entirely sure about that.

### 5. [pycrefine](https://github.com/sahebbiswas/pycrefine)
**Rating:** Better than PyChaos in certain scenarios.

- Supported Python versions: `3.9-3.14`.
- Written in Python.
- With some independent improvements, this project could become a very good decompiler, especially since it's written in Python.
- `try/except` handling is better than PyChaos's.

**Verdict:** It's decent for basic use, but not the best choice for decompiling heavily obfuscated code. With enough improvements, it could potentially become a very good alternative to pycdc-rs.


---

### Final Ranking

| Rank | Project | Overall Rating |
|:---:|---|---|
| 🥇 | [pycdc-rs](https://github.com/ejfkdev/pycdc) | Best among those reviewed |
| 🥈 | [pycrefine](https://github.com/sahebbiswas/pycrefine) | Good option |
| 🥈 | [PyChaos](https://pychaos.io/) | Middle option |
| 🥉 | [Pylingual](https://pylingual.io/) | Weak option |
| ❔ | [PyCrune](https://github.com/hngocuyen/pycrune) | Not enough data |

> **Note:** All ratings are subjective and based on my personal observations. Supporting a specific Python version doesn't guarantee that all bytecode from that version can be decompiled correctly. This is especially true for complex `try/except` structures.

## 📝 Conclusion

For now, **pycdc-rs** looks like the most interesting project out of all the ones reviewed here. It delivers the best results when dealing with exception handling, although it's still far from perfect.

**PyChaos** is also worth checking out, and **PyCrune** is a project I'll be keeping an eye on.
