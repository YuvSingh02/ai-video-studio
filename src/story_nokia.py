# "How Nokia Lost Everything" — script + visual plan
# Visual helpers:  A(image_prompt, motion) = AI video clip | I(commons_query) = licensed photo w/ camera move | G(kind, ...) = animated graphic
# Overlays: ch=(n, "TITLE") chapter card, lt="LOWER THIRD"

def A(img, motion, **o): return dict(t="ai", img=img, motion=motion, **o)
def I(q, **o): return dict(t="img", q=q, **o)
def G(kind, **o): return dict(t="gfx", kind=kind, **o)

TITLE = "How Nokia Lost Everything"

# Each paragraph: (chapter index, text, visuals[, extra tail seconds])
CHAPTERS = ["Intro", "A Paper Mill by the Rapids", "The Empire That Almost Died", "The Big Bet",
            "The King of Phones", "The Phone That Changed Everything", "The Burning Platform",
            "What Really Happened"]

P = []
def para(ch, text, vis, tail=0.0): P.append(dict(ch=ch, text=text, vis=vis, tail=tail))

# ---------------- INTRO ----------------
para(0, "In 2007, almost one out of every two smartphones sold on the planet was a Nokia. Four out of every ten phones of any kind carried the same Finnish name.", [
    A("crowded European city street at dusk in the mid 2000s, many people walking while talking on small candybar mobile phones, warm streetlights, shop windows", "people walk past talking on their phones, the camera slowly tracks sideways along the busy street"),
    G("tenphones", title="4 OUT OF 10 PHONES SOLD WORLDWIDE", sub="were Nokias  (Q4 2007)", src="Source: Gartner, Nokia")])
para(0, "At its peak, the company had been worth around three hundred billion dollars, more than any other company in Europe.", [
    G("stat", count=(0, 300), fmt="${:,.0f} BILLION", sub="Nokia's market value at its peak, March 2000", src="Source: Global Policy Forum / press reports"),
    I("Nokia headquarters Espoo")])
para(0, "And then, in just six years, it all fell apart. By 2013, Nokia had agreed to sell its entire phone business to Microsoft, for a tiny fraction of what it was once worth.", [
    A("an old unbranded grey candybar mobile phone lying on wet dark pavement at night, its small screen cracked and flickering, rain falling, neon reflections", "rain drops splash on the cracked phone, its screen flickers and slowly goes dark, slow push-in"),
    G("stat", main="2007  >  2013", sub="From the world's #1 phone maker to selling the phone business", red=True)])
para(0, "So how does the most powerful phone company on Earth lose almost everything? The answer is not what most people think. It's not just that they ignored the iPhone. It's a story about pride, a burning platform, and one fatal bet.", [
    A("a dark empty corporate boardroom at night, rain on tall windows, city lights below, papers scattered on a long wooden table", "slow dolly forward through the dark boardroom, lightning flickers outside the windows"),
    A("an offshore oil platform on fire at night in a stormy northern sea, huge waves, orange flames against black sky", "flames roar and waves crash against the burning platform, the camera slowly drifts closer")])
para(0, "And it all begins, of all places, in a paper mill.", [
    G("maintitle", main="HOW NOKIA LOST EVERYTHING", sub="The rise and fall of the king of phones")])

# ---------------- CH1 ----------------
para(1, "May 1865. Finland is still part of the Russian Empire. A mining engineer named Fredrik Idestam builds a wood pulp mill on the Tammerkoski rapids, in the city of Tampere.", [
    I("Tammerkoski rapids Tampere", ch=(1, "A PAPER MILL BY THE RAPIDS")),
    A("a nineteenth century wooden pulp mill being built beside rushing river rapids in a Nordic pine forest, workers in period clothing carrying logs, morning mist, photorealistic period drama", "workers carry logs toward the mill as the rapids rush past, mist drifts, slow camera pan", lt="TAMPERE, FINLAND  -  1865")])
