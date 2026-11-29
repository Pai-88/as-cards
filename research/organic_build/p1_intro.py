from common import C

# ---------------- 3.3.1.1 Nomenclature ----------------
s = "3.3.1.1"
C(s, "definition", "Define the term <i>empirical formula</i>.",
  "The simplest whole-number ratio of atoms of each element in a compound.",
  ["<b>simplest whole-number ratio</b> of <b>atoms</b> of each element (in a compound)"],
  "Writing 'simplest ratio of elements' without 'atoms', or forgetting 'whole-number'.", "Spec 3.3.1.1", 2)
C(s, "definition", "Define the term <i>molecular formula</i>.",
  "The actual number of atoms of each element in one molecule of the compound.",
  ["<b>actual number</b> of <b>atoms</b> of each element in a <b>molecule</b>"],
  "", "Spec 3.3.1.1", 2)
C(s, "definition", "What is a <i>general formula</i>? Give the general formulae of alkanes, alkenes (and cycloalkanes) and alcohols.",
  "An algebraic formula that fits every member of a homologous series.<br>Alkanes C_nH_{2n+2}; alkenes and cycloalkanes C_nH_{2n}; alcohols C_nH_{2n+1}OH.",
  ["<b>algebraic formula</b> for a whole <b>homologous series</b>", "alkanes <b>C_nH_{2n+2}</b>", "alkenes <b>C_nH_{2n}</b>"],
  "Cycloalkanes have the same general formula as alkenes (C_nH_{2n}), which is why they can be functional group isomers.",
  "Spec 3.3.1.1; MS 7404/2 Jun 2018 Q4.1", 2)
C(s, "definition", "Distinguish between a <i>structural</i>, a <i>displayed</i> and a <i>skeletal</i> formula, using propan-1-ol.",
  "Structural: minimal detail showing the arrangement of atoms, CH_3CH_2CH_2OH.<br>Displayed: every atom and every bond drawn.<br>Skeletal: zig-zag of C-C bonds, C and H on carbons omitted, functional group drawn in full (the O-H is shown).",
  ["structural: <b>arrangement of atoms</b> without all bonds, e.g. CH_3CH_2CH_2OH",
   "displayed: <b>all atoms and all bonds</b> shown",
   "skeletal: C atoms at <b>angles/line ends</b>, functional group atoms shown"],
  "In a skeletal formula you must still show the H of an OH group, and never draw the C atoms as letters (MS Nov 2020 Q07.1).",
  "Spec 3.3.1.1; MS 7404/2 Jun 2019 general instructions 3.12", 3, "propan1ol")
C(s, "definition", "Define the term <i>homologous series</i>.",
  "A series of compounds with the same functional group and the same general formula; each member differs from the next by CH_2.",
  ["<b>same functional group</b>", "<b>same general formula</b> / successive members differ by <b>CH_2</b>"],
  "", "Spec 3.3.1.1", 2)
C(s, "definition", "What is a <i>functional group</i>?",
  "An atom or group of atoms in a molecule that is responsible for its characteristic chemical reactions.",
  ["group of atoms responsible for the <b>characteristic reactions</b> of the compound"],
  "", "Spec 3.3.1.1", 1)
C(s, "recall", "Give the suffix or prefix used in IUPAC names for: alkene, alcohol, aldehyde, ketone, carboxylic acid, nitrile, halogenoalkane.",
  "alkene: -ene; alcohol: -ol; aldehyde: -al; ketone: -one; carboxylic acid: -oic acid; nitrile: -nitrile (C of CN counted in the chain); halogenoalkane: prefix fluoro-/chloro-/bromo-/iodo-.",
  ["<b>-ene</b>, <b>-ol</b>, <b>-al</b>, <b>-one</b>, <b>-oic acid</b>, <b>-nitrile</b>, <b>halo-</b> prefix"],
  "Nitriles: CH_3CH_2CN is propanenitrile (3 C including the CN carbon), not ethanenitrile and not 'propanitrile'.",
  "MS 7404/2 Jun 2019 Q02.2; ER 7404/2 Jun 2019", 2)
C(s, "recall", "Name CH_3CH(CH_3)CH_2CH_2CH_3.",
  "2-methylpentane (longest chain 5 C, methyl on C2, number from the end nearer the branch).",
  ["<b>2-methylpentane</b>"],
  "Not 4-methylpentane: number from the end that gives the lowest locant.", "Spec 3.3.1.1", 3)
