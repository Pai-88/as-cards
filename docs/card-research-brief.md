# Flashcard research brief: AQA AS Chemistry (7404), for an iPhone flashcard web app

Reader: a Year 12 student revising for AQA AS (and A-level Paper 1/2 AS content). The user asked: "do flashcards,
carefully research past papers and marking criteria and specifications". So every card must be grounded in:
1. the live AQA specification (7404 AS subject content pages; local copies of what we already fetched:
   ~/Documents/aqa_chem_atoms_moles_bonding/SPEC.md, ~/Documents/aqa_chem_physical2/SPEC.md,
   ~/Documents/aqa_chem_inorganic/SPEC.md, ~/Documents/aqa_chem_organic/SPEC.md);
2. AQA past-paper MARK SCHEMES (what wording earns each mark, what is rejected, "allow"/"ignore" notes);
3. AQA EXAMINERS' REPORTS (the mistakes students actually make, the questions that went badly).
Find them with WebFetch (never a browser tool). Start at
https://www.aqa.org.uk/subjects/chemistry/as-and-a-level/chemistry-7404-7405/assessment-resources and the AQA filestore
(URLs like https://filestore.aqa.org.uk/sample-papers-and-mark-schemes/<year>/june/AQA-74041-W-MS-JUN<yy>.PDF and
...-WRE-JUN<yy>.PDF for examiner reports; 74041 = AS Paper 1 (inorganic + physical), 74042 = AS Paper 2 (organic +
physical)). If AQA blocks a file, public mirrors of the same AQA documents (for example physicsandmathstutor.com) are
fine; record which. Aim to read at least 4 years of mark schemes and 2 to 3 examiner reports for your area.
Record what you read in research/sources_<area>.md (document, year, what you took from it).

COPYRIGHT: never copy question text. Paraphrase. Short key phrases from mark schemes (the scoring words, under ~12
words) are fine because the point is to learn the exact credited wording; mark them as mark-scheme wording.

OUTPUT: ~/Documents/aqa_chem_cards/data/cards_<area>.json, a JSON array of cards:
{
  "id": "<area letter>-<spec digits>-<nnn>",      e.g. "p-31135-004"
  "area": "Physical" | "Inorganic" | "Organic",
  "spec": "3.1.3.5",                                spec reference (sub-section)
  "topic": "Shapes of molecules",                   short topic name (consistent within a spec section)
  "type": "definition|recall|explain|calculation|mechanism|practical|test|shape|data|equation",
  "front": "the question, as an exam would ask it",
  "back": "a model answer a student can learn, short (1 to 5 lines)",
  "marks": ["each separate mark point the mark scheme credits, with the scoring words in <b>bold</b>"],
  "trap": "the common mistake from examiner reports or mark-scheme rejects (empty string if none)",
  "source": "where it comes from, e.g. 'MS 7404/1 Jun 2019 Q3, ER 2019' or 'Spec 3.1.3.5'",
  "freq": 1 | 2 | 3,                                3 = examined most years, 2 = often, 1 = occasionally
  "img": ""                                         optional image key (list below) when a picture really helps
}
Text may use only these HTML tags: <b> <i> <sub> <sup> <br>. Use real symbols: → ⇌ δ+ δ− ° Δ ⦵ (or <sup>⦵</sup>) and
write formulas with <sub>/<sup> (H<sub>2</sub>SO<sub>4</sub>, SO<sub>4</sub><sup>2−</sup>). No LaTeX, no em dashes
(U+2014); write ranges as "x to y". For mechanisms, describe each curly arrow the way mark schemes do ("M1: arrow from
lone pair on N of NH<sub>3</sub> to δ+ C"). For calculations, give a short worked answer with units and sig figs, and
verify every number with python3.

COVERAGE: every "students should be able to" point in your spec area gets at least one card; the highest-frequency
exam points get several (definitions word-perfect, explain-the-trend, practical method/evaluation, calculations).
Mix types. Target counts are given in your task. Quality over quantity: each card must be correct, unambiguous and
answerable without the notes. Check chemistry carefully against the mark schemes.

IMAGE KEYS available (3D renders, labelled): bonding: al2cl6 becl2 bf3 brf5 ccl4 ch4 chcl3 clf3 co2 diamond graphite
h2o h3o ice icelattice icering icl4 iodine magnesium nacl nh3 nh4 orb_p orb_s pcl5 sf4 sf6 xef2 xef4;
inorganic: al_lat ar cl2 g2shells halides halogens mg_lat na_lat p3radii p4 s8 si_lat;
organic: bromo1propane bromo2propane bromoethane butane cation1 cation2 ebut2ene ethane ethene mepropan2ol
methylpropane propan1ol propan2ol propanal propanone zbut2ene; physical: ch4burn collide_bad collide_good eqbox pressure.
Use an image on the BACK only when it helps (e.g. shapes, structures, isomers); never on a card whose front asks the
student to work out what the picture shows.

Validate the JSON with python3 (json.load) before finishing. Only write inside ~/Documents/aqa_chem_cards/data and
~/Documents/aqa_chem_cards/research. REPORT: card counts per spec section and per type, the sources read, and anything
uncertain.

## ADDENDUM: Biology as well (user: "both biology and chemistry AS level")
Every card also has "subject": "Chemistry" | "Biology". Chemistry ids start c-, Biology ids start b-.
BIOLOGY = AQA AS Biology 7401 (Topics 1 to 4: 3.1 biological molecules, 3.2 cells, 3.3 organisms exchange substances,
3.4 genetic information, variation and relationships), including required practicals 1 to 6.
Spec: https://www.aqa.org.uk/subjects/biology/as-and-a-level/biology-7401-7402/specification/subject-content
(local notes: ~/Documents/aqa_spec_cache/NOTES.md and the folders ~/Documents/aqa_* biology notes).
Papers: 74011 = AS Paper 1, 74012 = AS Paper 2 (filestore names like AQA-74011-W-MS-JUN19.PDF, ...-WRE-...).
For Biology, "area" = the topic name ("Biological molecules", "Cells", "Exchange and transport", "Genetic information").
Biology IMAGE KEYS (3D renders, unlabelled): daughter_a daughter_b helix ladder adp atp water1 water5 animal bacterium
plant virus anaphase chromosome exploded_cell metaphase agglut antibody hiv alv_exploded alveoli gills haemoglobin
crossover packing trna. Output file names: data/cards_bio_<area>.json.