para(1, "A few years later, he opens a second mill by another river, near a small town called Nokia. The name sticks. In 1871, the business officially becomes Nokia.", [
    I("Nokianvirta river Nokia Finland", lt="NOKIA, FINLAND"),
    G("timeline", items=[("1865", "First pulp mill"), ("1868", "Second mill near Nokia"), ("1871", "Company named Nokia")])])
para(1, "For the next hundred years, Nokia has nothing to do with phones. Two sister companies make rubber goods and cables. In 1967, the three finally merge into one industrial giant: the Nokia Corporation.", [
    A("a 1960s Finnish factory floor where workers produce black rubber boots on an assembly line, steam, warm industrial light, photorealistic", "workers move rubber boots along the line while machines press rubber, the camera tracks along the line", lt="1967  -  NOKIA CORPORATION"),
    I("Nokia rubber boots")])
para(1, "And this new Nokia makes almost everything. Toilet paper. Car tires. Rubber boots. Power cables. Televisions. Even personal computers. In Finland, if you wore it, drove on it, or plugged it in, there was a good chance Nokia made it.", [
    I("Nokia toilet paper Vapriikki"),
    A("a cozy 1970s Finnish living room with a wooden cabinet television glowing, a family watching from a sofa, rubber boots by the door, warm lamp light", "the television flickers as the family laughs, slow push-in"),
    I("Nokia television")])

# ---------------- CH2 ----------------
para(2, "In the 1980s, under CEO Kari Kairamo, Nokia goes on a buying spree across Europe, chasing size. Television makers, computer businesses, and more.", [
    A("a 1980s European corporate office, two businessmen in suits shaking hands over signed contracts, cigarette smoke, warm tungsten light, photorealistic", "the two men shake hands while papers are stamped, slow push-in", ch=(2, "THE EMPIRE THAT ALMOST DIED")),
    A("an aerial view of a large 1980s European electronics factory complex on an overcast day, trucks at loading docks", "slow aerial drift over the factory roofs")])
para(2, "But the empire is fragile. In December 1988, Kairamo dies by suicide, reportedly under enormous pressure. Then the Soviet Union, Finland's biggest trading partner, collapses. Finland sinks into a deep recession, and Nokia's consumer electronics business is losing money.", [
    A("an empty dim executive office in winter, snow falling outside a large window, a desk lamp still on, an empty leather chair, somber mood", "snow falls outside, the lamp light flickers softly, slow push-in toward the empty chair", lt="DECEMBER 1988"),
    A("early 1990s Helsinki street in winter, grey sky, people in heavy coats walking past closed shops, economic depression mood, photorealistic", "people walk past the closed shops as light snow drifts, slow pan")])
para(2, "By the early nineties, people inside Nokia were seriously discussing selling the small mobile phone unit. That little division was about to save the entire company.", [
    A("a 1980s electronics lab with a heavy brick-shaped mobile phone with a long antenna on a workbench, engineers in the background, fluorescent light", "an engineer picks up the brick phone and pulls out its antenna, shallow focus"),
    I("Mobira Cityman")])

# ---------------- CH3 ----------------
para(3, "Meanwhile, something historic was happening. On July 1st, 1991, Finland's former prime minister made the first official call on a brand new digital network called GSM. The network was built with Nokia technology.", [
    A("a 1991 car phone handset in a car interior, a hand lifting the receiver, summer light in Helsinki outside the window", "the hand lifts the receiver and the keypad lights up, sunlight flickers through the window", ch=(3, "THE BIG BET")),
    G("stat", main="JULY 1, 1991", sub="First official GSM call  -  on Nokia technology", src="Source: Nokia, Ericsson history archive")])
para(3, "In January 1992, a forty-one-year-old former banker named Jorma Ollila becomes CEO. He had been running the mobile phone unit, and he makes a radical decision: Nokia will bet everything on telecommunications.", [
    A("a man in a 1990s business suit seen from behind standing at a large office window overlooking a Nordic city, dramatic morning light", "the light slowly shifts across the room, slow push-in toward the window", lt="JANUARY 1992"),
    I("Nokia 1011")])
