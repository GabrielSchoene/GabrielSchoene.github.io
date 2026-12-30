"""All the words on the site. Edit here, then run:  python3 build.py

Photos are written as (code, description). Until photos/<code>.jpg exists,
the site shows a placeholder with that code and description.
Codes: 1 = opening page, 2 = Formula SAE, 3 = Field AI, 4 = Virtus, 5 = PEV.
"2a" is on a chapter, "2.1a" is on that chapter's first project page.

Section headings and picture titles are in title case ("PCB Workflow", "What I Did"). Captions,
table labels, link lines and spoken quotes used as headings stay in sentence case.
"""

NAME = "Gabriel Schoene"
EMAIL = "gabemschoene@gmail.com"
TAGLINE = ("Electrical engineer. I design circuit boards, build the hardware around them, "
           "and test it all the way to installation.")
HELLO = "Hi, I’m Gabe!"
# links point at chapters on the opening page
INTRO = ("I’m an electrical engineer who builds <a href=\"#circuit-boards\">circuit boards</a>, "
         "<a href=\"projects/actuator-control-box.html\">subsystems end to end</a>, performs "
         "<a href=\"projects/lidar-noise.html\">root cause analysis</a> and <a href=\"projects/gps.html\">solves problems empirically</a>. For fun I like to work on "
         "<a href=\"#pev\">personal electric vehicles</a>. Follow my journey building things below. "
         "Please click on any project/board that interests you for more info.")

LINKEDIN = "https://www.linkedin.com/in/gabriel-schoene/"
# (date, PDF in files/, picture of its first page in photos/), newest first: the first one is current, the rest are marked outdated
RESUMES = [
    ("December 2026", "Gabriel-Schoene-Resume-2026-12.pdf", "resume-2026-12.webp"),
    ("July 2026", "Gabriel-Schoene-Resume-2026-07.pdf", "resume-2026-07.webp"),
    ("January 2025", "Gabriel-Schoene-Resume-2025-01.pdf", "resume-2025-01.webp"),
]

PORTRAIT = ("1a", "Gabe in a graduation gown on an electric unicycle in front of UCI’s inflatable anteater")

# ------------------------------------------------------------------ chapters
CHAPTERS = {
    "fsae": dict(
        nav="Formula SAE",
        title="Anteater Electric Racing",
        card_title="Formula SAE",
        card_sub="Chief Electrical Engineer",
        dates="2023 to 2026",
        card_pic=("1b", "Car 94 on the paddock with its driver seated and two team members behind"),
        hover=("We took UC Irvine's first electric car to Formula SAE Michigan. I led the electrical team and laid out "
               "the car's safety and high-voltage boards. We passed two technical inspections, and an inspector "
               "called ours the “best Orion-based battery.”"),
        role="Chief Electrical Engineer, UCI FSAE EV",
        when="September 2023 to June 2026",
        intro=("I joined as a general member and grew into leading the electrical team. Together we rebuilt the team, "
               "defined the car's electrical architecture and designed new circuit boards."),
        pic=("2a", "The team on the campus steps with the finished car"),
    ),
    "field": dict(
        nav="Field AI",
        title="Field AI",
        card_title="Field AI",
        card_sub="Hardware Engineering Intern",
        dates="2025 to 2026",
        card_pic=("1c", "Gabe sitting on the lawn with a humanoid and two quadruped robots"),
        hover=("I designed, tested and repaired the electronics that ride on Field AI's robots, and supported them on site. "
               "I brought reported GPS uncertainty from over 30 m to under 1 m on four payloads, and recovered 10+ boards worth ~$15K."),
        role="Hardware Engineering Intern",
        when="January 2025 to July 2026",
        intro=("I worked on robot payload systems, designed internal tooling, solved important problems, "
               "and did what had to be done to keep units moving."),
        pic=("1c", "Gabe sitting on the lawn with a humanoid and two quadruped robots"),
    ),
    "virtus": dict(
        nav="Virtus",
        title="Virtus Maritime",
        card_title="Virtus Maritime",
        card_sub="Electrical Engineer",
        dates="2026 to present",
        card_pic=("1d", "Unmanned surface vessel on open water"),
        hover=("I designed and built the electronics for unmanned surface vessels, from circuit boards and sheet-metal "
               "enclosures through installation on the vessel. I designed 15 PCB layouts in my first 8 weeks of board work."),
        role="Electrical Engineer",
        when="August 2026 to present",
        intro=("I designed various PCBs to streamline assembly and reduce overall system complexity. The team is small, "
               "so I also do much of the fabrication, assembly and installation."),
        pic=("1d", "Unmanned surface vessel on open water"),
    ),
    "pev": dict(
        nav="PEV",
        title="Personal Electric Vehicles",
        card_title="PEVs",
        card_sub="Personal Electric Vehicles",
        dates="Till I die",
        card_pic=("1e", "Barbie scooter with its new battery pack mounted and charging"),
        hover=("Off the clock I build and ride small electric vehicles. "
               "That includes rebuilding a Barbie scooter around a battery pack I assembled from individual cells."),
        role="Personal projects",
        when="",
        intro="Off the clock I build and ride small electric vehicles.",
        pic=("5a", "The Barbie scooter in the garage, behind the bare frame of the purple one it replaced"),
    ),
}

# The last line on each project's card: says the card opens, and what is inside.
GO = {
    "ampeater-evo": "Compare the three generations",
    "safety-board": "See the car before and after",
    "high-voltage-board": "See the system that passed tech",
    "competition-debriefs": "See what broke and what fixed it",
    "custom-bms": "Read what worked and what didn’t",
    "esf": "Browse the forms and schematics",
    "shore-power": "See how it works",
    "gps": "See my tweaks and findings",
    "lidar-noise": "Follow the investigation",
    "humanoid-backpack": "See what I made",
    "board-repair": "See the faults I found",
    "flight-controller": "Go through all six boards",
    "trickle-charger": "See how it works",
    "fuse-boards": "See what it replaced",
    "navigation-breakout": "See what version 1 got wrong",
    "transmitter-splitter": "See my involvement",
    "actuator-control-box": "Watch it in motion",
    "pcb-library": "See my workflow optimizations",
    "barbie-scooter": "Meet V1 and V2",
}
GO_BOARD = {6: "See it in the VIBE Box"}  # a board that stands alone but opens another project's page

# Flagship projects: three photos from the page, under the card's picture. Chosen and cropped by eye in strips.py.
STRIPS = {
    "ampeater-evo": ["2.4c", "2.4g", "2.4j"],         # first 80 V pack, motor controllers, the podium team
    "safety-board": ["2.1f", "2.1c", "2.1g"],         # last year's tangle, the bare board, this year's box
    "high-voltage-board": ["2.2b", "2.2e", "2.2f"],   # last year's pack, the rework, the pack that passed
    "shore-power": ["3.1c", "3.1d", "3.1b"],          # board front, board back, exploded
    "gps": ["3.2c", "3.2d", "3.2e"],                  # trying ground planes, foil shielding, finished payload
    "flight-controller": ["4.12c", "4.7e", "4.8b"],   # hand-wired box, built modules, box on the vessel
    "trickle-charger": ["4.1d", "4.2b", "4.2c"],      # on the oscilloscope, in its enclosure, finished
    "barbie-scooter": ["5.1b", "5.1g", "5.1j"],       # copper busbars, printed motor mount, V2 in the car
}

# ------------------------------------------------------------- Formula SAE
FSAE_ALSO = [
    ("PCB Workflow", [
        "Moved the team from passing zip files over team Slack to GitHub as central file repository",
        "Migrated from separate BOM and design files to design files owning BOM"
        "<ul><li>Ordering time and missing parts decreased</li></ul>",
    ]),
]

# Barbie scooter: why the printed motor mount broke. Both drawings are the same cut through the print.
MOUNT_WHOOPS = ("The screw heads sat in deep holes with thin walls, and almost everything around them was infill.")

