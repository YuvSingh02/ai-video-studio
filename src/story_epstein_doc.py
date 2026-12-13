# "The Epstein Files: What's Still Missing?" - main documentary (16:9). Facts checked 2026-12-13 (see SOURCES).
# Content rules (YouTube / advertiser-friendly): no victims, no minors, no abuse imagery, no unconvicted people shown or implied
# as guilty, no fabricated documents (paperwork shots are AI illustrations with no readable text and are labelled on screen),
# real photos only from Wikimedia Commons under reusable licenses (buildings, institutions).
def A(img, motion, **o): return dict(t="ai", img=img, motion=motion, **o)
def I(q, **o): return dict(t="img", q=q, **o)
def G(kind, **o): return dict(t="gfx", kind=kind, **o)

TITLE = "The Epstein Files What's Still Missing"
CHAPTERS = ["The Hook", "The Case That Never Really Ended", "The Transparency Law", "The Documents Reporters Couldn't Find",
            "Congress Returns", "What the Files Actually Prove", "What Happens Next"]
P = []
def para(ch, text, vis, tail=0.0): P.append(dict(ch=ch, text=text, vis=vis, tail=tail))

ARCH = "a vast dim government records archive, endless rows of grey metal shelves stacked with cardboard document boxes, single overhead lights, dust in the air"
PAGES = "macro photo of plain white paper sheets stacked on a dark desk, each sheet covered only by thick solid black horizontal bars, no letterhead, no seal, no emblem, no logo, no stamps, no readable words, soft side light, shallow depth of field"

# ---------------- CH0 HOOK ----------------
para(0, "Three and a half million pages. That sounds like transparency.", [
    G("stat", count=(0, 3.5), fmt="{:.1f} MILLION PAGES", sub="released by the Justice Department", src="Source: U.S. DOJ, Jan. 30, 2026"),
    A("towering stacks of white paper documents piling up on a long table in a dark room, papers drifting down from above, cinematic light", "sheets of paper keep falling onto the growing stacks, slow push-in")])
para(0, "But what happens when reporters find references to documents they still can't find?", [
    A(ARCH, "slow dolly forward down the aisle between the shelves, lights flicker softly"),
    G("attachment", head="FILE INDEX", file="referenced record", miss="NOT IN THE RELEASE", miss_at=2.2)])
para(0, "And what happens when Congress decides that its transparency law needs a second one?", [
    I("United States Capitol west front"),
    G("stat", main="LAW #2", sub="Epstein Files Transparency Act II", src="Passed Congress Dec. 1-2, 2026")])
para(0, "In December 2026, both of those things happened. A new investigation identified dozens of apparently missing records. Congress passed another bill.", [
    A(PAGES, "slow camera slide across the redacted pages, light shifts gently"),
    G("timeline", items=[("DEC 1", "House passes EFTA II"), ("DEC 2", "Senate passes EFTA II"), ("DEC 9", "NYT: dozens of records missing")])])
para(0, "And a years-long fight over government transparency entered a new chapter. To understand why, we need to go back.", [
    I("Robert F. Kennedy Department of Justice Building"),
    G("maintitle", main="THE EPSTEIN FILES", sub="What's still missing?")])

# ---------------- CH1 ----------------
para(1, "In July 2019, Jeffrey Epstein faced federal sex trafficking charges in New York. He died in federal custody one month later, before those charges could ever be tried.", [
    I("Daniel Patrick Moynihan United States Courthouse", ch=(1, "THE CASE THAT NEVER REALLY ENDED"), lt="FEDERAL COURT  -  NEW YORK"),
    I("Metropolitan Correctional Center New York"),
    G("timeline", items=[("JUL 2019", "Federal charges"), ("AUG 2019", "Dies in custody"), ("2022", "Maxwell sentenced: 20 years")])])
para(1, "His longtime associate, Ghislaine Maxwell, was later convicted and sentenced to twenty years in prison.", [
    G("stat", main="20 YEARS", sub="Ghislaine Maxwell's federal prison sentence (2022)", src="Source: U.S. District Court, S.D.N.Y.")])
