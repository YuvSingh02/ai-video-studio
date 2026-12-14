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
STYLE = {"voice": "am_michael+am_fenrir", "grade": "cool", "music_vol": 0.07, "sfx": True, "transitions": True, "grain": 2}
HASHTAGS = "#EpsteinFiles #Shorts #Congress #Transparency #News"
TAGS = "epstein files, efta ii, transparency act, congress, justice department, shorts"
SOURCES = [
    "U.S. DOJ press release, Jan. 30, 2026: https://www.justice.gov/opa/pr/department-justice-publishes-35-million-responsive-pages-compliance-epstein-files",
    "Epstein Files Transparency Act, Public Law 119-38: https://www.congress.gov/119/plaws/publ38/PLAW-119publ38.htm",
    "The New York Times via GV Wire, Dec. 9, 2026: https://gvwire.com/2026/12/09/these-documents-are-missing-from-the-epstein-files/",
    "Law Commentary - EFTA II passes House 419-4: https://www.lawcommentary.com/articles/epstein-files-bill-house-419-4-senate",
    "OPB/NPR - Senate passes EFTA II: https://www.opb.org/article/2026/12/02/epstein-files-transparency-act-ii-passes-in-congress/",
]

TITLE = "Short 4 How Reporters Found Gaps in the Epstein Files"
CHAPTERS = ["Short"]
para(0, "Sometimes the most important clue in an investigation isn't the document you find. It's the one you can't.", [
    A("a single empty slot on a full archive shelf, all other boxes in place, a beam of light falling on the gap", "fast push-in toward the empty slot"),
    G("stat", main="THE MISSING CLUE", sub="")])
para(0, "On December 9, New York Times reporters revealed how they identified gaps in the Epstein files.", [
    A("a dark newsroom at night, desks with monitors showing blurred documents, no readable text, no people", "slow tracking shot past the desks"),
    G("stat", main="DEC. 9, 2026", sub="The New York Times investigation")])
para(0, "They looked at records that referenced other materials, then searched for those materials in the public archive.", [
    A("a computer monitor in a dark office showing a blurred grid of document thumbnails, nothing readable", "slow push-in toward the glowing screen"),
    A(ARCH, "slow dolly forward down the aisle")])
para(0, "Imagine finding an email that mentions an important attachment. But you can't find the attachment.", [
    G("attachment", head="EMAIL", file="attachment.pdf", miss="CAN'T FIND IT", miss_at=2.2)])
para(0, "That's one way to spot a potential gap, without knowing what's inside the missing document. It doesn't prove a cover-up. But it raises a question worth investigating.", [
    G("cards", items=[("A GAP", "can be spotted"), ("NOT PROOF", "of a cover-up"), ("A QUESTION", "worth asking")]),
    A(PAGES, "slow focus pull")])
para(0, "Our full documentary breaks down the missing records, and the new bill in Congress. Tap the related video to watch.", [
    G("maintitle", main="THE EPSTEIN FILES", sub="What's still missing?")], tail=1.0)
MUSIC = {0: "curious investigative documentary pulse, minimal piano motif, soft ticking, restrained suspense, instrumental"}
TITLE_OPTIONS = ["How Reporters Found Gaps in the Epstein Files"]
DESCRIPTION = "How do you find a document that isn't there? Reporters followed references inside the released Epstein files to records that never appeared."
THUMB_PROMPT = "an email window icon with a paperclip next to an empty folder, dark background, cinematic, no text"
THUMB_TEXT = [[("THE FILE", False), ("THAT WASN'T", True), ("THERE", True)]]

# Keyword pop-up stickers (trending kinetic text), timed to the spoken phrase
POPS = [("the one you can't", 'THE MISSING CLUE'), ('December 9', 'DEC 9 • NYT'), ('searched for those materials', 'CROSS-CHECK'), ("you can't find the attachment", 'ATTACHMENT: GONE'), ("doesn't prove a cover-up", 'NOT PROOF'), ('worth investigating', 'ASK WHY')]
KEYWORDS = ["MISSING", "CONGRESS", "DOJ", "FBI", "LAW", "COURT", "EVIDENCE", "SURVIVORS", "TRANSPARENCY", "SENATE", "HOUSE"]
