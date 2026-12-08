# ✍️ Writing a story

A story file is plain Python. Copy [`src/story_nokia.py`](../src/story_nokia.py) and change the content.

## Structure

```python
TITLE = "How Nokia Lost Everything"
CHAPTERS = ["Intro", "Chapter one title", ...]          # index 0 is always the intro

para(chapter_index, "Narration text read by the voice.", [visual, visual, ...], tail=0.0)
```

- **~1,700 words** of narration ≈ 12 minutes at ~155 words per minute.
- **2–3 visuals per paragraph.** Each visual gets an equal share of the paragraph's audio time (AI clips max ~7 s).
- `tail=9.0` on the last paragraph leaves room for YouTube end-screen elements.

## Visual types

| Code | Result | Tips |
|---|---|---|
| `A("first frame", "motion")` | AI video clip | Describe lighting, era, location. **No real people, brands or logos.** Keep the motion simple (camera move + 1 action). |
| `I("search words", pick=0)` | Wikimedia Commons photo | Products, buildings, places. `pick=1` takes the second search result. |
| `G("stat", main="1998", sub="…", src="Source: …", red=False)` | Big animated statement | `count=(0, 250), fmt="{:,.0f} MILLION"` animates a counter instead of `main`. |
| `G("line", title=…, pts=[("2007", 49.4), …], src=…)` | Animated line chart | Values in %. |
| `G("quote", text=…, by=…)` | Typewriter quote | Keep quotes short and attributed. |
| `G("timeline", items=[("1865", "First mill"), …])` | Timeline | 3–4 items. |
| `G("trio", title=…, items=[(4, "%", "of GDP"), …])` | Three animated counters | |
| `G("lesson", num=1, main="…")` | Lesson card | |
| `G("tenphones", title=…, sub=…)` | "4 out of 10" icon graphic | |
| `G("maintitle", main=…, sub=…)` / `G("endscreen")` | Title card / subscribe end screen | |

Overlays (add to any visual): `ch=(3, "THE BIG BET")` for a chapter card, `lt="LONDON - FEBRUARY 2011"` for a lower third.

## YouTube package (bottom of the story file)

`TITLE_OPTIONS`, `DESCRIPTION`, `HASHTAGS`, `TAGS`, `THUMB_PROMPT`, `THUMB_TEXT`, `MUSIC` (one mood per chapter), `SOURCES` (your citations) and `TTS_FIX` (pronunciations such as `"3310": "thirty-three ten"`).

## Checklist before rendering

- [ ] Every number and date checked against a source in `SOURCES`
- [ ] No real person described in any `A(...)` prompt
- [ ] Hook in the first 30 seconds, clear chapter turns, a question for comments at the end
- [ ] Step 5 reports 145–165 wpm