C(s, "recall", "Name CH_3CH(OH)CH(CH_3)CH_3.",
  "3-methylbutan-2-ol. The OH group (the suffix) gets the lowest number, so number from the OH end.",
  ["<b>3-methylbutan-2-ol</b>"],
  "'2-methylbutan-3-ol' is listed in the AQA mark scheme as not credited: the functional group takes priority for the lowest number.",
  "MS 7404/2 Jun 2019 general instructions 3.13; MS Jun 2019 Q18, Jun 2022 Q15", 3)
C(s, "recall", "Name CH_3CHBrCH(CH_3)CH_3.",
  "2-bromo-3-methylbutane. Substituents are listed alphabetically (bromo before methyl); the numbering is a tie (2,3 either way), so the first-cited group (bromo) gets the lower number.",
  ["<b>2-bromo-3-methylbutane</b>"],
  "Not '3-bromo-2-methylbutane' or '2-methyl-3-bromobutane' (both on the AQA not-credited list).",
  "MS 7404/2 Jun 2019 general instructions 3.13", 2)
C(s, "recall", "Name CH_2=CHCH(CH_3)CH_3.",
  "3-methylbut-1-ene. The C=C gets the lowest number (1), so the methyl is on C3.",
  ["<b>3-methylbut-1-ene</b>"],
  "'2-methylbut-3-ene' is not credited: number so the double bond has the lowest locant.",
  "MS 7404/2 Jun 2019 general instructions 3.13", 2)
C(s, "recall", "Draw the structure of 3-methylbutanal.",
  "(CH_3)_2CHCH_2CHO. The aldehyde C is carbon 1, so the methyl is on the third carbon counting from the CHO.",
  ["<b>(CH_3)_2CHCH_2CHO</b> (methyl on C3, CHO is C1)"],
  "Examiners: many drew 2-methylbutanal because they did not count the CHO carbon as C1.",
  "ER 7404/2 Jun 2017 Q08.1", 2)
C(s, "recall", "Name (CH_3)_2CHCH(Cl)CH(CH_3)_2.",
  "3-chloro-2,4-dimethylpentane (5 C chain; Cl on C3; methyls on C2 and C4; 'chloro' before 'dimethyl' because c before m).",
  ["<b>3-chloro-2,4-dimethylpentane</b>"],
  "Ignore the multiplying prefix 'di' when ordering alphabetically; commas between numbers, hyphens between numbers and letters.",
  "MS 7404/2 Jun 2018 Q6.1", 2)
C(s, "recall", "Name CCl_2F_2 and CCl_3F.",
  "CCl_2F_2: dichlorodifluoromethane. CCl_3F: trichlorofluoromethane.",
  ["<b>dichlorodifluoromethane</b>", "<b>trichlorofluoromethane</b>"],
  "Alphabetical order uses chloro before fluoro; 'difluorodichloromethane' is not credited.",
  "MS 7404/2 Jun 2019 general instructions 3.13; MS Nov 2021 Q04.1", 2)
C(s, "recall", "Name the alkene (CH_3)_2C=CH_2.",
  "Methylpropene (2-methylpropene is also accepted).",
  ["<b>methylpropene</b> (allow 2-methylpropene)"],
  "No other position numbers are accepted (e.g. 2-methylprop-1-ene is not on the allowed list); 'isobutene' scores nothing.",
  "MS 7404/2 Jun 2017 Q06.3", 2)
C(s, "recall", "Name (CH_3)_2CHCOOH.",
  "Methylpropanoic acid (2-methylpropanoic acid). The COOH carbon is C1.",
  ["<b>methylpropanoic acid</b>"],
  "", "MS 7404/2 Jun 2023 Q21", 1)
C(s, "calculation", "Give the molecular formula of 2,2,3-trimethylhexane.",
  "Hexane chain (6 C) + 3 methyl groups = 9 C. It is an alkane, so C_nH_{2n+2}: C_9H_20.",
  ["<b>C_9H_20</b> (count chain C + branch C, then use C_nH_{2n+2})"],
  "Examiners (2023) found many students could not get the molecular formula from a name; count every branch carbon.",
  "ER 7404/2 Jun 2023 Q02.4", 2)