para(3, "Piece by piece, Nokia sheds everything else. Paper, rubber, cables, televisions, all gone. A hundred-and-twenty-five-year-old industrial giant turns itself into a technology company.", [
    A("a factory warehouse where old televisions and rolls of cable are loaded onto trucks, workers wrapping machines in plastic, a business closing down", "forklifts carry pallets out of the warehouse, the big doors slowly close"),
    I("Nokian Tyres")])
para(3, "It was a massive gamble, and it worked better than anyone imagined. GSM spread across Europe and then the world, and Nokia was building both the networks and the phones. In 1998, Nokia overtakes Motorola to become the largest mobile phone maker in the world.", [
    A("1990s telecom engineers installing a cellular antenna on a tall tower above a Nordic city at golden hour", "engineers climb the tower as cables sway, the camera slowly rises upward"),
    I("Nokia 2110"),
    G("stat", main="1998", sub="Nokia becomes the world's largest mobile phone maker", src="Source: KDI School case study")])
para(3, "And Nokia phones started to sound like Nokia. Many of them rang with a short melody based on a nineteenth-century guitar piece by the Spanish composer Francisco Tarrega. You know it as the Nokia tune.", [
    A("a 1990s cafe in Europe, an unbranded grey mobile phone ringing on a table next to a coffee cup, people turning their heads", "the phone vibrates on the table, a woman reaches for it, steam rises from the coffee")])
para(3, "In 1996, Nokia even launched the Communicator, a phone that opened up like a tiny laptop, with email and a web browser. It was a smartphone before most people had heard the word.", [
    I("Nokia 9000 Communicator"),
    A("a businessman on a 1990s airport bench typing on a small clamshell device that opens like a tiny laptop, airplanes visible through the window", "he types on the tiny keyboard as a plane taxis outside")])
para(3, "By March 2000, Nokia's stock market value hits around three hundred billion dollars. In Finland, Nokia alone accounts for about four percent of the entire economy, a fifth of all exports, and roughly seventy percent of the Helsinki stock market.", [
    A("traders on a busy stock exchange floor in the year 2000 watching screens full of green numbers soaring, celebratory mood", "traders cheer as the green numbers climb, the camera pans across the floor"),
    G("trio", items=[(4, "%", "of Finland's GDP"), (21, "%", "of Finnish exports"), (70, "%", "of Helsinki stock market value")], title="NOKIA AT ITS PEAK (2000)", src="Source: ETLA, Nasdaq Helsinki"),
    I("Porssitalo Helsinki")])

# ---------------- CH4 ----------------
para(4, "If you had a cell phone in the early two thousands, there's a good chance it was a Nokia. The Nokia 3310 launched in 2000 and sold around 126 million units. People still joke that it was indestructible.", [
    I("Nokia 3310", ch=(4, "THE KING OF PHONES")),
    G("stat", count=(0, 126), fmt="{:,.0f} MILLION", sub="Nokia 3310 units sold", src="Source: industry sales estimates")])
para(4, "It had Snake. It had custom ringtones. You could drop it, kick it, and legend says the battery lasted all week.", [
    A("close-up of a hand holding an unbranded grey candybar phone with a green monochrome screen showing a simple pixel snake game", "the thumb presses the keys and the pixel snake moves across the screen"),
    A("an unbranded old grey candybar mobile phone falling onto a concrete floor in slow motion and bouncing intact, dramatic studio light", "the phone falls, bounces once and lands intact, slow motion")])
para(4, "Then came the Nokia 1100. Cheap, tough, with a built-in flashlight, it became the best-selling phone in history, with more than 250 million units. Nokia's billionth phone was an 1100, sold in Nigeria in 2005.", [
    I("Nokia 1100"),
    G("stat", count=(0, 250), fmt="{:,.0f} MILLION", sub="Nokia 1100  -  the best-selling phone of all time", src="Source: Guinness World Records")])