# Ampeater Evo, generation by generation. Gen 0 is the car as found.
EVO_PACKS = [
    ("Gen 0", "2.4b", "A 51 V golf-cart battery, shown with its charger"),
    ("Gen 1", "2.4c", "Headway cylindrical cells from the first 80 V pack"),
    ("Gen 2", "2.4d", "An A123 module rated 85.8 V and 5.05 kWh"),
]
EVO_GENS = [  # name, date, nickname
    ("Gen 0", "2023", "Glorified golf cart"),
    ("Gen 1", "2023 to 2024", "Hot-rodded golf cart"),
    ("Gen 2", "fall 2024", "FSAE spec attempt"),
]
# The Evo page is one table with a column per generation. Each row is one of:
#   ("photo", title, shape, [(code, description), "a centered note" or None, per generation])
#   ("text",  title, [short value, per generation])
#   ("prose", title, [sentences or a list of bullets, per generation])
#   ("short", title, like prose but short enough to stay side by side on a phone)
#   ("all",   title, text that applies to every generation)
EVO_TABLE = [
    ("prose", "What I contributed", [
        "Joined in September 2023. The car ran dual motors from a golf-cart battery, and nobody had documented how it was wired.",
        ["Integrated a hobby-grade BMS into the shutdown circuit.",
         "Designed, printed and installed the BMS enclosures.",
         "Traced the undocumented wiring to understand the system."
         "<ul><li>Found that the precharge sequence was wired in the wrong order, engaging the precharge resistor last instead of first.</li></ul>",
         "Did not document it&nbsp;:("],
        ["Led the electrical team of 3 members through a second overhaul.",
         "Did the initial design of the latch board that holds the car off after a fault, then passed it to a teammate.",
         "Integrated the latch board, insulation monitoring and emergency stop."],
    ]),
    ("photo", "Battery", "r43", [(code, d) for _, code, d in EVO_PACKS]),
    ("photo", "Rear of the car", "sq", [
        ("2.4g", "Dual motor controllers before the rebuilds"),
        ("2.4k", "Main scope of change was the BMS integration"),
        ("2.4h", "Enclosure hid the mess from judges"),
    ]),
    ("text", "Pack", ["Allied golf-cart battery", "3 × 25.6 V Headway modules", "A123 module"]),
    ("text", "Chemistry", ["LiFePO4", "LiFePO4", "LiFePO4"]),
    ("text", "Nominal voltage", ["51.2 V", "76.8 V", "85.8 V"]),
    ("text", "Full voltage", ["58.4 V", "87.6 V", "93.6 V"]),
    ("text", "Peak current", ["300 A", "1200 A", "1200 A"]),
    ("text", "Capacity", ["105 Ah", "48 Ah", "58.8 Ah"]),
    ("text", "Energy", ["~5 kWh",
                        '3.7 kWh <span class="aside">(one module was weak, limiting usable energy below rated capacity)</span>',
                        "5.05 kWh"]),
    ("text", "Battery weight", ["49 kg",
                                '~50 kg <span class="aside">(estimate using cell mass)</span>',
                                '45 kg <span class="aside">(pack weight alone)</span>']),
    ("text", "BMS", ["Integrated", "JK smart BMS", "Orion BMS 2"]),
    ("all", "Motors", 'Dual Motenergy ME1507 <span class="aside">(each 14.5 kW continuous, 44 kW peak, 134 Nm)</span>'),
    ("all", "Controllers", 'Dual Kelly KLS96601 <span class="aside">(each 24 to 96 V, 240 A continuous, 600 A peak)</span>'),
    ("photo", "High-voltage electronics", "sq", [
        "Integrated BMS sealed in pack",
        ("2.4e", "Battery management board and relay in a printed enclosure"),
        ("2.4f", "Included FSAE-required electronics; significant scope increase"),
    ]),
    ("photo", "At the track", "r32", [
        ("2.4i", "Evo at the SoCal Shootout in October 2023"),
        "Gen 2 came before the next Shootout",
        ("2.4j", "The team with Evo at the SoCal Shootout, November 2024"),
    ]),
    ("short", "Competition", [
        "Dead last",
        "N/A",
        'Finished second, the program\'s first podium. '
        '<a href="competition-debriefs.html">Read the debrief</a>',
    ]),
]
# The forms on the ESF page. The files are in files/; after changing one, run esf_view.py too.
# "tabs" are shortcuts into the web copy: (label, tab name in lower case, spaces as dashes)
ESF_FORMS = [
    dict(year="2025", title="2025: Our First One", file="AER-2025-ESF.xlsx",
         points=["The program’s first ESF, and I wrote most of it in an 18-hour sprint."],
         tabs=[("Schematics", "ts-schematics"), ("Battery", "accumulator"), ("Precharge", "prechargedischarge"),
               ("Charging", "charging"), ("Shutdown", "shutdown-circuit"), ("Datasheets", "datasheets")]),
    dict(year="2026", title="2026: The Judge Liked It", file="AER-2026-ESF.xlsx",
         points=["The judge on our schematics: “well-executed. They are clear and show that requirements are met.”",
                 "The car we took to Michigan."],
         tabs=[("Schematics", "ts-schematics"), ("Battery", "tractive-battery"), ("Precharge", "prechargedischarge"),
               ("Charging", "charging"), ("Shutdown", "shutdown-circuit"), ("Datasheets", "datasheets")]),
]

# Schematics shown on the ESF page: (heading, [(picture name in esf/media, title, the tab it is on)])
# The first of each group is shown full width, the rest two to a row.
ESF_SCHEMATICS = [
    ("Schematics I Drew in 2026", [
        ("2026-image1", "Inside the Battery", "TS Schematics"),
        ("2026-image2", "High Voltage Outside the Battery", "TS Schematics"),
        ("2026-image24", "Shutdown Circuit", "Shutdown Circuit"),
        ("2026-image20", "Charging, High-Voltage Side", "Charging"),
        ("2026-image19", "Charging Shutdown Circuit", "Charging"),
    ]),
    ("Schematics I Drew in 2025", [
        ("2025-image2", "Inside the Battery", "TS Schematics"),
        ("2025-image1", "High Voltage Outside the Battery", "TS Schematics"),
        ("2025-image10", "Shutdown Circuit", "Shutdown Circuit"),
        ("2025-image7", "Charging, High-Voltage Side", "Charging"),
        ("2025-image6", "Charging Shutdown Circuit", "Charging"),
    ]),
]

# High-voltage board page. The labeled pictures are drawn from these by annotate_hvb.py (run it after editing).
# (title, text, arrow tips on the photo, top-left corner of the label and optionally its width).
# A tip can carry a third number: the x on the label that its arrow leaves from.
HVB_FIXES = [
    ("Fuse block and all its wiring", "Removed. One 12 V feed comes in and the board passes it on.", [(325, 335)], (24, 28)),
    ("Splice buried under tape", "Gone. CAN branches on HVB.", [(385, 822)], (24, 1150)),
    ("Relay connectors could be swapped", "One keyed connector for both coils.", [(1448, 522, 1600)], (1420, 28)),
    ("Many lugs stacked on one post*", "High-voltage devices now feed from HVB.", [(715, 892), (1050, 958)], (690, 1150)),
]
HVB_NOTE = "*No inline fuses in this pack is a rules violation"  # footer under the photo
HVB_BEFORE = ("2.2b", "Last year's high-voltage enclosure, with each problem and its fix labeled")

# The new pack, labeled the same way.
HVB_NEW_FIXES = [
    ("One board in the pack", "Precharge and ready-to-move light.", [(832, 930)], (24, 860, 620)),
    ("High voltage distributed from board", "Devices feed from HVB, so fewer lugs stack on posts.", [(925, 690)], (24, 420, 620)),
    ("Only 2 inline fuses", "Down from 7. The rest are fused on HVB.", [(1415, 290), (2028, 700)], (1750, 24, 626)),
    ("Interchangeable plugs, no splices", "4-pin power/CAN, 6-pin input/BMS.", [(1090, 1185), (1370, 1195)], (860, 1400, 760)),
]
HVB_AFTER = ("2.2f", "This year's battery, with each improvement labeled")

# Board pictures. Positions are mm from the board's top-left corner; a note is (text, center, arrow tips).
# "pad" is the room left and right of the board for labels. Both pictures use the same scale.
# "circles" are (center, half width, half height).
HVB_BOARDS = [
    dict(code="2.2c", label="Before: My Teammate's Precharge Board", desc="The original precharge board, with its voltage sense and identical IR coil connectors circled",
         src="pics/AER/KZ:MZ/HVB/PCC old board top.png", size=(170.3, 151.7), pad=(13, 2), height_side="left",
         loops=[
             [(40.4, -0.4), (124.7, -0.4), (124.7, 19.5), (97.6, 19.5), (97.6, 35.6), (40.4, 35.6)],
         ],
         circles=[((11.0, 116.5), 11.5, 7.4), ((11.0, 132.0), 11.5, 7.4)],
         notes=[("Voltage sense", (82.5, -3.0), []),
                ("Identical IR coil\nconnectors", (52.0, 135.0), [(22.8, 118.0), (22.8, 132.0)])]),
    dict(code="2.2d", label="After: My Refresh", desc="The refreshed board, with each change labeled",
         src="pics/AER/KZ:MZ/HVB/PCC new board top.png", size=(123.5, 151.7), pad=(44, 53), height_side="right",
         loops=[
             [(40.9, 0.7), (85.4, 0.7), (85.4, 12.2), (88.2, 12.2), (88.2, 55.5), (40.9, 55.5)],
             [(59.7, 84.9), (72.3, 84.9), (72.3, 103.5), (46.7, 103.5), (46.7, 120.2), (26.7, 120.2), (26.7, 109.6), (38.2, 109.6), (38.2, 92.3), (59.7, 92.3)],
         ],
         notes=[
             ('High-accuracy components & tighter layout', (97.7, -11.5), [(83.0, 0.4)]),
             ('Voltage sense', (64.6, -1.0), []),
             ('Low-bias amp', (152.0, 50.0), [(72.0, 49.5)]),
             ('TVS\nfor CAN', (-22.0, 42.7), [(9.2, 42.7)]),
             ('HV outputs on board:\nfewer lugs on posts', (154.4, 37.0), [(106.0, 37.0)]),
             ('BMS / bulkhead\ninputs swappable', (-23.0, 67.0), [(3.8, 59.5), (3.8, 75.5)]),
             ('Tabs down:\nprevents shorts', (-23.0, 83.5), [(22.8, 83.5)]),
             ('RTML', (53.2, 98.7), []),
             ('CAN / 12 V:\nidentical outputs', (-23.0, 121.0), [(3.8, 99.0), (3.8, 113.0), (3.8, 127.0), (3.8, 145.0)]),
         ]),
]
HVB_COMPARE = [  # (what, before, after)
    ("Size", "170 × 152 mm", "124 × 152 mm"),
    ("Functions", "Precharge", "Precharge, ready-to-move light, fusing, HV/LV/CAN distribution"),
    ("Sense", "Voltage", "Voltage, 2 × resistor temp, safety bus voltage, low-bias amp (TLV2372)"),
    ("Poka-yoke", "IR coils easily swapped", "IR coils can’t be swapped. 4-pin power/CAN and 6-pin input/BMS are standard, swappable ports"),
]
# The divider rework. The outlines follow "HV mods circled.png"; points are pixels in that file.
HVB_MODS = dict(
    code="2.2e", desc="Back of the board with both reworked voltage sense dividers circled",
    photo="pics/AER/KZ:MZ/HVB/MZ HVB MODS. PLS CIRCLE MODS.HEIC",
    crop=(0, 569, 2983, 3929),  # the part of the photo the template shows
    template=(-21.0, 568.7, 0.416),  # template pixel = (photo pixel - origin) * scale
    loops=[
        [(492,435),(538,445),(594,486),(643,535),(699,573),(744,625),(767,674),(765,730),(741,768),(702,780),(667,757),(639,708),(622,645),(587,601),(545,566),(489,531),(447,482),(439,451),(461,435)],
        [(297,716),(349,720),(412,751),(489,786),(535,811),(559,853),(563,922),(563,1034),(559,1125),(538,1164),(489,1178),(440,1164),(405,1122),(398,1062),(412,992),(435,936),(433,895),(391,867),(314,825),(266,779),(259,748),(273,727)],
    ],
    text="Adding the buffer turned out to be a good call. Its ultra-low input bias current made it possible to raise both sense "
         "dividers (circled) to 50 MΩ and keep the readings accurate, so we met the leakage requirement and passed re-tech the next day. "
         "<a href=\"competition-debriefs.html#michigan\">Read the competition debrief</a>.",
)