para(1, "But the cases left behind an enormous collection of investigative records. Interviews. Financial documents. Emails. Internal government communications.", [
    A("rows of closed archive document boxes on metal shelving in a dim records room, numbered labels without readable names", "slow lateral camera move along the boxes"),
    A("an old metal filing cabinet drawer sliding open in a dark office, folders inside, warm desk lamp light", "the drawer slides open slowly, dust drifts in the lamp light"),
    A("a computer monitor in a dark office showing a blurred grid of document thumbnails, nothing readable", "slow push-in toward the glowing screen")])
para(1, "For survivors seeking accountability, these records meant far more than public curiosity. They offered a possible path to understanding what happened, how institutions responded, and whether failures could have been prevented.", [
    A("an empty federal courtroom with wooden benches and an unoccupied judge's bench, soft daylight through tall windows, completely empty room, nobody present", "slow dolly forward down the aisle of the empty courtroom"),
    I("United States Courthouse New York Foley Square")])
para(1, "The question was how much of that information the public would ever see.", [
    A(ARCH + ", one aisle lit while the rest falls into darkness", "the lights at the end of the aisle switch off one by one, slow push-in")])

# ---------------- CH2 ----------------
para(2, "On November 19, 2025, President Donald Trump signed the Epstein Files Transparency Act into law.", [
    I("White House north portico", ch=(2, "THE TRANSPARENCY LAW"), lt="NOVEMBER 19, 2025"),
    G("stat", main="H.R. 4405", sub="Epstein Files Transparency Act  -  Public Law 119-38", src="Source: congress.gov")])
para(2, "It required the Justice Department to release covered, unclassified records within thirty days, subject to specific exceptions. It also barred withholding information simply because it could embarrass someone, or damage a reputation.", [
    G("cards", title="WHAT THE LAW REQUIRED", items=[("30 DAYS", "to release covered records"), ("SEARCHABLE", "and downloadable format"), ("NO SHIELD", "for embarrassment or reputation")]),
    I("Robert F. Kennedy Department of Justice Building")])
para(2, "The deadline came on December 19, 2025, with only part of the material. Then, on January 30, 2026, the department announced its combined releases totaled nearly three and a half million pages.", [
    G("timeline", items=[("NOV 19", "Law signed"), ("DEC 19", "Deadline - partial release"), ("JAN 30", "~3.5M pages total")]),
    G("stat", count=(0, 3.5), fmt="{:.1f} MILLION PAGES", sub="plus 2,000+ videos and 180,000 images", src="Source: U.S. DOJ press release, Jan. 30, 2026")])
para(2, "The department said it had identified about six million potentially responsive pages, including duplicates. So there was a difference between the volume released, and the completeness of the release.", [
    G("stat", main="~6M  vs  ~3.5M", sub="pages identified vs pages released (DOJ figures)", src="Source: DOJ briefing, Jan. 30, 2026"),
    A(PAGES, "slow focus pull across the stack of redacted pages")])
para(2, "Millions of pages can contain millions of details. They can also leave questions unanswered.", [
    A("a single empty slot on a full archive shelf, all other boxes in place, a beam of light falling on the gap", "very slow push-in toward the empty slot")])

# ---------------- CH3 ----------------
para(3, "On December 9, 2026, The New York Times published an investigation into gaps in the released records.", [
    A("a dark newsroom at night, desks with monitors showing blurred documents, no readable text, no people", "slow tracking shot past the desks", ch=(3, "THE DOCUMENTS REPORTERS COULDN'T FIND"), lt="DECEMBER 9, 2026"),
    G("stat", main="DOZENS", sub="of records apparently absent from the public release", src="Source: The New York Times, Dec. 9, 2026")])
para(3, "Instead of only searching for famous names, reporters followed references to other documents. Think of an email that mentions an attachment, but the attachment is nowhere to be found.", [
    G("attachment", head="EMAIL", file="attachment.pdf", miss="NOWHERE TO BE FOUND", miss_at=2.4),
    A("a hand-drawn investigation board in a dim room with index cards connected by red string, all cards blank or blurred, no faces", "slow push-in on the string connecting two blank cards")])