para(4, "Nokia wasn't just selling phones in Europe. It was selling them in India, Africa, Latin America and China. It understood billions of first-time phone buyers better than anyone.", [
    A("a busy open-air market in West Africa, a vendor selling small mobile phones from a table, vibrant colors, midday sun, photorealistic", "customers browse the phones while the vendor shows one, the camera tracks sideways"),
    A("a crowded street in Mumbai in the mid 2000s, people on scooters and walking, several holding small mobile phones, warm afternoon light", "traffic flows past while people talk on their phones, slow pan")])
para(4, "In 2007 alone, Nokia sold 435 million phones. In the last quarter of that year, it captured about forty percent of the global market. And in smartphones, its Symbian devices held close to half of the entire market.", [
    G("stat", count=(0, 435), fmt="{:,.0f} MILLION", sub="phones sold by Nokia in 2007", src="Source: Gartner"),
    G("stat", count=(0, 49), fmt="{:,.0f}%", sub="Nokia's share of the smartphone market, 2007", src="Source: Gartner")])
para(4, "Nokia had been making smartphones for years. Phones with cameras, internet, maps and music. On paper, nobody was better positioned for the future.", [
    I("Nokia N95"),
    A("a sleek 2007 business office at night, a phone with a slide-out keypad glowing on a glass desk next to a laptop, city lights behind", "slow orbit around the glowing phone on the desk")])

# ---------------- CH5 ----------------
para(5, "January 2007. In San Francisco, Apple unveils the iPhone. No keyboard. One big touchscreen. A real web browser.", [
    A("a dark keynote stage with a single spotlight, a presenter's silhouette holding up a sleek black touchscreen phone, a large audience in the dark", "the audience raises cameras and flashes go off, slow push-in toward the stage", ch=(5, "THE PHONE THAT CHANGED EVERYTHING"), lt="SAN FRANCISCO  -  JANUARY 2007"),
    I("iPhone first generation")])
para(5, "Inside the industry, plenty of people weren't impressed. The first iPhone was expensive, it didn't even support 3G, and it sold nowhere near Nokia's volume. By most measures, Nokia was still winning.", [
    A("a 2007 Nordic corporate meeting room, executives around a table looking skeptically at a black touchscreen phone placed in the center, laptops and papers", "one executive picks up the phone and the others exchange doubtful glances")])
para(5, "But the iPhone wasn't really a phone. It was a pocket computer, built around software. And Nokia's crown jewel, its Symbian operating system, was built for a different era: keypads, small screens, and very limited memory.", [
    A("macro shot of a 2007 smartphone with a small screen and a physical number keypad, cold office light", "slow macro dolly across the keypad buttons"),
    I("Nokia N97")])
para(5, "Then, in 2008, Google brings Android to market and gives it away to phone makers. Suddenly Samsung, HTC and many others have a modern operating system for free.", [
    I("HTC Dream smartphone"),
    A("a young software engineer at night in front of multiple monitors full of code, green light reflected in his glasses, energy drink cans on the desk", "code scrolls on the monitors as the engineer leans in and types fast")])
para(5, "There was also a change at the top. In 2006, Ollila handed the CEO job to Olli-Pekka Kallasvuo, a lawyer and long-time finance chief. Nokia was making record profits, and much of the focus was on efficiency and keeping costs down.", [
    A("a modern Nordic headquarters lobby in 2006, executives in suits walking past a large screen showing rising sales charts", "people walk through the bright lobby while the charts on the screen glow, slow pan")])
para(5, "Nokia's engineers knew they had a problem. The company tried to modernize Symbian, and started work on a new system called MeeGo. But progress was slow, and internal teams were fighting each other.", [
    A("a tense open-plan engineering office at night, two groups of engineers arguing across desks, whiteboards full of diagrams", "the engineers argue and one throws a marker onto the desk, handheld camera"),
    I("Nokia N9 MeeGo")])