DEBRIEF_SLIDE = ("2.3d", "Team debrief slide after the 2024 SoCal Shootout, listing the problems on track and their fixes")
DEBRIEF_TEAM_PIC = ("2.4j", "The team with Evo at the SoCal Shootout, November 2024")  # same photo as on the Evo page
# (issue, problem, action, result, (photo code, caption) or None)
MICHIGAN_ISSUES = [
    ("Contactors Would Not Close",
     "Both contactors would not close.",
     "Used the low-voltage sense I had added to the high-voltage board to diagnose a contactor brownout, then raised the low-voltage bus from 12 V to 14 V to compensate.",
     "The car started the morning of competition for the first time.",
     None),
    ("Battery Leakage",
     "Failed battery inspection on a new limit for leakage between the contactor poles.",
     "Reworked the voltage dividers on the high-voltage board to use more than 50 MΩ total resistance. The very low input bias current op-amp I had specified kept the readings accurate.",
     "Passed battery re-inspection the next day.",
     ("2.3c", "Reworked voltage dividers on the high-voltage board, circled")),
]
SOCAL_OUTCOME = "Passed technical inspection and finished second, the program's first podium."
MICHIGAN_OUTCOME = "Two inspection stickers in the program's first EV entry. A technical inspector called ours the “best Orion-based battery.”"
MICHIGAN_PIC = ("2.3e", "The team with the car at FSAE Michigan")

# ---------------------------------------------------------------- Field AI
FIELD_ALSO = [
    ("Deployment Support", "Supported the deployment team on site with customers."),
    ("Off-Road Test Days", ["Drove the chase vehicle behind an autonomous side-by-side, and recovered it when needed.",
                            "Performed maintenance and repairs on company vehicles.",
                            "Towed the 39 ft base station/vehicle trailer to demo sites."]),
    ("Manufacturing", "Cable parties: crimped cables all day."),
    ("Bring-Up", "Brought up and debugged payloads over SSH on Linux."),
]
FIELD_ALSO_PIC = ("3c", "Me at a customer deployment")

# Shore Power page. Labels are drawn by annotate_shore.py: (text, label center, arrow tip), in the render's own pixels.
SHORE_HERO = "Field/shore/01 Shore Power enclosure.png"
SHORE_BOARD = [  # code, render, heading, description, labels, lettering size
    ("3.1c", "Field/shore/03 Shore Power board.png", "Front View: What Faces Out of the Box",
     "Render of the interface board from the front, with each outside connector labeled", [
         ("Ethernet in", (250, 430), (372, 574)),
         ("Mains inlet and switch", (1400, 95), (1420, 262)),
         ("Power LED", (2040, 190), (1992, 304)),
         ("XT30 to Unitree payloads: power only", (1540, 775), (1231, 634)),
         ("DB25 to Spot payloads: 48 V and Ethernet", (1000, 950), (850, 826)),
     ], 40),
    ("3.1d", "Field/shore/04 Shore Power board - rear.png", "Rear: What Wires to the Power Supply",
     "Render of the interface board from the back, with the two headers that wire to the power supply labeled", [
         ("J1: switched mains to the supply", (470, 660), (466, 505)),
         ("J3: 48 V back from the supply", (1085, 850), (1270, 704)),
     ], 40),
]
SHORE_EXPLODED = ("3.1b", "Field/shore/02 Shore Power exploded view.png",
                  "Exploded render: printed lid, interface board and printed case", [
                      ("Lid with two\nfan grilles", (1790, 968), (1690, 796)),
                      ("Interface board", (380, 1270), (503, 1484)),
                      ("Printed case", (1995, 1565), (1868, 1826)),
                  ], 68)
SHORE_PRINTING = ("I was encouraged to buy an off-the-shelf enclosure and argued for printing one. When the first board "
                  "needed its connectors flipped, we simply reprinted the box. A bulk order would have been scrap.")
SHORE_BOX_POINTS = ["Every connector is on one face, placed to match the board layout.",
                    "Prints without supports, with the logo built into the lid."]
SHORE_RENDER_NOTE = ("Pictures are renders of an earlier version, from before the USB-C output and relay port. "
                     "The supply and harness are not shown.")
SHORE_MINE = [
    "Contributed to schematic capture and layout of the board, and specced a few of its components.",
    "Proposed adding the XT30 after recognizing that our 24 V payloads' input range overlaps this supply. "
    "One box now supplies them too, which halved the number of variants to stock.",
    "Specced a fan and connector that plug into the supply's existing fan drive, instead of adding board complexity as proposed by my colleague.",
    "Added a USB-C laptop charger output to reduce workspace and outlet clutter.",
    "Added an addressable relay port for automated power cycling as teams asked for it.",
    "Designed the 3D-printed enclosure and the harness.",
    "Used plug-in headers throughout, so technicians without specialist training could assemble it.",
    "Assembled 10 of the 15+ units in circulation.",
]
SHORE_OTHERS = [  # who, what
    ("Ajinkya Kamat", ["The initial draft, which ran the fans from a dedicated DC-DC converter."]),
    ("Off the Shelf (COTS)", ["The 48 V, 150 W AC/DC supply."]),
]

# ------------------------------------------------------------ project pages
# code is the page number inside its chapter; pics are lettered from it.
SPRING = dict(
    problem=["The actuator homes by driving into an internal bump stop that sits below its operating range.",
             "With a rigid link, neither setting worked. Closed at operating zero, homing forces the throttle sensor past closed. Closed at the bump stop, the engine idles high."],
    fix=["A spring under tension replaces the rigid link. In normal operation it moves the throttle like a link.",
         "When the actuator homes, the throttle stops at closed and the spring takes up the distance from operating zero to the bump stop.",
         "If the actuator blacks out and homes again, the sensor is not damaged and the engine does not rev."],
    clamp=["A printed clamp in two halves joins the actuator to the spring.",
           "One end is threaded for the actuator. The other has grooves that match the spring’s coils.",
           "Keys line the halves up, and four screws close them."],
    clamp_pic=("4.15c", "The two halves of the clamp"))

