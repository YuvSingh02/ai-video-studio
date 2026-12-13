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
TITLE = "Short 2 Congress Just Passed Another Epstein Bill"
CHAPTERS = ["Short"]
para(0, "Four hundred nineteen members of the House voted yes. Just four voted no. And the issue was the Epstein files.", [
    G("vote", yes=419, no=4, title="HOUSE VOTE - DEC. 1, 2026", src="Source: U.S. House Clerk"),
    I("United States House of Representatives chamber")])
para(0, "Congress has passed a second Epstein Files Transparency Act. But this bill isn't simply asking the government to release more documents.", [
    I("United States Capitol west front"),
    G("stat", main="H.R. 9694", sub="Epstein Files Transparency Act II", src="Source: congress.gov / NPR")])
para(0, "It's designed to give survivors, state attorneys general, and members of Congress a way to challenge the Justice Department in court.", [
    G("cards", title="WHO COULD SUE", items=[("SURVIVORS", ""), ("STATE AGs", ""), ("CONGRESS", "")]),
    I("E. Barrett Prettyman United States Courthouse")])
para(0, "That could fundamentally change how the disclosure law is enforced. Both chambers passed it. But passing Congress doesn't automatically make a bill law.", [
    A("a judge's wooden gavel resting on a desk in an empty courtroom, soft window light, no people", "slow push-in on the gavel"),
    I("White House north portico"),
    G("stat", main="NOT YET LAW", sub="as of Dec. 13, 2026")])
para(0, "And that distinction matters. Our full documentary explains what was released, what reporters couldn't find, and what this new bill could change.", [
    G("maintitle", main="THE EPSTEIN FILES", sub="What's still missing?")], tail=1.0)
MUSIC = {0: "tense political documentary pulse, steady low strings, light percussion, modern, instrumental"}
TITLE_OPTIONS = ["Congress Just Passed Another Epstein Bill (419-4)"]
DESCRIPTION = "The House voted 419-4 and the Senate passed it by unanimous consent. What the Epstein Files Transparency Act II would change, and what it wouldn't."
THUMB_PROMPT = "the United States Capitol dome at dusk, dramatic sky, cinematic, no text, no people"
THUMB_TEXT = [[("419", True), ("YES", False), ("4 NO", False)]]

# Keyword pop-up stickers (trending kinetic text), timed to the spoken phrase
POPS = [('voted yes', '419 YES'), ('Just four voted no', '4 NO'), ('challenge the Justice Department in court', 'SUE THE DOJ'), ("doesn't automatically make a bill law", 'NOT LAW YET'), ('that distinction matters', 'WHY IT MATTERS')]
KEYWORDS = ["MISSING", "CONGRESS", "DOJ", "FBI", "LAW", "COURT", "EVIDENCE", "SURVIVORS", "TRANSPARENCY", "SENATE", "HOUSE"]