para(5, "Nokia did answer with touchscreens. But its 2009 flagship, the N97, was widely criticized as slow and clunky next to the iPhone. Every year the gap grew a little wider.", [
    A("a frustrated person on a train tapping repeatedly on an older slow touchscreen phone with a slide-out keyboard, waiting for it to respond", "the person taps the screen again and sighs, the train window light flickers")])
para(5, "Nokia's smartphone share started to slide, from about forty-nine percent in 2007 to around forty-four percent in 2008. And at the end of 2010, Android overtook Symbian as the world's most popular smartphone platform.", [
    G("line", title="NOKIA'S SHARE OF THE SMARTPHONE MARKET", pts=[("2007", 49.4), ("2008", 43.7), ("2010", 33), ("2013", 3)], src="Approximate. Sources: Gartner, industry estimates"),
    A("a 2010 electronics store shelf where bright touchscreen phones are displayed prominently while older keypad phones sit dusty on a lower shelf", "customers walk past and pick up the touchscreen phones, slow dolly")])

# ---------------- CH6 ----------------
para(6, "In September 2010, Nokia makes a dramatic move. It hires its first ever non-Finnish CEO, Stephen Elop, who had been running Microsoft's business division.", [
    A("an executive in a dark suit seen from behind walking down a long glass corridor of a modern Nordic headquarters in the morning", "he walks away from the camera down the corridor, reflections slide across the glass", ch=(6, "THE BURNING PLATFORM"), lt="SEPTEMBER 2010")])
para(6, "In February 2011, Elop sends a memo to every employee. It tells the story of a man standing on an oil platform that's on fire. He has a choice: stay and burn, or jump into the freezing sea.", [
    A("a lone figure standing at the edge of a burning oil platform at night looking down at the dark freezing sea, flames and smoke behind", "the figure hesitates at the edge as embers fly in the wind"),
    A("the dark freezing North Sea at night, huge black waves lit by distant orange fire", "huge waves roll under the orange glow, the camera hovers low over the water")])
para(6, "Then comes the punchline. Nokia, he writes, is standing on a burning platform. And he adds something even more brutal: we poured gasoline on our own burning platform.", [
    G("quote", text="We poured gasoline on our own burning platform.", by="Stephen Elop, internal memo, February 2011"),
    A("a computer screen in a dark office showing a long email, a blinking cursor, the reflection of flames moving on the screen", "the cursor blinks and the reflection of flames flickers across the screen")])
para(6, "Days later, on February 11th, Nokia announces its jump. Windows Phone, from Microsoft, will become its main smartphone platform.", [
    A("a press conference stage with two executives shaking hands under bright lights, many photographers with flashes, 2011", "camera flashes fire as the executives shake hands and turn toward the cameras", lt="LONDON  -  FEBRUARY 11, 2011"),
    I("Nokia Lumia 800")])
para(6, "Why not Android? Many inside Nokia feared that on Android, Nokia would become just one more phone maker, fighting Samsung and dozens of others on price. Windows Phone promised Nokia a special, front-row role.", [
    A("a chess board in a dark room with one king piece standing alone surrounded by many pawns, dramatic side light", "slow orbit around the lone king piece as the light shifts")])
para(6, "On the surface, it made sense. Building a new operating system takes years, and Nokia was running out of time. But there was a huge problem. Almost nobody was using Windows Phone. Developers weren't building apps for it, and customers had few reasons to choose it.", [
    A("a glowing smartphone lying on a table in a dim room showing an almost empty grid of app icons", "slow push-in toward the phone as the screen softly glows"),
    A("an almost empty electronics store at night with a single bored salesperson standing next to a display of colorful smartphones", "the salesperson sighs and looks at the door, nobody enters")])
para(6, "Nokia had effectively told the world its current phones had no future, before the new ones were ready. Symbian sales collapsed. The new Lumia phones looked great and got good reviews, but they couldn't turn the tide.", [
    I("Nokia Lumia 920"),
    A("a busy smartphone store where customers line up for other touchscreen phones while a colorful phone display in the corner stands ignored", "customers queue past the ignored display, slow dolly")])