C(s, "recall", "How do you work out the number of H atoms on each carbon in a skeletal formula?",
  "Each line end or angle is a C with 4 bonds. H on that C = 4 minus the number of bonds drawn to it (a double bond counts as 2).",
  ["each vertex/line end = <b>C</b>", "number of <b>H = 4 − bonds shown</b>"],
  "Examiners (2017 Q9.2, 2019 Q13): many miscounted H atoms in skeletal structures.",
  "ER 7404/2 Jun 2017; ER Jun 2019", 2)
C(s, "recall", "Why is C_3H_7Br not accepted when an exam asks for the structure of 1-bromopropane?",
  "It is a molecular formula and is ambiguous: it also represents 2-bromopropane. A structure must show which C the Br is on, e.g. CH_3CH_2CH_2Br.",
  ["molecular formula is <b>ambiguous</b>", "must show <b>CH_3CH_2CH_2Br</b>"],
  "Also not credited: CH_3COH for ethanal, C_2H_6O or OHCH_2CH_3 for ethanol, CH_2CH_2 for ethene.",
  "MS 7404/2 Jun 2019 general instructions 3.12", 2, "bromo1propane")

# ---------------- 3.3.1.2 Reaction mechanisms ----------------
s = "3.3.1.2"
C(s, "definition", "What is a <i>free radical</i>?",
  "A species with an unpaired electron (shown by a dot, e.g. Cl•).",
  ["species with an <b>unpaired electron</b>"],
  "Missing radical dots lose marks (penalised once per part).", "Spec 3.3.1.2; MS Jun 2019 Q09", 3)
C(s, "definition", "What does a curly arrow represent in a mechanism?",
  "The movement of a pair of electrons.",
  ["movement of a <b>pair of electrons</b>"],
  "Half-headed arrows show one electron; in polar mechanisms using them loses a mark.", "Spec 3.3.1.2; MS 7404/2 Jun 2019 Q06.1", 3)
C(s, "definition", "Define <i>nucleophile</i> and <i>electrophile</i>.",
  "Nucleophile: an electron pair donor (has a lone pair), e.g. OH^-, CN^-, NH_3.<br>Electrophile: an electron pair acceptor, e.g. H^+, the δ+ H of HBr, δ+ Br in Br_2.",
  ["nucleophile: <b>electron pair donor</b>", "electrophile: <b>electron pair acceptor</b>"],
  "NH_4^+ is not a nucleophile (no lone pair); students confused it with NH_3 (ER 2018 Q18). Only species with a lone pair can be nucleophiles (ER 2019 Q19).",
  "ER 7404/2 Jun 2018 Q18; ER Jun 2019 Q19", 3)
C(s, "recall", "Where must a curly arrow start and finish?",
  "It must start from a lone pair or from the middle of a covalent bond. To form a bond it points to the atom receiving the pair; to break a bond it starts at the bond and points to the atom that takes both electrons.",
  ["starts at a <b>lone pair</b> or a <b>bond</b>", "bond breaking: arrow from <b>bond to atom</b>"],
  "Arrows starting from a negative charge sign or from an atom (not its lone pair) score zero.",
  "MS 7404/2 Jun 2019 general instructions 3.14", 3)
C(s, "recall", "Do you need curly arrows for a free-radical substitution mechanism?",
  "No. Write balanced equations for initiation, propagation and termination with radical dots; curly arrows are not required.",
  ["<b>no curly arrows</b> needed", "equations with <b>radical dots</b>"],
  "Double-headed arrows drawn in a free-radical mechanism are penalised (once).",
  "Spec 3.3.1.2; MS Jun 2019 general instructions 3.14", 2)
C(s, "explain", "Distinguish between homolytic and heterolytic bond fission.",
  "Homolytic: each atom takes one electron of the shared pair, giving two free radicals (Cl-Cl → 2Cl•).<br>Heterolytic: one atom takes both electrons, giving ions (C-Br breaking to give Br^-).",
  ["homolytic: <b>one electron each</b>, gives <b>radicals</b>", "heterolytic: <b>both electrons to one atom</b>, gives <b>ions</b>"],
  "", "Spec 3.3.1.2", 1)