PROJECTS = [
    # ---- Formula SAE
    dict(slug="ampeater-evo", chapter="fsae", code="2.4", title="Ampeater Evo", table=True,
         card="UCI's first post-COVID reset electric car. Follow its 3 overhauls to its first podium.",
         lede="Over the course of 2 years, I led the electrical changes for two tractive battery upgrades, increasing voltage from 51 V to 86 V nominal and current from 300 A to 1200 A peak.",
         facts=[("Pack voltage", "51 V to 86 V"), ("Peak current", "300 A to 1200 A"), ("Top speed", "~60% higher"), ("SoCal Shootout 2024", "2nd place")],
         pics=["Evo on its second-generation electronics, driving at UCI before the Shootout"],
         sections=[("@table", None)]),

    dict(slug="safety-board", chapter="fsae", code="2.1", title="Safety Board",
         card="After a chassis change meant my team's boards wouldn't fit, I had to repackage the LV system onto a single board.",
         lede="Three safety circuits (BSPD, latch and TSSI) and the car's power distribution on one board, consolidated in a single week over winter break.",
         natural=True,  # show the header photo uncropped
         facts=[("Board area", "67% smaller"), ("Components", "170"), ("Layers", "4"), ("Design time", "1 week")],
         pics=["The safety board with each function outlined: BSPD, latch, TSSI, power out, DC-DC converter, speaker amp and CCM helper"],
         sections=[
             ("Why", "<p>A late chassis change to pass the FSAE template check left far less room for the low-voltage electronics. Brake plausibility (BSPD), fault latching, status lights (TSSI) and power distribution each had their own board, and they no longer fit.</p>"),
             ("My Scope", "<ul><li>The layout that puts the safety circuits and the DC-DC converter on one board.</li>"
                          "<li>Respecified several components for tighter packaging.</li>"
                          "<li>Its connectors and how they meet the harness.</li>"
                          "<li>The CCM helper: sensor connectors, filtering, a local ground and an amp module.</li></ul>"
                          "<p>Teammates designed the BSPD, latch, and TSSI circuits.</p>"),
             ("# Before and After", [
                 ("@sb_swap", None),
                 ("@sb_wires", None),
                 ("What I Did", ["Completed the layout of 3 existing circuits and the DC-DC converter as a single dense 4-layer board.",
                                 "Designed around bulkheads and connector destinations, not connector functions.",
                                 "Keyed the shutdown connectors so a wiring mistake cannot bypass the safety loop.",
                                 "Added hardware low-pass filters to reduce sensor noise.",
                                 "Added a speaker amp module, which worked."]),
                 ("Result", ["Fits in the car after the chassis change.",
                             "Board area down 67%, from ~43,900 to 14,500 mm².",
                             "A single header for each bulkhead.",
                             "No splices inside the enclosure."]),
             ]),
             ("# CCM Helper", [
                 ("Why Here?", "<p>A planned revision of the CCM, the car's main computer board, was descoped, so the safety board took on its improvements.</p>"),
                 ("What We Added", ["The sensor connectors.",
                                    "Hardware low-pass filters on pedal position sensors, brake pressure sensors, wheel and shock sensors and the speaker signal.",
                                    "An amp module, since the previous amp design didn't work."]),
                 ("The Problem", "<p>The CCM takes its power from the safety board. When a pump or another output switches on, its current drops voltage along the return wire, which shifts the CCM's ground against the board's reference.</p>"),
                 ("The Fix", "<p>A separate local ground on the safety board for the sensors and their filters: a quiet return to the CCM that carries no load current.</p>"),
                 ("@sb_ccm", None),
             ]),
             ("# The Finished Board", [("@sb_board", None)]),
             ("# My First Latch Design", [
                 ("What I Did", "<p>I designed the first latch using SR latches, tested it on a breadboard and then built a soldered version.</p>"),
                 ("What Came Next", "<p>I passed the project to another member, who eventually redesigned it using simpler DPST relays. That is the latch on the board today.</p>"),
                 ("@sb_latch", None),
             ]),
         ]),
    dict(slug="high-voltage-board", chapter="fsae", code="2.2", title="High-Voltage Board",
         card="I owned the consolidation and integration effort to clean up the vehicle's HV systems.",
         lede="I refreshed a teammate's precharge board into the one board inside the battery: precharge, ready-to-move, high-voltage distribution and CAN/power distribution.",
         facts=[("Footprint", "56% smaller"), ("Voltage sense noise", "60 to 3 Vpp"), ("Sense SNR at 420 V", "17 to 43 dB"), ("Inline fuses", "7 down to 2"), ("Components", "150")],
         pics=["3D render of my refreshed high-voltage board"],
         header_class="natural cut",  # a transparent render: uncropped, with no box behind it
         sections=[
             ("@hvb_fixes", None),
             ("@hvb_after", None),
             ("@hvb_boards", None),
             ("What I Did", ["Consolidated precharge, ready-to-move circuit, high-voltage fusing and the CAN wiring onto one 2-layer board.",
                             "Improved component quality and tighter layout resulted in voltage sense noise dropping from 60 V to 3 V peak to peak.",
                             "Added TVS, eliminating previous year's CAN transceiver failures.",
                             "Keyed the connectors so high and low voltage cannot be swapped.",
                             "Added safety daisy chain voltage (SDC) sense.",
                             "We added a low-input-bias-current voltage sense buffer (TLV2372).<ul><li>This allowed us to rework the divider resistance to over 50 MΩ during comp to meet the &gt;50 MΩ contactor leakage requirement and pass tech. (<a href=\"competition-debriefs.html#michigan\">Read about the other competition reworks here</a>.)</li></ul>"]),
             ("@hvb_mods", None),
             ("Result", "<p>Passed battery re-inspection at Michigan the next day, after a rework of its voltage dividers. SDC voltage sensing also helped find the fault that was stopping the car from starting: see <a href=\"competition-debriefs.html\">competition debriefs</a>.</p>"),
         ]),
    dict(slug="competition-debriefs", chapter="fsae", code="2.3", title="Competition Debriefs",
         lede="What went wrong at each competition and what fixed it.",
         facts=[("SoCal Shootout 2024", "2nd place"), ("FSAE Michigan 2026", "Battery and mechanical passed")],
         jump={"SoCal Shootout 2024": "socal", "FSAE Michigan 2026": "michigan"},  # header entry -> section it scrolls to
         pics=["The team working on the car at night during competition week"],
         sections=[("@slide", None), ("@michigan", None)]),

    dict(slug="custom-bms", chapter="fsae", code="2.5", title="Custom Battery Management System",
         lede="A distributed battery management system, designed by a team of four to replace the car's off-the-shelf unit.",
         facts=[], captions=True,
         pics=["The senior design team with its poster and hardware on the table",
               "I specced a wrong resistance value and lost the pre-regulator BJT, so I made do with other components",
               "Debugging communication with a logic analyzer"],
         sections=[
             ("Why", "<p>The car's off-the-shelf Orion BMS 2 took up ~20% of the high-voltage battery's volume, needed more than 400 hand crimps and meant routing over 200 high-voltage wires.</p>"),
             ("What I Did", ["Did the 4-layer layout of the BMS board and hand-soldered it.",
                             "Soldered six TI BQ79656-Q1 monitoring ICs by hand, each a 64-pin HTQFP (10\u00a0×\u00a010 mm, 0.5 mm pitch)."]),
             ("What I Didn’t Do", ["Parts of the schematic capture and speccing were done by my teammate.",
                                   "Teammates handled the firmware."]),
             ("Results", ["Got the chip to wake.",
                          "Verified that signals crossed the isolation.",
                          "The chip did not respond. Possible causes: a missing protection resistor or a poor ground tie."]),
             ("What I Learned", ["Practiced PCB design in Altium.",
                                 "Learned to use rooms to repeat chunks of a circuit."]),
             ("@bms_poster", None),
         ]),

    dict(slug="esf", chapter="fsae", code="2.6", title="Electrical Systems Forms", compact=True,
         lede="Formula SAE makes every electric team prove on paper that its car is safe. Here are two of ours to download.",
         facts=[],
         pics=["The schematic of the inside of the battery, from the 2026 form"],
         sections=[("@forms", None), ("@schematics", None)]),

    # ---- PEV
    dict(slug="barbie-scooter", chapter="pev", code="5.1", title="Barbie Scooter",
         lede="Who knew 20 hp in a kids’ toy could be so much fun?",
         facts=[], pics=[], centered=True,
         covers=[("5.1t", "V1 leaning hard into a corner at night, its rider in a helmet and pads"),
                 ("5.1a", "V2 of the Barbie scooter, with its battery strapped in the footwell")],
         sections=[
             ("@group", dict(id="v1", title="V1: The Purple One", steps=[
                 dict(id="v1-battery", level=3, title="Powered by a Chevy Volt",
                      text="<p>V1 Barbie scooter was jank. I had some old Chevy Volt cells that I duct taped and strapped into a pack. "
                           "The motor mount was a block of wood and a steel plate I had found. Despite its jank, it could push 6 kW (8 hp), "
                           "which was disproportionately more fun than my friend’s 2.5 kW (3.3 hp) build.</p>",
                      photos=[("5.1k", "V1 with its battery strapped in", False),
                              ("5.1m", "Busbar connections. Voltage taps mounted with springs, replacement cell tabs clamped with a threaded plate. "
                                       "Yes, it’s jank. This pack is long retired."),
                              ("5.1n", "The BMS installed"),
                              ("5.1o", "Early powertrain close-up")], grid=True),
                 dict(id="mount-one", level=3, title="The 2x4 Mount",
                      text="<p>A plate with holes I drilled, on a block of 2x4. It was a bit crooked, but it worked fine.</p>",
                      photos=[("5.1l", "The teal plate, on its block of 2x4")], h=300),
                 dict(id="mount-two", level=3, title="The Limiting Factor: Chain Slippage",
                      text="<p>On the old mount, the motor couldn’t put out full torque without the chain slipping. The motor wasn’t quite "
                           "parallel to the hub, and the chain got loose as it stretched. It was time to retire the 2x4.</p>"
                           "<p>After some back-of-the-envelope math, I figured printing a plate was viable with some reasonable margin. "
                           "A 3D print also has better precision than my hand-drilled holes. Lastly, I could make a shim spacer to tilt "
                           "the motor as a chain tensioner (shim not shown).</p>"
                           "<p>The only problem: my math assumed 100% infill, but I tried to get away with less.</p>",
                      photos=[("5.1g", "A printed mount on the motor"),
                              ("5.1d", "The crack, with the motor still on it"),
                              ("5.1e", "The two halves, torn through the infill"),
                              ("5.1f", "One of the bolts")], h=250),
                 "@mount",
                 dict(id="v1-specs", title="Barbie V1", sheet=[
                     ("Performance", [
                         ("Top speed", "40 mph"),
                         ("Peak power", "6 kW (8 hp)"),
                         ("Limited by", "Battery and chain slip"),
                     ]),
                     ("Battery", [
                         ("Cells", "15 Ah prismatic, Chevy Volt"),
                         ("Configuration", "16s3p"),
                         ("Voltage", "59 V nominal, 67 V full"),
                         ("Capacity", "45 Ah rated, ~15 Ah real"),
                         ("Energy", "2.7 kWh rated, ~0.9 kWh real"),
                         ("Max current", "100 A (my limit)"),
                     ]),
                     ("Drivetrain", [
                         ("Motor", "Electro &amp; Co. The One"),
                         ("Motor rating", "11 kW burst, 19 kW peak"),
                         ("Controller", "Kelly KLS6022H"),
                         ("Continuous", "88 A"),
                         ("Peak", "220 A for 30 s"),
                         ("Motor mount", "2x4, then 3D printed"),
                     ]),
                 ], note="Motor and controller ratings are the makers’."),
                 dict(id="crash", level=3, title="The End of Chapter 1",
                      text="<p>After the essentials, Barbie got a new headlight and a plaid wrap for the battery. "
                           "Barbie scooter was a hit. And then it hit a ditch.</p>",
                      video=("barbie-motion", "V1 in motion"), say_below=True,
                      photos=[("5.1p", "Looking sharp in plaid"),
                              ("5.1q", "After the crash"),
                              ("5.1r", "Hey, that’s not supposed to be bent!")], h=330),
             ])),
             ("@group", dict(id="v2", title="Barbie V2 “Barbinator”", steps=[
                 dict(id="transplant", level=3, title="The Transplant",
                      text="<p>V1 came apart on the garage floor, and a pink Razor took its place. "
                           "The Chevy battery had discharged to 1 V per cell and was deemed totaled.</p>",
                      photos=[("5.1s", "V1’s bare frame in front, V2 behind it")], h=480),
                 dict(id="battery", level=3, title="A New Battery in a Weekend",
                      text=["160 Molicel P42A cells in 3D-printed holders.",
                            "Spot-welded copper busbars, using a kWeld.",
                            "Insulated it all with polyimide tape and fish paper.",
                            "Folded the sections together and boxed it up. No duct tape."],
                      photos=[("5.1b", "Cells joined with copper busbars"),
                              ("5.1c", "The pack opened out"),
                              ("5.1h", "Folded together"),
                              ("5.1i", "In its box")], h=300),
                 dict(id="current", level=3, title="How Much Current Can It Take?",
                      text=["<b>Cell limit:</b> 45 A per cell, so 360 A for 8 in parallel, on paper.",
                            "<b>Copper per cell:</b> 0.1 mm × 21 mm is 2.1 mm², about 14 AWG. A wire table rates that at 32 A in chassis wiring, "
                            "and it likely does better with the cell as a big heat sink.",
                            "<b>Busbar:</b> likely the limit. The copper is doubled to 4.2 mm², about 11 AWG (47 A in the same table), "
                            "but the center joint has to carry 8 cells’ worth.",
                            "<b>Not so bad:</b> only the center of the busbar sees the current of all 8 cells. Following the busbar out, "
                            "less current has been collected, so the current density is lower, and the copper can spread some of the heat to those parts. A flat strip also has about 6 times the surface of a round 11 AWG wire, and it can sink heat "
                            "into the cells.",
                            "<b>In practice:</b> the motor is limited to 250 battery amps (E&amp;C’s rating), about 31 A per cell. That is a peak. "
                            "The joint is still five times over the table figure there, so it’s for bursts, not cruising. The pack probably isn’t "
                            "good for the full 8 × 45 A, but we don’t need all that."],
                      photos=[("5.1v", "Copper tinted by current density. The numbers are how many cells’ worth of current flow at that spot.")], h=540),
                 dict(id="burnouts", level=3, title="Meet the Barbinator",
                      text="<p>It’s insanely powerful, and does rolling burnouts on anything that isn’t smooth, hot asphalt. "
                           "I’ve tested it to 45 mph. Field weakening and the higher pack voltage should allow 50+ mph in theory, "
                           "but I did not have the courage to push it there.</p>"),
                 dict(id="sweet-pea", full=("5.1j", "V2 in the back of a car, next to an electric unicycle and a second battery")),
                 dict(id="v2-specs", title="Barbie V2 “Barbinator”", sheet=[
                     ("Performance", [
                         ("Top speed", "45 mph (50+ possible)"),
                         ("Peak power", "15 kW (20 hp)"),
                         ("Limited by", "Motor"),
                     ]),
                     ("Battery", [
                         ("Cells", "160 Molicel P42A"),
                         ("Configuration", "20s8p"),
                         ("Voltage", "72 V nominal, 84 V full"),
                         ("Capacity", "33.6 Ah"),
                         ("Energy", "2.4 kWh"),
                         ("Max current", "250 A (motor limit)"),
                     ]),
                     ("Drivetrain", [
                         ("Motor", "Electro &amp; Co. The One"),
                         ("Motor rating", "11 kW burst, 19 kW peak"),
                         ("Controller", "Flipsky 75450 (VESC)"),
                         ("Continuous", "350 A at 75 V"),
                         ("Peak", "1200 A"),
                         ("Motor mount", "3D printed"),
                     ]),
                 ], note="Motor, controller and cell ratings are the makers’."),
             ])),
         ]),

    # ---- Field AI
    dict(slug="shore-power", chapter="field", code="3.1", title="Shore Power",
         card="A bench power supply that powers payloads, breaks out Ethernet, and is compatible across various product lines.",
         lede="A bench supply that gives a robot payload power and Ethernet from one front panel. I contributed to the board, designed the enclosure and harness, and assembled 10 of the 15+ units.",
         facts=[("Units in use", "15+"), ("Assembled by me", "10"), ("Output", "48 V DC, 150 W"), ("Board", "165 × 29 mm, 2-layer"), ("Enclosure", "173 × 114 × 71 mm, printed")],
         pics=["Render of the Shore Power box: two fan grilles on the lid; Ethernet, DB25, XT30, mains inlet and switch on the front"],
         header_class="natural cut",  # a transparent render: uncropped, with no box behind it
         sections=[
             ("Why", "<p>Colleagues needed to power a payload and connect it to a network on the bench.</p>"),
             ("How It Works", "<p>A switched inlet feeds a COTS 48 V AC/DC supply inside the box. The interface board supplies 48 V and breaks out Ethernet for Boston Dynamics Spot payloads through one DB25 connector, and Unitree payloads with an XT30 for power only.</p>"),
             ("@shore_who", None),
             ("@shore_board", None),
             ("Board Layout", ["Mains stays at one end, at least 5.4 mm from any low-voltage copper.",
                               "48 V reaches the payload over four DB25 pins, with four more for the return.",
                               "All eight Ethernet traces are 37.0 mm, matched within 0.05 mm, on one layer with no vias."]),
             ("@shore_box", None),
         ]),
    dict(slug="gps", chapter="field", code="3.2", title="GPS Accuracy",
         lede="Our payloads could not hold a usable position. I traced it to the USB cameras, then fixed it with fiber cables and shielding.",
         facts=[("Reported position uncertainty", "30+ m to under 1 m"), ("Payloads built", "4"), ("Build rate", "1 to 2 per week")],
         pics=["Me tuning a GPS payload on an outdoor test bench, with foil shielding over its front camera"],
         sections=[
             ("Why", "<p>The project called for navigating by GPS waypoints, and reported position uncertainty was above 30 m. Until that was fixed, the software team could not move forward. "
                     "The success of this project was a legitimate blocker to winning a contract, and they trusted the intern to solve their EMI issues.</p>"),
             ("@step", dict(id="antennas", title="Antennas and Ground Planes",
                 text=["Specced and experimented with various antennas.",
                       "Fabricated metal ground planes to go under them, and tried different shapes and positions."],
                 photos=[("3.2c", "Two antennas on different ground planes, with a third plate being tried by hand")], side=True)),
             ("@step", dict(id="cameras", title="Biggest Findings: USB Cameras, Fiber and Shielding",
                 text=["I tracked the interference down to the payload's USB 3 cameras. USB 3 is a known source of radio noise.",
                       "Replaced the copper USB cables with fiber. Copper can radiate noise along its whole length, while fiber carries the data as light.",
                       "Added shielding."],
                 photos=[("3.2d", "Foil shielding over the front camera during testing, below the GPS antenna")], side=True)),
             ("@step", dict(id="grounding", title="Grounding, and What I Know Now",
                 text=["I bonded the plates and cameras to the robot body, scraping off paint where the contact had to be good, and ran a wire from there to electrical ground.",
                       "I now recognize that the connection to electrical ground was not needed. A ground plane works by being a conductive surface under the antenna, whether or not it is wired to the circuit's ground."],
                 photos=[("3.2b", "My grounding sketch from the time. Orange: bolted through paint (weak ground). Pink: bolted with the paint removed (strong ground). "
                                  "Green: ground wire. Magenta: shielded USB cable. Blue: RealSense cameras.")], h=520)),
             ("Empirical, Not First Principles", "<p>This was an exercise in empirical engineering rather than a first-principles approach. "
                                                "I had acquired <cite>Grounds for Grounding: A Circuit-to-System Handbook</cite> and intended to read it, "
                                                "but the nature of the deadlines didn't leave time, so I pivoted to informed empirical engineering.</p>"),
             ("@step", dict(id="result", title="Result",
                 text="<p>I turned the prototype into a repeatable build, then made and tuned four payloads. All four consistently reported under 1 m.</p>",
                 photos=[("3.2e", "A finished GPS payload, with an antenna on its own metal ground plane at each end of the robot")], h=520)),
         ]),
    dict(slug="lidar-noise", chapter="field", code="3.3", title="LiDAR Noise",
         lede="Software suspected power noise. This is how I tested that, and the factor I missed.",
         card="An exercise in cross-team troubleshooting.",
         facts=[("Suspected", "Power bus noise"), ("Actual causes", "Walking vibration, close obstructions, dirty lens")],
         pics=["Drawing of a LiDAR scan of a room from above, with orange phantom points in four diagonal directions and thick, noisy walls"],
         sections=[("@lidar", None)]),  # the diagram, words included, is in lidar_path.py
    dict(slug="humanoid-backpack", chapter="field", code="3.6", title="Humanoid Backpack Payload",
         lede="A stakeholder needed our payload on a humanoid robot. I repackaged the electronics into a backpack and shipped it in under a week.",
         facts=[("Requirements to shipped", "Under 1 week"), ("Worked", "Independently")],
         pics=["A humanoid robot wearing the Field AI backpack, walking across a construction site"],
         sections=[
             ("What I Did", ["Collected requirements from stakeholder who was working remote.",
                             "Gathered and repackaged the payload electronics into backpack form factor.",
                             "Packaged and shipped finished prototype to stakeholder."]),
             ("@step", dict(id="made", title="What I Made", text="", h=680,
                 photos=[("3.6c", "Open: the payload electronics, antenna and cellular router packed into the backpack", False),
                         ("3.6b", "With the enclosure closed up", False)])),
         ]),
    dict(slug="board-repair", chapter="field", code="3.5", title="Power Board Debugging and Repair",
         lede="Keeping payloads shipping by repairing power distribution boards (PDBs) when replacements were scarce.",
         facts=[("Boards recovered", "10+"), ("Value", "~$15K")],
         cover=("3.5d", "Fifteen power distribution boards laid out in rows"), pics=[], header_class="natural",
         sections=[
             ("My Scope", ["Debugged faulty boards down to the component, performing component-level repairs.",
                           "Reworked them by hand: microcontrollers, power supply parts, MOSFETs and SMD connectors.",
                           "Reflashed the firmware after replacing a microcontroller.",
                           "I did not design this board, but I became one of the two people at the company who knew it best."]),
             ("@pdb_faults", None),
             ("Results", ["<b>10+ boards recovered</b>, worth about $15K.",
                          "<b>Payloads kept shipping</b> through a production ramp, when replacement boards were scarce.",
                          "<b>Repairs held up:</b> a board with rebuilt connector pads later came back from a customer still working."]),
         ]),

    # ---- Virtus: boards are 4.1 to 4.13, see BOARDS below
    dict(slug="actuator-control-box", chapter="virtus", code="4.15", title="VIBE Box",
         lede="VIBE, the Vessel Interface Box Enclosure, is one box that drives the vessel’s controls. I took it from CAD to installation, replacing several splices and drastically reducing total harness length.",
         card="The system that controls the USV. I owned the project from CAD, assembly and validation to install.",
         facts=[("Sheet-metal pieces", "27"), ("Printed parts", "8"), ("Enclosure", "691 × 267 × 123 mm"), ("My part", "CAD to installation")],
         cover=("4.15i", "A finished box on the bench with the lid off, actuators and wiring visible"), pics=[],
         header_class="natural", card_cover=("4.15j", "A finished box from above with the lid off: three actuators, their wiring and the breakout board"),
         sections=[
             ("@step", dict(id="before", title="What It Replaced",
                 text=["This is the old throttle actuator enclosure. It is typical of the problems in the other vessel interface builds.",
                       "Its wiring was spliced by hand.",
                       "Its relay was a generic module that melted, and it needed splices and screw terminals."],
                 renders=[("4.15g", "The generic relay module it replaced")], captions=True,
                 photos=[("4.15e", "The old throttle box with the lid off")], h=560)),
             ("@step", dict(id="scope", title="My Scope",
                 text=["<b>Enclosure:</b> modeled the box and actuator mounts in SolidWorks: 27 sheet-metal pieces from 21 designs, and 8 printed parts.",
                       "<b>Electronics:</b> designed the <a href=\"#control-board\">breakout board</a> that every actuator plugs into, with the control relays integrated.",
                       "<b>Harness:</b> crimped and installed the Mini-Fit Jr. and Deutsch connectors for 3 units.",
                       "<b>Wiring diagrams:</b> drew them to hand off to technicians.",
                       "<b>Calibration:</b> set the travel limits and calibrated each actuator.",
                       "<b>Test and install:</b> ran the box through my burn-in tool, then installed it on the vessel.",
                       "<b>Homing limit:</b> the actuator has to home below its active zone. I added a <a href=\"#spring-coupling\">spring coupling</a>, "
                       "so it can home without damaging the throttle sensor, and without revving the engine if the actuator blacks out."],
                 renders=[("4.15b", "Exploded CAD view of the enclosure")])),
             ("@step", dict(id="control-board", title="The Breakout Board", n=6,
                 text=["Takes commands from a CAN node and carries power and control signals to the actuators.",
                       "Fuses, relays and their drivers are on the board, so nothing is spliced in between.",
                       "The relays are correctly specced; the previous relays melted.",
                       "Every harness ends in a latching connector."],
                 renders=[("4.6a", "3D render of the breakout board")],
                 photos=[("4.6b", "CAD of the board in the box, beside the CAN node that commands it")], h=567)),
             ("@spring", None),
             ("@step", dict(id="in-motion", title="In Motion",
                 text=["Two boxes on the bench with their lids off, moving their actuators."],
                 video=("vibe-motion", ""), side=True)),
             ("@step", dict(id="hatch-controller", title="The Hatch Controller",
                 text=["My first hatch enclosure had a similar problem: its power was spliced with lever connectors inside a small printed box.",
                       "The same breakout board now runs the hatch controller, with no layout change.",
                       "Swapping one vertical header for a right-angle one mirrors the pinout, so both systems share one harness design."],
                 compare=[("4.15h", "Before: my first hatch enclosure, with spliced power"),
                          ("4.6c", "After: the breakout board in the hatch controller, without its relays")])),
         ]),

    dict(slug="flight-controller", chapter="virtus", code="4.7", title="Flight Controller Electronics",
         lede="Everything between the vessel and its flight controller. It started as one serial converter and ended as a single module.",
         facts=[("Board designs", "6"), ("Merged into the module", "4"), ("Designed", "September to November 2026")],
         cover=("4.7a", "3D render of the input module"), header_class="natural cut", pics=[],
         sections=[
             ("@step", dict(id="problem", title="The Problem", text="",
                 photos=[("4.12c", "The flight controller box wired by hand, with splices and an external DC-DC converter. My early converter board is included in this image, at the top right.")], h=700)),
            ("@timeline", [("Early September", "RS-232 Converter v1", "rs232", "rs"), ("Early September", "RS-232 Converter v2", "rs232-isolated", "rsiso"),
                            ("Mid October", "CAN Isolator", "can-isolator", "can"), ("Late October", "Power Input", "power-input", "power"),
                            ("Late October", "Bulkheads", "bulkheads", "bulk"), ("Early November", "Input Module", "input-module", "fc")]),
             ("@group", dict(id="rs232", when="Early September", title="RS-232 to TTL Level Shifter", steps=[
                 dict(id="rs232-before", level=3, title="What It Replaced",
                      text="<ul><li>An off-the-shelf breakout board and adapter</li></ul>"
                           "<h3>Why It Needed Replacing</h3>"
                           "<ul><li>Dupont connectors lack a mechanical locking mechanism</li>"
                           "<li>Screw terminals can back out</li>"
                           "<li>Easy to misconnect screw terminals</li>"
                           "<li>Physically bulky implementation</li></ul>",
                      photos=[("4.12d", "Before: a breakout board on a screw-terminal adapter")], side=True),
                 dict(id="rs232-v1", level=3, title="RS-232 Converter v1", n=12,
                      text=["My first board at Virtus, designed in two days.",
                            "A MAX3243 converts RS-232 to logic-level serial, behind a sealed M12 connector. It is the same chip the adapter above used.",
                            "With no screw terminals, it is more reliable and easier to assemble."],
                      compare=[("4.12a", "Top of v1"), ("4.12b", "Bottom of v1")]),
                 dict(id="rs232-isolated", level=3, title="RS-232 Converter v2", n=11,
                      text=["I recognized a ground loop, so I made an isolated version.",
                            "An ADM3251E isolates both the signal and its power in one chip, with headers to bypass the isolation.",
                            "The BOM got simpler: the new IC needs only 6 passives, all the same 100 nF capacitor, against 7 passives in three values on v1. That was great, since I was hand-assembling v2 for a time."],
                      compare=[("4.11a", "Top of v2"), ("4.11b", "Bottom of v2")]),
             ])),
             ("@group", dict(id="can-isolator", when="Mid October", title="CAN Isolator", steps=[
                 dict(id="can-before", level=3, title="What It Replaced",
                      text=["An isolator in its own 213 × 118 × 54 mm enclosure, not counting its feet, with its own harness.",
                            "It cost $600."],
                      photos=[("4.10c", "The old CAN isolator box on the vessel, outlined")], side=True),
                 dict(id="can-board", level=3, title="My Board", n=10,
                      text=["Replaced that existing enclosure with a board, removing the entire enclosure and its associated harness.",
                            "An isolated CAN repeater based on TI's TIDA-01487 reference design, moved from Altium to a 4-layer KiCad layout."],
                      callout=("About 95% saved", "Not counting an enclosure."),
                      compare=[("4.10a", "Top of the CAN isolator"), ("4.10b", "Bottom of the CAN isolator")]),
             ])),
             ("@step", dict(id="power-input", when="Late October", title="Power Input", n=4,
                 text=["Two isolated DC-DC converters make two 5 V supplies from 9 to 36 V.",
                       "Removed the splicing to an off-the-shelf (COTS) DC-DC converter.",
                       "Supplies the isolated power for the CAN isolator."],
                 compare=[("4.4a", "Top of the power input board"), ("4.4b", "Bottom of the power input board")])),
             ("@step", dict(id="bulkheads", when="Late October", title="Bulkheads", n=8,
                 text=["It’s just a connectorized passthrough.",
                       "Each board connector matches its device’s pinout.",
                       "5 of 7 harnesses were replaced with off-the-shelf (COTS) cables, and the other 2 are made by inserting pre-crimped leads. Before, the wires were spliced one by one."],
                 compare=[("4.8d", "Front of the bulkhead board"), ("4.8e", "Back of the bulkhead board")],
                 photos=[("4.8c", "Before: an M12 pigtail wired by hand"),
                         ("4.8b", "Sealed connectors on the flight controller box on the vessel")], h=320)),
            ("@step", dict(id="input-module", when="Early November", title="Input Module", n=7,
                 text=["Separate boards still meant harnesses between them, so I merged the bulkheads, power input, isolated RS-232 and CAN isolator into one.",
                       "Done in under a day by reusing the routed circuits from all four.",
                       "Removed three boards, the harnesses between them and a separate converter mount."],
                 renders=[("4.7a", "3D render of the input module")],
                 photos=[("4.7e", "Three input modules built and harnessed on the bench")])),
             ("@step", dict(id="functions", title="What the Input Module Does",
                 text="<p>The isolated RS-232 converter (v2), CAN isolator, power input and bulkheads all live on the input module. This is where each of them ended up.</p>",
                 compare=[("4.7c", "Front of the input module"), ("4.7d", "Back of the input module")])),
         ]),

    dict(slug="trickle-charger", chapter="virtus", code="4.1", title="6S Trickle Charger",
         lede="Keeping drones topped off until takeoff.",
         facts=[("Input", "18 to 32 V"), ("Output", "25.2 V, 2 A"), ("Boards", "3")],
         cover=("4.1f", "3D render of the balance board stacked on the charger board"), header_class="natural cut", pics=[],
         sections=[
             ("@step", dict(id="before", title="What It Replaced",
                 text=["Off-the-shelf DC-DC and protection modules, wired together by hand.",
                       "Its output voltage was not stable across temperature: we saw 5+ V when heating the PCB.",
                       "The off-the-shelf protection board only cut off on individual cell overvoltage. It did no balancing.",
                       "It needed one DC-DC converter per battery, which took up a lot of space."],
                 callout=("Both fixed on my board", "It balances the cells, and the charger's output voltage is rated to ±1.5% (±0.38 V at 25.2 V) over temperature (LT8390 datasheet)."),
                 photos=[("4.1e", "The original trickle charger")], side=True)),
             ("@tc_blocks", None),
             ("@step", dict(id="charger", title="Charger Board", n=1,
                 text=["Built around the LT8390, which can step the input up or down to hold the charge voltage.",
                       "Constant-current, constant-voltage charging at 25.2 V, 2 A.",
                       "Fixed 300 kHz switching frequency, with four 60 V MOSFETs.",
                       "Blank schematic to fabrication files in ~2 days.",
                       "I hand-soldered the QFN-28 controller.",
                       'MOSFET ringing <a href="#bring-up">verified with an oscilloscope</a>.'],
                 renders=[("4.1a", "3D render of the charger board")])),
             ("@step", dict(id="balance-board", title="Balance Board", n=2,
                 text=["Two BQ77915 protection ICs, stacked to cover six cells. It plugs straight onto the charger.",
                       "Controls charging only, so a protection trip cannot cut power to a drone in use.",
                       "An ideal-diode charge path allows full charge with minimal loss.",
                       "The ideal-diode driver also makes it stackable: batteries in parallel share one power supply without backfeeding each other.",
                       "Schematic to fabrication files in ~2 days.",
                       "I hand-soldered the TSSOP-24 parts."],
                 renders=[("4.2a", "3D render of the balance board")])),
             ("@step", dict(id="adapter", title="Magnetic Battery Adapter", n=5,
                 text=["Adapts a six-cell battery to a magnetic connector.",
                       "Two per drone: male on the charger lead, female on the battery, so the battery side cannot be shorted.",
                       "The board is designed to avoid soldering to individual pins."],
                 renders=[("4.5a", "3D render of the magnetic adapter")],
                 photos=[("4.5c", "The magnetic connector, male and female halves, as sold"),
                         ("4.5b", "The adapter on the charger's balance lead")], h=300)),
             ("@step", dict(id="bring-up", title="Bring-Up and Evaluation",
                 text=["Three of the first four boards worked at first power-up.",
                       "Only the most egregious ringing measurements are shown here. I checked that we did not exceed the maximum VGS or VDS.",
                       "I did not check for shoot-through, because the inferred efficiency was high:<ul><li>Very low idle power draw without load.</li><li>Under load, power draw was very close to expected.</li><li>Little heating under prolonged load.</li></ul>",
                       "With more time and a differential probe, I would love to verify that the dead time was sufficient.",
                       "In hindsight, I would put the DC-DC driver under the switches. My longest gate trace was 40 mm, which was likely the cause of the excessive ringing."],
                 photos=[("4.1c", "Drain-source voltage on the oscilloscope"), ("4.1d", "Gate-source voltage on the oscilloscope")])),
             ("@step", dict(id="enclosure", title="In Its Enclosure",
                 text="<p>The charger and balance board stack inside one printed box, with the balance lead coming out of the side.</p>",
                 photos=[("4.1b", "The charger with the balance board stacked on top"),
                         ("4.2b", "Both boards inside the printed enclosure"),
                         ("4.2c", "The finished charger")])),
         ]),

    dict(slug="fuse-boards", chapter="virtus", code="4.3", title="Fuse Boards",
         lede="Our previous fuse boards took too long to crimp and came in one size, so I made it all into several PCBs with various sizes and indicator LEDs.",
         facts=[("Ports", "4, 6 or 8"), ("Crimps per box", "32 → 4")],
         cover=("4.3a", "3D render of the eight-port board"), header_class="natural cut", pics=[],
         sections=[
             ("@step", dict(id="previous", title="The Previous Design",
                 text=["Built around an off-the-shelf Blue Sea fuse block. I did the CAD for this box.",
                       "A pain to wire and crimp: 32 crimps in an eight-port box."],
                 photos=[("4.3e", "My CAD of the previous box with its fuse block"),
                         ("4.3b", "The previous eight-port box on the vessel"),
                         ("4.3f", "A previous eight-port box with the lid off, showing the hand-crimped wiring")], h=235)),
             ("@step", dict(id="board", title="The Board",
                 text=["Blade fuses, an indicator LED and a sealed Deutsch connector on every port.",
                       "4 crimps per box now, however many ports.",
                       "Fuse boxes daisy-chain: power comes in one connector and leaves through the other to the next box.",
                       "The same channel design repeats across all three sizes."],
                 renders=[("4.3c", "3D render of the four-port board"), ("4.3d", "3D render of the six-port board"),
                          ("4.3a", "3D render of the eight-port board")])),
             ("@step", dict(id="enclosure", title="The Enclosure",
                 text=["I designed the new box too, in lengths for 4, 6 and 8 ports.",
                       "A welded shell of 0.125 in 5052 aluminium, with a gasketed lid and a removable rear panel for the two power connectors."],
                 photos=[("4.3g", "The eight-port box, mounted flat"), ("4.3h", "Lid off: the board, its ports and the two power connectors")], h=290)),
         ]),

    dict(slug="navigation-breakout", chapter="virtus", code="4.9", title="Navigation Breakout",
         lede="A breakout board for the navigation system, replacing a harness that was spliced by hand.",
         facts=[("Versions", "2"), ("Wire terminals", "24 → 12"), ("Board", "79 × 52 → 72 × 52 mm")],
         cover=("4.9a", "3D render of version 2"), header_class="natural cut", pics=[],
         sections=[
             ("What It Does", "<p>The navigation sensor’s cable needs connectors. Previously it was hand-spliced, which is unprofessional and error-prone. My board breaks out power and signal into internally standardized connectors, and uses color codes on the PCB so anyone can build the assembly without documentation.</p>"),
             ("@step", dict(id="version-1", when="September", title="Version 1: I Forgot Power",
                 text=["I rushed it. Every sensor wire got a terminal, but the power wire's terminal went nowhere: there was no connector to bring power in.",
                       "The boards were already made, so I bodged it. I fitted a Deutsch connector between the other two and wired it to the terminals by hand."],
                 callout=("The bodge worked", "Version 1 went on the vessel with its added power connector."),
                 photos=[("4.9d", "Version 1 with the lid off. The gray connector in the middle is the fix"),
                         ("4.9b", "Version 1 on the vessel, with all three cables plugged in")], h=400)),
             ("@step", dict(id="version-2", when="October", title="Version 2: Done Properly",
                 text=["Power has its own connector, soldered to the board with the other two.",
                       "Only the 12 wires we use get a terminal, so one of the two terminal blocks is gone.",
                       "Every terminal has its wire color printed beside it, so the box can be wired without documentation."],
                 compare=[("4.9c", "Version 1"), ("4.9f", "Version 2, at the same scale")])),
             ("@step", dict(id="enclosure", title="The Enclosure",
                 text=["A bent sheet-metal box, 133 × 78 × 44 mm, designed around the board.",
                       "All three connectors come through one wall. The sensor cable enters through a sealed gland on the other side.",
                       "The box is made to be potted: filled with compound to keep water out."],
                 photos=[("4.9g", "CAD of the version 2 box with the lid off"),
                         ("4.9e", "Version 2: the box, an assembled board and a bare one")], h=400)),
         ]),

    dict(slug="pcb-library", chapter="virtus", code="4.18", title="PCB Parts Library",
         lede="Two things that make every new board faster: parts that are easy to find on the bench, and a quick importer that gets new ones into KiCad.",
         card="Parts that are easy to find on the bench, and a quick importer that gets new ones into KiCad.",
         facts=[],
         cover=("4.18a", "The two parts cabinets: large drawers on the left, small drawers on the right"), header_class="natural duo", pics=[],
         card_cover=("4.18f", "The cabinet of large parts drawers"),
         sections=[
             ("In This Page", '<ol class="toc"><li><a href="#drawers">Component Organization</a> Labeled drawers, and build guides with a map that shows which ones to open.</li>'
              '<li><a href="#importer">The Quick Importer</a> An app I made that turns a downloaded part into one every board can use, BOM info included.</li></ol>'),
             ("@step", dict(id="drawers", title="Component Organization",
                 text=["Every stocked part has a labeled place in one of two cabinets.",
                       "Each build guide has a map of those same drawers, in the same rows and columns. Yellow means this board needs it, with how many to take.",
                       "Below is the map from the VIBE board guide over the real cabinets, with the same drawers outlined in yellow.",
                       "The QR codes on the labels don’t lead anywhere yet. Next I would like each one to open that part’s stock page."],
                 drawers=[("big", "Large Drawers", [
                              (("4.18c", "The large drawers on the VIBE board map, four of them yellow"),
                               ("4.18h", "The large drawer cabinet, with the same four drawers outlined"))]),
                          ("small", "Small Drawers", [
                              (("4.18d", "Left half of the small drawers on the map, two of them yellow"),
                               ("4.18i", "Left half of the small drawer cabinet, with the same two drawers outlined")),
                              (("4.18g", "Right half of the small drawers on the map, three of them yellow"),
                               ("4.18j", "Right half of the small drawer cabinet, with the same three drawers outlined"))])])),
             ("@step", dict(id="importer", title="The Quick Importer",
                 text=["A part downloaded for KiCad comes as separate files: a symbol, a footprint and a 3D model. Drop them in and the app matches them up.",
                       "Paste a DigiKey or Mouser link and it picks up the manufacturer (MFG), part number (MPN) and other details.",
                       "Check that the 3D model sits right on its footprint, nudge it if not, and save. The part is then in the shared library for every board.",
                       "Since each part carries its MFG and MPN, any board that uses the in-house library gets its BOM automatically from the design files, housings and crimps included.",
                       "The library had 121 components in the end. The app is <a href=\"https://github.com/GabrielSchoene/kicad-library-manager\">on GitHub</a>."],
                 photos=[("4.18b", "Importing the same DT13-2P connector: its files on the left, the 3D check on the right"),
                         ("4.18e", "The library, searched for “molex”. Each part shows its 3D model, footprint and symbol")], h=560)),
         ]),
]