para(3, "The missing material included summaries of FBI interviews with Epstein's longtime assistant and with his personal banker, and records from a separate federal drug investigation.", [
    I("J. Edgar Hoover Building"),
    G("cards", title="REPORTED AS MISSING", items=[("FBI 302s", "interview summaries"), ("BANKER", "interview summary"), ("DEA", "separate investigation records")])])
para(3, "But here's an important distinction. A missing document does not automatically prove an illegal cover-up.", [
    G("stat", main="MISSING", sub="does not automatically mean a cover-up", red=True)])
para(3, "The Justice Department says its release complied with the law. It has cited reasons for withholding material, including legal privilege, duplicates, records unrelated to the case, and an ongoing federal investigation.", [
    G("quote", text="The Department of Justice complied with The Epstein Files Transparency Act.", by="DOJ spokesperson, Dec. 2026"),
    I("Robert F. Kennedy Department of Justice Building")])
para(3, "There are also legitimate reasons to protect survivors' identities and sensitive personal information. The unresolved question is whether every omission was legally justified. And that brings us to the second bill.", [
    G("cards", title="TWO SIDES OF THE QUESTION", items=[("DOJ", "says it complied with the law"), ("CRITICS", "point to records still unaccounted for")]),
    A(PAGES, "slow camera tilt down the stack")])

# ---------------- CH4 ----------------
para(4, "On December 1, 2026, the House of Representatives passed the Epstein Files Transparency Act Two. The vote was four hundred nineteen to four.", [
    I("United States House of Representatives chamber", ch=(4, "CONGRESS RETURNS"), lt="DECEMBER 1, 2026"),
    G("vote", yes=419, no=4, title="HOUSE VOTE  -  EFTA II", sub="H.R. 9694  -  Dec. 1, 2026", src="Source: U.S. House Clerk")])
para(4, "The next day, the Senate passed it by unanimous consent. So why pass a second bill, when a transparency law already exists?", [
    I("United States Senate chamber"),
    G("stat", main="0 OBJECTIONS", sub="Senate passage by unanimous consent, Dec. 2, 2026")])
para(4, "Because requiring disclosure, and enforcing it, are two different things. Under the bill, survivors, state attorneys general, and members of Congress could go to federal court over alleged violations of the disclosure law.", [
    G("cards", title="WHO COULD SUE UNDER EFTA II", items=[("SURVIVORS", ""), ("STATE AGs", "attorneys general"), ("CONGRESS", "members")]),
    I("E. Barrett Prettyman United States Courthouse")])
para(4, "The government could be forced to justify its decisions, and disputes over withheld records could get a judge's scrutiny. That doesn't mean every protected document would suddenly become public. But it could change who gets to challenge the government's choices.", [
    A("a judge's wooden gavel resting on a desk in an empty courtroom, soft window light, no people", "slow push-in on the gavel"),
    A(ARCH, "slow crane up over the shelves")])
para(4, "The bill reached the White House on December fourth. As of December thirteenth, it has passed Congress, but it has not been signed into law.", [
    I("White House north portico"),
    G("stat", main="PASSED CONGRESS", sub="Not yet law as of Dec. 13, 2026", src="Sources: NPR, Rolling Stone, Dec. 2026")])

# ---------------- CH5 ----------------
para(5, "There's another problem with the Epstein files. People often treat appearing in a government document as proof of criminal involvement. It isn't.", [
    G("stat", main="NAMED", sub="is not the same as guilty", red=True, ch=(5, "WHAT THE FILES ACTUALLY PROVE"))])
para(5, "An investigative archive can hold witness statements, contact details, unverified tips, allegations, and established evidence. Those categories are not interchangeable.", [
    G("cards", title="WHAT AN ARCHIVE CAN CONTAIN", items=[("MENTIONED", "contacts, witnesses"), ("ALLEGED", "tips, unverified claims"), ("PROVEN", "tested in court")], red_last=False),
    A(PAGES, "slow focus pull")])