C(s, "recall", "When drawing a mechanism with skeletal formulae (e.g. an elimination), what must you add?",
  "Any H atom that takes part in a step (e.g. the H removed to form the C=C) must be drawn, with its C-H bond.",
  ["show <b>H atoms essential to the mechanism</b>"],
  "Examiners (2017 Q07.1, 2023 Q07.2): skeletal mechanisms were done badly; draw the C-H bond your arrow starts from.",
  "MS 7404/2 Jun 2019 general instructions 3.14; ER Jun 2017", 2)

# ---------------- 3.3.1.3 Isomerism ----------------
s = "3.3.1.3"
C(s, "definition", "Define <i>structural isomers</i>.",
  "Compounds with the same molecular formula but a different structural formula.",
  ["<b>same molecular formula</b>", "<b>different structural formula</b>"],
  "Not 'same formula, different structure': say molecular and structural.", "MS 7404/2 Nov 2020 Q05", 3)
C(s, "definition", "Define <i>stereoisomers</i>.",
  "Compounds with the same structural formula but a different arrangement of the atoms in space.",
  ["<b>same structural formula</b>", "<b>different arrangement of atoms in space</b>"],
  "Examiners (2017): stereoisomers were often confused with structural isomers.",
  "MS 7404/2 Nov 2020 Q05; MS Jun 2017 Q03; ER Jun 2017", 3)
C(s, "recall", "Give an example of a pair of <b>chain</b> isomers with formula C_4H_10.",
  "Butane CH_3CH_2CH_2CH_3 and methylpropane CH_3CH(CH_3)CH_3: same functional group, different carbon skeleton.",
  ["<b>butane</b> and <b>methylpropane</b> (different carbon chain)"],
  "", "Spec 3.3.1.3", 2, "methylpropane")
C(s, "recall", "What are <b>position</b> isomers? Give an example.",
  "Same carbon skeleton and same functional group, but the group is on a different carbon, e.g. 1-bromopropane and 2-bromopropane; but-1-ene and but-2-ene.",
  ["same functional group on a <b>different carbon/position</b>", "e.g. <b>1-bromopropane / 2-bromopropane</b>"],
  "", "Spec 3.3.1.3; MS Jun 2022 Q03.1", 2, "bromo2propane")
C(s, "recall", "What are <b>functional group</b> isomers? Give two examples.",
  "Same molecular formula but different functional groups: propanal and propanone (C_3H_6O); cyclohexane and hex-1-ene (C_6H_12).",
  ["<b>different functional group</b>, same molecular formula", "e.g. <b>propanal / propanone</b> or <b>cycloalkane / alkene</b>"],
  "", "Spec 3.3.1.3; MS Nov 2020 Q05", 2, "propanone")
C(s, "explain", "Explain how E-Z isomerism arises in alkenes.",
  "Rotation about the C=C bond is restricted (the double bond is planar and cannot rotate). If each C of the C=C has two different groups attached, the groups can be fixed on the same side or opposite sides, giving E and Z isomers.",
  ["<b>restricted rotation</b> / C=C <b>cannot rotate</b>", "<b>each C</b> of C=C has <b>two different groups</b>"],
  "Wrong: 'alkenes without stereoisomers have free rotation about the C=C' (ER 2017). Rotation is always restricted; the condition is two different groups on each C.",
  "MS 7404/2 Jun 2017 Q03; MS Nov 2020 Q05; ER Jun 2017", 3)
C(s, "explain", "Why does but-2-ene show E-Z isomerism but but-1-ene and methylpropene do not?",
  "But-2-ene: each C of C=C has H and CH_3 (two different groups). But-1-ene: C1 has two H atoms. Methylpropene: C2 has two CH_3 groups. Two identical groups on one C means no E-Z isomers.",
  ["but-2-ene: <b>each C has two different groups</b> (H and CH_3)", "but-1-ene: <b>two H on C1</b>; methylpropene: <b>two CH_3 on C2</b>"],
  "", "MS 7404/2 Jun 2017 Q03; MS Nov 2020 Q05", 2)
C(s, "recall", "State the Cahn-Ingold-Prelog (CIP) priority rule used to name E and Z isomers.",
  "On each C of the C=C, the attached atom with the higher atomic number has higher priority. If the atoms are the same, move outwards and compare at the first point of difference.<br>Z: both higher-priority groups on the same side. E: on opposite sides.",
  ["higher <b>atomic number</b> = higher priority", "<b>Z = same side</b>, <b>E = opposite sides</b>"],
  "Z is from 'zusammen' (together); remember 'Z = Ze Zame Zide'.", "Spec 3.3.1.3", 3)