# ------------------------------------------------------------ Virtus boards
# n, slug, title, one-line purpose, layers, [(w, h) in mm], parts, lede, bullets, extra section or None, pics
# The picture of all the boards on the Virtus chapter, one entry per panel: (heading, note, [tiles]).
# A tile is (board number, picture in photos/boards, label, line under it or None for the board's purpose).
# A panel is one project: hovering any of it highlights all of it and opens the project page.
# The group with no heading is boards that stand alone, each opening its own page.
BOARD_GROUPS = [
    ("Flight Controller", "Various modules, ultimately unified.", [
        (12, "rs", "RS-232 Converter v1", None),
        (11, "rsiso", "RS-232 Converter v2", None),
        (10, "can", "CAN Isolator", None),
        (4, "power", "Power Input", None),
        (8, "bulk", "Bulkheads", None),
        (7, "fc", "Input Module", None),
    ]),
    ("Trickle Charger", "An end-to-end system for keeping FPVs topped off.", [
        (1, "charger", "Charger", None),
        (2, "bms", "Balance Board", None),
        (5, "adapter", "Magnetic Adapter", "Magnetic Breakaway"),
    ]),
    ("Fuse Boards", "One channel design, three sizes.", [
        (3, "fuse4", "4 Ports", "145 × 97 mm"),
        (3, "fuse6", "6 Ports", "216 × 97 mm"),
        (3, "fuse8", "8 Ports", "287 × 97 mm"),
    ]),
    (None, None, [
        (6, "vibe", "Actuator Breakout", "Simplifies harnessing, with integrated relays"),
        (9, "ins", "Navigation Breakout", None),
        (13, "tx", "Transmitter Splitter", "Deslopping my coworker’s slop"),
    ]),
]