para(6, "During Elop's time as CEO, Nokia's smartphone market share fell from about thirty-three percent to just three percent. The stock price dropped by more than sixty percent.", [
    G("stat", main="33%  >  3%", sub="Nokia's smartphone market share during Elop's tenure", src="Source: Wikipedia / market data", red=True),
    A("a dark trading room with a large screen showing a red stock chart line crashing downward, red numbers flickering", "red numbers flicker as the line keeps falling, slow push-in")])
para(6, "In September 2013, Microsoft agreed to buy Nokia's phone business, and license its patents, for 5.44 billion euros. Elop went with it, back to Microsoft.", [
    G("stat", main="EUR 5.44 BILLION", sub="Microsoft buys Nokia's phone business  (September 2013)", src="Source: Microsoft"),
    I("Microsoft Redmond campus building", lt="SEPTEMBER 2013")])
para(6, "Remember, at its peak, Nokia had been worth around three hundred billion dollars. And the deal didn't end well for Microsoft either. In 2015, it wrote off about 7.6 billion dollars and cut around 7,800 jobs.", [
    G("stat", count=(0, 7.6), fmt="${:,.1f} BILLION", sub="Microsoft's write-off on the Nokia deal  +  7,800 jobs cut (2015)", src="Source: Microsoft, CIO", red=True)])

# ---------------- CH7 ----------------
para(7, "So, did the iPhone kill Nokia? Not exactly. Nokia saw the touchscreen era coming. It had the money, the engineers and the brand. What it didn't have was the ability to change fast enough.", [
    A("a quiet empty phone factory hall with rows of idle assembly lines, dust floating in beams of light", "dust floats through the light beams, slow dolly along the idle lines", ch=(7, "WHAT REALLY HAPPENED"))])
para(7, "Lesson one. Being number one can become a trap. When you sell hundreds of millions of phones a year, it's very hard to believe the world is about to change.", [
    G("lesson", num=1, main="Being #1 can become a trap")])
para(7, "Lesson two. It's not about the hardware, it's about the ecosystem. Apple and Google won with software and apps, the things that keep people coming back.", [
    G("lesson", num=2, main="It's the ecosystem, not the hardware"),
    A("a person in a cozy cafe scrolling through a grid of colorful apps on a modern smartphone, shallow depth of field", "the thumb scrolls through the apps, steam rises from a coffee cup")])
para(7, "Lesson three. Timing is everything. Many analysts believe a bold move in 2008 could have worked. By 2011, the window was closing fast.", [
    G("lesson", num=3, main="Timing is everything"),
    A("an hourglass on a dark wooden desk with the sand running out, an old keypad phone lying beside it, moody light", "sand keeps falling through the hourglass, slow push-in")])
para(7, "But here's the twist. Nokia didn't die. It went back to something it had been building all along: networks. In 2016 it bought Alcatel-Lucent, and today its radio technology runs in fifteen of the world's twenty fastest 5G networks.", [
    A("a modern 5G cellular tower on a hill above a European city at sunset, glowing antenna panels", "slow aerial orbit around the tower at sunset"),
    G("stat", main="15 / 20", sub="of the world's fastest 5G networks use Nokia radio technology", src="Source: Nokia Annual Report 2025")])
para(7, "In October 2025, Nvidia announced it would invest one billion dollars in Nokia to build AI-powered networks for 6G. Nokia's stock jumped more than twenty percent in a single day.", [
    A("a futuristic data center corridor with glowing server racks and green light accents", "slow dolly down the corridor as the server lights pulse"),
    G("stat", count=(0, 1), fmt="${:,.0f} BILLION", sub="Nvidia invests in Nokia  (October 2025)", src="Source: Nvidia, Bloomberg")])