para(5, "Even the Justice Department has warned that some documents in the files contain untrue claims. A name isn't a conviction. An allegation isn't a verdict. And an unanswered question isn't proof of a conspiracy.", [
    A("an empty courtroom witness stand and jury box in shadow, single beam of light, no people", "slow lateral dolly"),
    G("cards", items=[("A NAME", "is not a conviction"), ("AN ALLEGATION", "is not a verdict"), ("A QUESTION", "is not proof")])])
para(5, "Real accountability requires evidence that can stand up to scrutiny. Anything less risks spreading misinformation, and undermining the people who have spent years seeking justice.", [
    I("Daniel Patrick Moynihan United States Courthouse")])

# ---------------- CH6 ----------------
para(6, "The fight over the Epstein files is no longer just about how many documents the government releases. It's about who decides what stays confidential, whether those decisions can be challenged, and how transparency can coexist with protecting survivors.", [
    I("United States Capitol at night", ch=(6, "WHAT HAPPENS NEXT")),
    A(ARCH, "slow dolly back out of the aisle")])
para(6, "If the new bill becomes law, the next big developments could come from court challenges, and additional disclosures. Until then, the question remains. Has the government met its transparency obligations? Or are there still records the law requires it to release?", [
    I("E. Barrett Prettyman United States Courthouse"),
    A("a single cardboard document box on a table under a hanging lamp in a dark room, lid closed", "slow push-in, the lamp sways slightly")])
para(6, "The answer won't come from viral screenshots or speculation. It will come from verified evidence. Because transparency isn't measured by the number of pages released. It's measured by whether the public receives the information it is legally entitled to see.", [
    G("stat", main="VERIFIED EVIDENCE", sub="not screenshots, not speculation"),
    I("National Archives Building Washington")])
para(6, "Subscribe for investigative documentaries that go beyond the headlines.", [G("endscreen")], tail=4.0)

TTS_FIX = {"EFTA": "E.F.T.A.", "FBI": "F.B.I.", "DOJ": "D.O.J.", "DEA": "D.E.A.", "2025": "twenty twenty-five", "2026": "twenty twenty-six",
           "2019": "twenty nineteen", "2022": "twenty twenty-two"}
SOURCES = [
    "Epstein Files Transparency Act, Public Law 119-38 (H.R. 4405), approved Nov. 19, 2025: https://www.congress.gov/119/plaws/publ38/PLAW-119publ38.htm",
    "U.S. DOJ press release, Jan. 30, 2026 (nearly 3.5 million pages): https://www.justice.gov/opa/pr/department-justice-publishes-35-million-responsive-pages-compliance-epstein-files",
    "NPR, Jan. 30, 2026 (3M+ pages, 2,000 videos, 180,000 images): https://www.npr.org/2026/01/30/nx-s1-5693904/epstein-files-doj-trump",
    "The New York Times via GV Wire, Dec. 9, 2026 (missing records): https://gvwire.com/2026/12/09/these-documents-are-missing-from-the-epstein-files/",
    "Newser summary of the NYT investigation, Dec. 9, 2026: https://newser.com/story/401348/nyt-heres-whats-missing-from-epstein-files-release.html",
    "Law Commentary - EFTA II passes House 419-4 (Dec. 1, 2026): https://www.lawcommentary.com/articles/epstein-files-bill-house-419-4-senate",
    "OPB/NPR - Senate passes EFTA II unanimously (Dec. 2, 2026): https://www.opb.org/article/2026/12/02/epstein-files-transparency-act-ii-passes-in-congress/",
    "KUOW/NPR - H.R. 9694, Epstein Files Transparency Act II: https://www.kuow.org/npr-news/2026-12-02/second-epstein-transparency-bill-heads-to-trump-after-a-unanimous-senate-vote",
    "Rolling Stone - bill delivered to the White House Dec. 4, 2026: https://ca.rollingstone.com/politics/trump-brushes-off-signing-epstein-transparency-act/",
]
MUSIC = {
    0: "low cinematic pulse, restrained suspense, deep synth bass, sparse ticking, investigative documentary, instrumental",
    1: "somber restrained documentary score, low strings, slow piano, quiet tension, instrumental",
    2: "procedural investigative documentary score, steady pulse, muted strings, subtle clock ticks, instrumental",
    3: "tense investigative documentary score, minimal piano motif, low drones, restrained suspense, instrumental",
    4: "measured political documentary score, steady low strings, light percussion, serious tone, instrumental",
    5: "thoughtful reflective documentary score, soft piano and strings, calm tension, instrumental",
    6: "reflective documentary finale, warm low strings, gentle piano, unresolved hopeful tone, instrumental",
}
TITLE_OPTIONS = ["The Epstein Files: What's Still Missing?",
                 "3.5 Million Pages Released. So What's Still Missing From the Epstein Files?",
                 "The Epstein Files, the Missing Records, and the Second Transparency Law"]