# Boards that live on a project page: number -> (page, place on the page). The rest get their own page.
BOARD_HOME = {
    # no place given: the whole flight controller story reads from the top
    12: ("flight-controller", ""), 11: ("flight-controller", ""), 10: ("flight-controller", ""),
    4: ("flight-controller", ""), 8: ("flight-controller", ""), 7: ("flight-controller", ""),
    1: ("trickle-charger", "charger"), 2: ("trickle-charger", "balance-board"), 5: ("trickle-charger", "adapter"),
    3: ("fuse-boards", "board"),
    6: ("actuator-control-box", "control-board"),
    9: ("navigation-breakout", ""),
}

BOARDS = [
    dict(n=1, title="6S battery charger", purpose="Charges a six-cell drone battery from a 24 V supply",
         layers=4, size=[(75.08, 52.57)], parts="36"),
    dict(n=2, title="6S battery management board", purpose="Protects and balances the battery while it charges",
         layers=2, size=[(52.25, 47.43)], parts="59"),
    dict(n=3, title="Fuse boards", purpose="Fused power distribution with 4, 6 or 8 ports",
         layers=2, size=[(145.25, 96.75), (216.25, 96.75), (286.6, 96.75)], parts="18 to 34"),
    dict(n=4, title="Flight controller power input", purpose="Two isolated 5 V supplies for the controller",
         layers=2, size=[(36.0, 82.0)], parts="10"),
    dict(n=5, title="Magnetic battery adapter", purpose="Magnetic connector for a six-cell battery",
         layers=2, size=[(20.5, 7.25)], parts="2"),
    dict(n=6, title="Actuator breakout", purpose="Connects the vessel’s actuators to the CAN network",
         layers=2, size=[(71.35, 77.4)], parts="21"),
    dict(n=7, title="Flight controller input module", purpose="Four controller boards combined into one",
         layers=4, size=[(121.43, 53.61)], parts="53"),
    dict(n=8, title="Flight controller bulkheads", purpose="Brings sealed M12 connectors onto a board",
         layers=2, size=[(29.0, 66.8)], parts="7"),
    dict(n=9, title="Navigation breakout", purpose="Replaces a hand-spliced navigation harness",
         layers=2, size=[(52.02, 72.32)], parts="4"),
    dict(n=10, title="CAN isolator", purpose="Electrically isolated CAN repeater",
         layers=4, size=[(37.76, 20.4)], parts="26"),
    dict(n=11, title="Isolated RS-232 converter", purpose="Serial converter with isolated signal and power",
         layers=2, size=[(35.28, 20.8)], parts="13"),
    dict(n=12, title="RS-232 converter", purpose="Basic serial converter, my first board at Virtus",
         layers=2, size=[(31.16, 20.5)], parts="12"),
    dict(n=13, slug="transmitter-splitter", title="Transmitter Splitter", purpose="Splitter for a radio transmitter module",
         layers=2, size=[(50.2, 55.8)], parts="46",
         lede="A layout revision for a radio transmitter splitter. It was not deployed.",
         facts=[],
         bullets=["I revised the layout for better routing and signal integrity."
                  "<ul><li>I simplified it from four layers to two for a quicker turnaround, as it was a high-priority item at the time.</li></ul>",
                  "A colleague supplied the schematic and initial draft."],
         extra=None,
         pics=["3D render of the transmitter splitter", "Top view of the transmitter splitter"]),
]