para(7, "Finland felt the fall too. Tens of thousands of jobs disappeared. But many former Nokia engineers went on to start their own companies, helping Finland build one of the liveliest startup scenes in Europe.", [
    A("a bright modern startup office in Helsinki, young engineers collaborating at standing desks, snow visible through big windows", "the team gathers around a screen and laughs, slow push-in"),
    I("Helsinki Slush startup event")])
para(7, "And the Nokia-branded phones of recent years? Those were made by a separate company, HMD, under a license for the famous name.", [
    I("Nokia 3310 2017")])
para(7, "So the company that started as a paper mill, became the king of phones, and lost it all, is now betting its future on the invisible networks that connect the world. Maybe that's Nokia's real lesson: you can lose your crown and still survive, if you're willing to start over.", [
    A("sunrise over a calm Finnish lake surrounded by pine forest and a small town, mist on the water, golden light", "slow aerial drift over the lake at sunrise"),
    A("an old wooden mill beside a river at golden sunset, peaceful, warm light", "the river flows gently as the camera slowly pulls back")])
para(7, "If you enjoyed this story, subscribe, because this channel breaks down how the world's biggest companies rise and fall. And tell me in the comments: which company should we cover next? BlackBerry? Kodak? Or a giant that's still on top today?", [
    G("endscreen")], tail=9.0)

TTS_FIX = {"3310": "thirty-three ten", "1100": "eleven hundred", "an 1100": "an eleven hundred", "GSM": "G.S.M.", "5G": "five G", "6G": "six G",
           "3G": "three G", "HMD": "H.M.D.", "MeeGo": "Mee-go", "5.44": "five point four four", "7.6": "seven point six", "7,800": "seven thousand eight hundred",
           "Tammerkoski": "Tammer-koski", "Ollila": "Oll-ila", "Kairamo": "Kai-ramo", "HTC": "H.T.C.", "CEO": "C.E.O.", "AI": "A.I."}

SOURCES = [
    "Gartner via Computerworld (2007 phone sales, Nokia 37.8% / >40% Q4 2007): https://www.computerworld.com/article/1563633/2007-was-a-blockbuster-year-for-mobile-phones.html",
    "Gartner via ITPro (smartphone share 49.4% 2007, 43.7% 2008): https://www.itpro.com/610153/nokias-smartphone-lead-starts-to-slip",
    "History of Nokia (founding 1865, 1871, 1967 merger): https://en.wikipedia.org/wiki/History_of_Nokia",
    "Nokia - first GSM call, 1 July 1991: https://www.nokia.com/blog/thirty-years-on-from-the-call-that-transformed-how-we-communicate/",
    "Ericsson history archive - first GSM call: https://www.ericsson.com/en/about-us/history/changing-the-world/world-leadership/who-was-first",
    "Encyclopedia.com - Jorma Ollila: https://encyclopedia.com/economics/news-wires-white-papers-and-books/ollila-jorma-1950",
    "TIME - Making the Call (Ollila 1992 focus on wireless): https://time.com/archive/6741344/making-the-call/",
    "KDI School case study (Nokia #1 in 1998): https://archives.kdischool.ac.kr/bitstream/11125/29143/1/w01-01.pdf",
    "Global Policy Forum ($300B peak, March 2000): https://www.archive.globalpolicy.org/socecon/tncs/2002/nokia.htm",
    "Bloomberg / ETLA (4% of GDP in 2000): https://prod.cm.bloomberg.com/news/articles/2012-04-19/finland-imagines-life-without-nokia",
    "Guinness World Records - Nokia 1100: https://www.guinnessworldrecords.com/world-records/106742-biggest-selling-mobile-phone",
    "Engadget - Elop 'burning platform' memo: https://www.engadget.com/2011/02/08/nokia-ceo-stephen-elop-rallies-troops-in-brutally-honest-burnin/",
    "Stephen Elop (tenure stats): https://en.wikipedia.org/wiki/Stephen_Elop",
    "Microsoft - acquisition of Nokia Devices & Services (EUR 5.44B): https://news.microsoft.com/2013/09/03/microsoft-to-acquire-nokias-devices-services-business-license-nokias-patents-and-mapping-services/",
    "CIO - Microsoft $7.6B write-off: https://www.cio.com/article/244462/the-takeaway-microsoft-acknowledges-its-nokia-buy-was-a-bad-deal.html",
    "Nokia Annual Report 2025 (15/20 fastest 5G networks): https://www.nokia.com/about-us/investors/annual-report/",
    "NVIDIA - $1B investment in Nokia (Oct 28, 2025): https://investor.nvidia.com/news/press-release-details/2025/NVIDIA-and-Nokia-to-Pioneer-the-AI-Platform-for-6G--Powering-Americas-Return-to-Telecommunications-Leadership/default.aspx",
    "SiliconANGLE - Nokia shares +21% on Nvidia news: https://siliconangle.com/2025/10/28/nvidia-invests-1b-nokia-part-new-wireless-networking-partnership/",
]

