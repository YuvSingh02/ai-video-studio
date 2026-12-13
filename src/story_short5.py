# YouTube Short (rendered 16:9 by the engine, then `engine.py vertical` -> 1080x1920 with burned captions). Facts checked 2026-12-13.
# Same content rules as story_epstein_doc.py: no victims/minors, no implied guilt, AI paperwork labelled, no fabricated documents.
def A(img, motion, **o): return dict(t="ai", img=img, motion=motion, **o)
def I(q, **o): return dict(t="img", q=q, **o)
def G(kind, **o): return dict(t="gfx", kind=kind, **o)
P = []
def para(ch, text, vis, tail=0.0): P.append(dict(ch=ch, text=text, vis=vis, tail=tail))
ARCH = "a vast dim government records archive, endless rows of grey metal shelves stacked with cardboard document boxes, single overhead lights, dust in the air"
PAGES = "macro photo of plain white paper sheets stacked on a dark desk, each sheet covered only by thick solid black horizontal bars, no letterhead, no seal, no emblem, no logo, no stamps, no readable words, soft side light, shallow depth of field"
TTS_FIX = {"FBI": "F.B.I.", "DOJ": "D.O.J.", "2025": "twenty twenty-five", "2026": "twenty twenty-six"}
DISCLOSURE = ("AI DISCLOSURE: Scenes marked 'AI-generated illustration' are synthetic, not real footage or real documents. Narration and music are "
              "AI-generated. Building photos: Wikimedia Commons (credits below). This video does not accuse any individual of wrongdoing.")
STYLE = {"voice": "am_michael+am_fenrir", "grade": "cool", "music_vol": 0.10, "sfx": True, "transitions": True, "grain": 2}
HASHTAGS = "#EpsteinFiles #Shorts #Congress #Transparency #News"
TAGS = "epstein files, efta ii, transparency act, congress, justice department, shorts"
SOURCES = [
    "U.S. DOJ press release, Jan. 30, 2026: https://www.justice.gov/opa/pr/department-justice-publishes-35-million-responsive-pages-compliance-epstein-files",
    "NBC Los Angeles - DOJ statement that some documents contain untrue claims: https://www.nbclosangeles.com/news/national-international/justice-department-reviewing-epstein-related-files-withheld/3854061/",
    "The New York Times via GV Wire, Dec. 9, 2026: https://gvwire.com/2026/12/09/these-documents-are-missing-from-the-epstein-files/",
]
TITLE = "Short 5 The Biggest Misconception About the Epstein Files"
CHAPTERS = ["Short"]
para(0, "Being named in the Epstein files does not mean someone committed a crime. And here's why that distinction matters.", [
    G("stat", main="NAMED", sub="is not the same as guilty", red=True),
    A(PAGES, "slow slide across the redacted pages")])
para(0, "Millions of pages of investigative records contain everything from established evidence to unverified tips.", [
    A("rows of closed archive document boxes on metal shelving in a dim records room, numbered labels without readable names", "slow lateral camera move"),
    G("stat", count=(0, 3.5), fmt="{:.1f} MILLION PAGES", src="Source: U.S. DOJ")])
para(0, "A person's name might appear because they were a witness, a contact, or someone another person mentioned.", [
    G("cards", items=[("WITNESS", ""), ("CONTACT", ""), ("MENTIONED", "by someone else")])])
para(0, "Even the Justice Department has said some documents contain untrue claims. That's why the real story isn't a list of famous names.", [
    I("Robert F. Kennedy Department of Justice Building"),
    G("cards", title="THREE DIFFERENT THINGS", items=[("MENTIONED", ""), ("ALLEGED", ""), ("PROVEN", "")])])
para(0, "It's what the evidence establishes, what remains unanswered, and whether the government met its legal obligations. Watch the full documentary through the related video.", [
    A("an empty federal courtroom with wooden benches, soft daylight through tall windows, no people", "slow dolly forward"),
    G("maintitle", main="THE EPSTEIN FILES", sub="What's still missing?")], tail=1.0)
MUSIC = {0: "serious thoughtful documentary pulse, soft piano and low strings, calm tension, instrumental"}
TITLE_OPTIONS = ["The Biggest Misconception About the Epstein Files"]
DESCRIPTION = "Appearing in a government record is not evidence of a crime. Mentioned, alleged and proven are three different things."
THUMB_PROMPT = "a courtroom gavel on a desk next to a stack of blurred redacted papers, dramatic light, cinematic, no text"
THUMB_TEXT = [[("NAMED", False), ("DOES NOT MEAN", False), ("GUILTY", True)]]

# Keyword pop-up stickers (trending kinetic text), timed to the spoken phrase
POPS = [('does not mean someone committed a crime', 'NAMED IS NOT GUILTY'), ('unverified tips', 'UNVERIFIED TIPS'), ('a witness, a contact', 'WITNESS • CONTACT'), ('untrue claims', 'SOME CLAIMS UNTRUE'), ('legal obligations', 'FOLLOW THE LAW')]
KEYWORDS = ["MISSING", "CONGRESS", "DOJ", "FBI", "LAW", "COURT", "EVIDENCE", "SURVIVORS", "TRANSPARENCY", "SENATE", "HOUSE"]