# ------------------------------------------------------------------ footer
EDUCATION = "B.S. Electrical Engineering, circuit design specialization<br>University of California, Irvine, 2026<br>U.S. Citizen"
TOOLS = [
    ("Design", "KiCad, Altium Designer, SolidWorks, Fusion 360"),
    ("Hardware", "Fine-pitch soldering and rework, oscilloscope, logic analyzer, DMM, crimping and harnessing, DFM, PCBA (JLCPCB), 3D printing"),
    ("Languages", "English and Portuguese (fluent), German and Spanish (conversational)"),
]

# ------------------------------------------------------------- safety board page
SB_SHOTS = [  # code, label, crop width in the source photo (keeps relative size), description
    ("2.1d", "Before: Separate Boards and a DC-DC Brick", 730, "The old enclosure with each piece outlined: BSPD, DC-DC converter, latch, TSSI and power distribution"),
    ("2.1e", "After: One Board", 410, "The new safety board with the same pieces outlined in the same colors, plus the CCM helper and speaker amp"),
]

SB_WIRES_NOTE = "Both of these have a lot of wires and suck to work on. But at least the safety board has significantly fewer connections to misconnect. And it fits in the car!"
SB_WIRES = [  # code, label, width over height (so both photos come out the same height), description
    ("2.1f", "Before: Last Year's Car", 1.11, "Last year's low-voltage enclosure buried under its wiring"),
    ("2.1g", "After: This Year's Car", 2.0, "This year's enclosure with the safety board and its harness"),
]