MUSIC = {
    0: "suspenseful cinematic documentary intro, pulsing synth bass, rising tension, dramatic, modern, instrumental",
    1: "gentle nordic documentary score, soft acoustic guitar and warm strings, nostalgic, calm, instrumental",
    2: "uneasy melancholic documentary score, low strings, slow piano, quiet tension, instrumental",
    3: "uplifting technology documentary score, building synth arpeggios, optimistic driving pulse, instrumental",
    4: "upbeat confident electronic documentary score, bright synths, light beat, energetic, instrumental",
    5: "suspenseful documentary score, ticking clock pulse, uneasy synth pads, low strings, instrumental",
    6: "dark dramatic documentary score, deep drones, tense strings, slow cinematic drums, instrumental",
    7: "reflective hopeful documentary score, gentle piano, warm strings, inspiring resolution, instrumental",
}

# ---------------- YouTube package ----------------
TITLE_OPTIONS = ["How Nokia Lost Everything (The Real Story)",
                 "Nokia Owned 40% of All Phones. Then This Happened.",
                 "The Rise and Fall of Nokia: From Paper Mill to Phone King"]
DESCRIPTION = ("In 2007, four out of every ten phones sold on Earth were Nokias. Six years later, Nokia agreed to sell its entire "
               "phone business to Microsoft. This is the real story of how the king of phones lost its crown - from a paper mill on "
               "a Finnish river, to the world's biggest phone maker, the iPhone shock, the \"burning platform\" memo, the Microsoft "
               "bet, and Nokia's surprising comeback in 5G and AI networks.\n\nWhich company should we cover next? Tell us in the comments!")
HASHTAGS = "#Nokia #BusinessHistory #Documentary #iPhone #Microsoft #TechHistory #CompanyStory #RiseAndFall"
TAGS = ("nokia, nokia history, how nokia lost everything, nokia documentary, rise and fall of nokia, nokia vs iphone, burning platform memo, "
        "stephen elop, microsoft nokia, business documentary, tech history, nokia 3310, nokia 1100, symbian")
THUMB_PROMPT = ("dramatic product photo of an old unbranded grey candybar mobile phone with a small monochrome screen, cracked down the middle, "
                "small sparks and smoke, dark moody background, strong red rim light from behind, cinematic, ultra detailed, no text, no logo")
# Two thumbnail versions. Each line: (text, yellow?)
THUMB_TEXT = [[("HOW NOKIA", False), ("LOST", True), ("EVERYTHING", True)],
              [("40% OF ALL", False), ("PHONES...", False), ("THEN THIS", True)]]

# ---------------- LOOK & SOUND (optional: change per video so videos don't all look the same) ----------------
STYLE = {"voice": "am_michael+am_fenrir",  # Kokoro narrator; blend two voices with "+"
         "grade": "cool",                   # neutral | warm | cool | noir | vivid
         "music_vol": 0.12,                 # background music level (keep low)
         "sfx": True, "transitions": True, "grain": 2}