C(s, "shape", "Name the isomer of but-2-ene in which the two CH_3 groups are on the same side of the C=C.",
  "Z-but-2-ene (CH_3 outranks H on each carbon and both CH_3 are on the same side).",
  ["<b>Z-but-2-ene</b>"],
  "", "MS 7404/2 Nov 2020 Q05", 3, "zbut2ene")
C(s, "explain", "Use CIP rules to decide whether CH_3CH_2C(CH_3)=CHCl is E or Z when the ethyl group and the Cl are on opposite sides.",
  "Left C: ethyl (C,H,H at the second atom) beats methyl (H,H,H) at the first point of difference. Right C: Cl beats H. The two priority groups (ethyl, Cl) are on opposite sides, so it is the E isomer.",
  ["<b>CH_2CH_3 > CH_3</b> (first point of difference)", "<b>Cl > H</b>", "opposite sides so <b>E</b>"],
  "Do not just compare the size of groups; compare atomic numbers atom by atom.", "Spec 3.3.1.3", 2)
C(s, "explain", "In 3-fluorohex-3-ene, CH_3CH_2CF=CHCH_2CH_3, the two ethyl groups are on the same side of the C=C. Is this E or Z?",
  "Left C: F (atomic number 9) beats CH_2CH_3 (first atom C, 6). Right C: CH_2CH_3 beats H. F and the right-hand ethyl are on opposite sides (because the two ethyls are on the same side), so it is <b>E</b>-3-fluorohex-3-ene.",
  ["left C priority = <b>F</b>; right C priority = <b>CH_2CH_3</b>", "priority groups on <b>opposite sides</b>: <b>E</b>"],
  "Examiners (2023 Q18): most answered Z because the two ethyl groups were on the same side; apply CIP on each carbon separately.",
  "MS 7404/2 Jun 2023 Q18; ER Jun 2023", 2)
C(s, "recall", "Are E-but-2-ene and Z-but-2-ene structural isomers?",
  "No. They have the same structural formula (CH_3CH=CHCH_3); they are stereoisomers (E-Z isomers).",
  ["<b>stereoisomers</b>, not structural isomers"],
  "Examiners (2017 Q14): many thought E-but-2-ene is a structural isomer of Z-but-2-ene.",
  "ER 7404/2 Jun 2017 Q14", 2, "ebut2ene")
C(s, "recall", "How many structural isomers have the formula C_4H_9Br? Name them.",
  "Four: 1-bromobutane, 2-bromobutane, 1-bromo-2-methylpropane, 2-bromo-2-methylpropane.",
  ["<b>4</b>: 1-bromobutane, 2-bromobutane, 1-bromo-2-methylpropane, 2-bromo-2-methylpropane"],
  "Examiners (2017 Q18, 2018 Q15, 2019 Q14): students miss isomers; work systematically (each chain, then each position).",
  "ER 7404/2 Jun 2017, Jun 2018, Jun 2019", 2)
C(s, "recall", "How many structural isomers of C_5H_12 are there? Name them.",
  "Three: pentane, 2-methylbutane, 2,2-dimethylpropane.",
  ["<b>3</b>: pentane, 2-methylbutane, 2,2-dimethylpropane"],
  "3-methylbutane is the same as 2-methylbutane (renumber from the other end).", "Spec 3.3.1.3", 2)
C(s, "recall", "Name the alcohols that are structural isomers of formula C_4H_9OH.",
  "Butan-1-ol, butan-2-ol, 2-methylpropan-1-ol, 2-methylpropan-2-ol (four).",
  ["<b>butan-1-ol, butan-2-ol, 2-methylpropan-1-ol, 2-methylpropan-2-ol</b>"],
  "", "MS 7404/2 Jun 2018 Q7.1", 2, "mepropan2ol")
C(s, "recall", "Name the five alkenes (structural isomers) of formula C_5H_10, and say which has E-Z isomers.",
  "Pent-1-ene, pent-2-ene, 2-methylbut-1-ene, 3-methylbut-1-ene, 2-methylbut-2-ene. Only pent-2-ene has E and Z isomers. (Cyclopentane is a non-alkene isomer.)",
  ["the <b>five</b> names", "<b>pent-2-ene</b> has E-Z isomers"],
  "", "MS 7404/2 Jun 2017 Q03", 2)