SB_BOARD = [  # code, label, description
    ("2.1b", "Front", "The assembled board on the bench"),
    ("2.1h", "Back", "The underside of the assembled board"),
    ("2.1c", "Bare Board (3D Render)", "3D render of the bare board, with its labeled fuses and connectors"),
]

SB_LATCH_NOTE = "My slide on the first prototype: the IMD fault latch on a breadboard, the soldered version and the wiring diagram."

# ---- PDB repair: the faults, organized under one circled photo (drawn by annotate_pdb.py)
PDB_SHOT = ("3.5b", "The power distribution board with the microcontroller, power supply IC, MOSFETs and J16 and J17 connectors circled")
PDB_NOTE = "Circled: the parts I replaced or soldered."
PDB_FAULTS = [
    ("Technicians pulling SMD connectors off",
     "Soldered the J16 and J17 connectors back on. Where a connector had torn its pads off, I soldered it straight to the surviving traces."),
    ("Engineers shorting 12 V into microcontroller GPIO (2×)",
     "Replaced multiple 64-pin microcontrollers and reflashed the firmware. I knocked off some 0201 passives (0.6 × 0.3 mm) "
     "doing it and replaced those too, so I have soldered parts as small as 0201."),
    ("Power supply driver replacements",
     "Replaced the power supply IC (U1) and the MOSFETs."),
    ("Fan control overload",
     "A substitute fan stopped responding to speed commands because its control input drew more current than the microcontroller pin could supply. "
     "I proposed we drive the line from a spare 5 V output instead, which restored control and protected the microcontroller before units shipped."),
]
