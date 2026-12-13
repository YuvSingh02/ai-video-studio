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
    "Epstein Files Transparency Act, Public Law 119-38: https://www.congress.gov/119/plaws/publ38/PLAW-119publ38.htm",
    "The New York Times via GV Wire, Dec. 9, 2026: https://gvwire.com/2026/12/09/these-documents-are-missing-from-the-epstein-files/",
    "Law Commentary - EFTA II passes House 419-4: https://www.lawcommentary.com/articles/epstein-files-bill-house-419-4-senate",
    "OPB/NPR - Senate passes EFTA II: https://www.opb.org/article/2026/12/02/epstein-files-transparency-act-ii-passes-in-congress/",
]

TITLE = "Short 1 America Got Millions of Epstein Files So What's Missing"
CHAPTERS = ["Short"]
para(0, "America was given three and a half million pages of Epstein records. And reporters are still finding documents they can't account for.", [
    G("stat", count=(0, 3.5), fmt="{:.1f} MILLION PAGES", src="Source: U.S. DOJ, Jan. 30, 2026"),
    A("towering stacks of white paper documents piling up on a long table in a dark room, papers drifting down from above, cinematic light", "sheets of paper keep falling onto the growing stacks, fast push-in")])
para(0, "In November 2025, a federal law ordered the Justice Department to release its Epstein records, with certain exceptions. Millions of pages followed.", [
    I("United States Capitol west front"),
    G("timeline", items=[("NOV 2025", "Law signed"), ("JAN 2026", "~3.5M pages"), ("DEC 2026", "Gaps reported")]),
    A(ARCH, "slow dolly forward down the aisle")])
para(0, "But on December 9, 2026, a New York Times investigation identified dozens of records apparently absent from the public release.", [
    G("attachment", head="FILE INDEX", file="referenced record", miss="NOT IN THE RELEASE", miss_at=2.0),
    A(PAGES, "slow slide across the redacted pages")])
para(0, "Among them? Summaries of FBI interviews, including one with Epstein's personal banker.", [
    I("J. Edgar Hoover Building"),
    G("cards", items=[("FBI 302s", "interview summaries"), ("BANKER", "interview summary")])])
para(0, "The Justice Department maintains it complied with the law. But Congress has now passed a second transparency bill.", [
    I("Robert F. Kennedy Department of Justice Building"),
    G("vote", yes=419, no=4, title="HOUSE VOTE - EFTA II", sub="Senate: unanimous consent")])
para(0, "So what exactly is missing? And could the new law change everything? That's what we break down in our upcoming documentary.", [
    I("United States Capitol at night"),
    G("maintitle", main="THE EPSTEIN FILES", sub="What's still missing?")], tail=1.0)
MUSIC = {0: "low cinematic pulse, restrained suspense, deep synth bass, ticking, modern investigative, instrumental"}
TITLE_OPTIONS = ["3.5 Million Pages of Epstein Files. So What's Missing?"]
DESCRIPTION = "A New York Times investigation found dozens of records apparently missing from the Epstein files release. Here's what we know, and what we don't."
THUMB_PROMPT = "a dim government records archive with an empty shelf slot glowing, cinematic, no text, no people"
THUMB_TEXT = [[("3.5 MILLION", False), ("PAGES", False), ("WHAT'S MISSING?", True)]]

# Keyword pop-up stickers (trending kinetic text), timed to the spoken phrase
POPS = [('three and a half million pages', '3.5M PAGES'), ("can't account for", 'UNACCOUNTED FOR'), ('dozens of records', 'DOZENS MISSING'), ('personal banker', 'FBI: BANKER INTERVIEW'), ('complied with the law', 'DOJ: WE COMPLIED'), ('second transparency bill', 'LAW #2'), ('change everything', 'GAME CHANGER?')]
KEYWORDS = ["MISSING", "CONGRESS", "DOJ", "FBI", "LAW", "COURT", "EVIDENCE", "SURVIVORS", "TRANSPARENCY", "SENATE", "HOUSE"]