DESCRIPTION = ("The Justice Department released nearly 3.5 million pages of Epstein records. In December 2026, a New York Times investigation "
               "identified dozens of records that appear to be missing, and Congress passed a second transparency bill that would let survivors, "
               "state attorneys general and members of Congress challenge withheld records in court. This documentary separates verified facts, "
               "allegations and unanswered questions.\n\nBeing named in a government record is not evidence of a crime. This video does not "
               "accuse any individual of wrongdoing.")
HASHTAGS = "#EpsteinFiles #Transparency #Congress #Investigation #Documentary #JusticeDepartment"
TAGS = ("epstein files, epstein files transparency act, efta ii, hr 9694, justice department, missing records, new york times investigation, "
        "congress vote 419-4, transparency law, investigative documentary")
DISCLOSURE = ("AI DISCLOSURE: Scenes marked 'AI-generated illustration' (archives, paperwork, courtrooms, newsroom) are synthetic illustrations, "
              "not real footage or real documents. All on-screen paperwork is illustrative, with no real content. Narration and music are "
              "AI-generated. Photos of buildings are from Wikimedia Commons under the licenses credited below. No victims or private "
              "individuals are depicted.")
THUMB_PROMPT = ("a dim government records archive with tall shelves of cardboard document boxes, one empty slot glowing with cold light, "
                "dramatic chiaroscuro, cinematic, ultra detailed, no text, no people, no logos")
THUMB_TEXT = [[("THE EPSTEIN FILES", False), ("WHAT'S", True), ("MISSING?", True)],
              [("3.5 MILLION", False), ("PAGES...", False), ("NOT ALL?", True)]]
STYLE = {"voice": "am_michael+am_fenrir", "grade": "cool", "music_vol": 0.11, "sfx": True, "transitions": True, "grain": 2,
         "ai_label": "AI-generated illustration"}

# Keyword pop-up stickers (trending kinetic text), timed to the spoken phrase
POPS = [('That sounds like transparency', 'TRANSPARENCY?'), ('references to documents', 'MISSING REFERENCES'), ('we need to go back', 'REWIND: 2019'), ('died in federal custody', 'DIED IN CUSTODY'), ('Interviews', 'INTERVIEWS • EMAILS • FINANCES'), ('survivors seeking accountability', 'ACCOUNTABILITY'), ('barred withholding information', "NO 'EMBARRASSMENT' EXCUSE"), ('with only part of the material', 'PARTIAL RELEASE'), ('six million potentially responsive pages', '~6M IDENTIFIED'), ('followed references to other documents', 'FOLLOW THE REFERENCES'), ('personal banker', 'FBI INTERVIEW: BANKER'), ('does not automatically prove', 'NOT PROOF'), ('complied with the law', 'DOJ: WE COMPLIED'), ('four hundred nineteen to four', '419 – 4'), ('unanimous consent', 'UNANIMOUS'), ('go to federal court', 'SUE IN FEDERAL COURT'), ('has not been signed into law', 'NOT LAW (YET)'), ("It isn't.", "IT ISN'T."), ("A name isn't a conviction", 'A NAME IS NOT A CONVICTION'), ('viral screenshots', 'NOT VIRAL SCREENSHOTS'), ('legally entitled to see', 'WHAT THE LAW REQUIRES')]
KEYWORDS = ["MISSING", "CONGRESS", "DOJ", "FBI", "LAW", "COURT", "EVIDENCE", "SURVIVORS", "TRANSPARENCY", "SENATE", "HOUSE"]
