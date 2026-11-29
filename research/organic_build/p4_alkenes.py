from common import C

# ---------------- 3.3.4.1 Structure ----------------
s = "3.3.4.1"
C(s, "definition", "What is an alkene? Give the general formula.",
  "An unsaturated hydrocarbon containing at least one C=C double bond; general formula C_nH_{2n} (one C=C, no rings).",
  ["<b>unsaturated hydrocarbon</b> with a <b>C=C</b>", "<b>C_nH_{2n}</b>"],
  "", "Spec 3.3.4.1", 2)
C(s, "explain", "Why are alkenes attacked by electrophiles?",
  "The C=C double bond (a σ bond plus a π bond above and below the plane) is a region of high electron density, which attracts electrophiles (electron pair acceptors).",
  ["C=C is a region of <b>high electron density</b> (electron rich)", "attracts <b>electrophiles</b>"],
  "Do not say the C=C is 'negative' or 'highly electronegative' (ignored by MS Nov 2021).",
  "Spec 3.3.4.1; MS Nov 2021 Q02.2", 3)
C(s, "shape", "Describe the shape around each carbon of the C=C in ethene and give the bond angle.",
  "Trigonal planar around each C, all six atoms in one plane, H-C-H and H-C=C angles about 120°.",
  ["<b>trigonal planar</b>", "<b>120°</b>"],
  "Examiners (2022 Q16): students struggled to decide whether the shape changes in a reaction; C goes from trigonal planar (120°) to tetrahedral (109.5°) on addition.",
  "Spec 3.3.4.1; ER Jun 2022 Q16", 2, "ethene")

# ---------------- 3.3.4.2 Addition reactions ----------------
s = "3.3.4.2"
C(s, "mechanism", "Name and outline the mechanism for the reaction of ethene with hydrogen bromide.",
  "Electrophilic addition.<br>M2: arrow from the C=C to the H of H-Br (H is δ+).<br>M3: arrow from the H-Br bond to the Br.<br>M4: carbocation CH_3CH_2^+.<br>M5: arrow from a lone pair on Br^- to the C^+.<br>Product bromoethane.",
  ["M1 <b>electrophilic addition</b>", "M2 arrow from <b>double bond to H</b> of HBr", "M3 <b>breaking of H-Br bond</b> (arrow to Br)", "M4 correct <b>carbocation</b>", "M5 arrow from <b>lone pair on Br^-</b> to <b>C^+</b>"],
  "Penalised: half-headed arrows, formal charges on H-Br, a bond drawn to the + of the carbocation.",
  "MS 7404/2 Jun 2023 Q04.1; MS Nov 2021 Q02.1", 3, "bromoethane")
C(s, "mechanism", "Outline the mechanism for the reaction of propene with concentrated sulfuric acid.",
  "Electrophilic addition.<br>M2: arrow from C=C to an H of H_2SO_4.<br>M3: arrow from the H-O bond to the O.<br>M4: secondary carbocation CH_3C^+HCH_3.<br>M5: arrow from a lone pair on the negatively charged O of HSO_4^- to the C^+.<br>Product CH_3CH(OSO_3H)CH_3.",
  ["M1 <b>electrophilic addition</b>", "M2 <b>C=C to H</b> of H_2SO_4", "M3 <b>H-O bond breaks</b>", "M4 <b>carbocation</b>", "M5 <b>lone pair on O^- of HSO_4^-</b> to C^+"],
  "Most common error (examiners 2019 and 2022): leaving the negative charge off the hydrogensulfate ion.",
  "MS 7404/2 Jun 2019 Q06.1; MS Jun 2022 Q07.6; ER Jun 2019, Jun 2022", 3, "cation2")
C(s, "recall", "How is ethanol made from ethene in the lab using sulfuric acid?",
  "React ethene with cold concentrated H_2SO_4 to form ethyl hydrogensulfate, CH_3CH_2OSO_3H; then warm with water to hydrolyse it to ethanol, regenerating H_2SO_4 (acid acts as a catalyst overall).",
  ["<b>conc H_2SO_4</b> gives <b>ethyl hydrogensulfate</b>", "add <b>water</b> (warm) to give <b>ethanol</b>"],
  "", "Spec 3.3.4.2; MS Nov 2020 Q15", 2)
C(s, "mechanism", "Outline the mechanism for the reaction of ethene with bromine.",
  "Electrophilic addition.<br>M2: arrow from the C=C to a Br of Br_2 (the Br nearest the C=C becomes δ+).<br>M3: arrow from the Br-Br bond to the other Br.<br>M4: carbocation CH_2BrCH_2^+.<br>M5: arrow from a lone pair on Br^- to the C^+.<br>Product 1,2-dibromoethane.",
  ["M1 <b>electrophilic addition</b>", "M2 arrow from <b>C=C to a Br</b> of Br-Br", "M3 <b>Br-Br bond breaks</b>", "M4 <b>carbocation</b>", "M5 <b>lone pair on Br^-</b> to C^+"],
  "", "MS 7404/2 Nov 2021 Q02.1", 3)
C(s, "explain", "Bromine is non-polar. Explain how it is attacked by the C=C of an alkene.",
  "The C=C is electron rich (high electron density). As Br_2 approaches, its electrons are repelled, so Br-Br becomes polarised (induced dipole). The δ+ Br is attracted to the C=C and accepts a pair of electrons.",
  ["C=C is <b>electron rich</b> / <b>high electron density</b>", "<b>Br-Br becomes polarised</b>", "<b>δ+ Br attracted to C=C</b>"],
  "", "MS 7404/2 Nov 2021 Q02.2", 2)
C(s, "test", "Describe the test for a C=C bond and the result.",
  "Add bromine water and shake. Alkene: orange (yellow/brown) to colourless (decolourised). Alkane: stays orange (no visible change).",
  ["<b>bromine water</b>", "<b>orange to colourless</b>", "alkane: <b>stays orange / no change</b>"],
  "'Clear' is ignored: clear is not a colour. 'Nothing happens' / 'no observation' is not an observation.",
  "MS 7404/2 Jun 2023 Q01.2; ER Jun 2023 (three quarters scored full marks)", 3)
C(s, "recall", "Give the order of stability of carbocations and explain it.",
  "Tertiary > secondary > primary. Alkyl groups are electron releasing (positive inductive effect); more alkyl groups on the C^+ push more electron density towards it, spreading (stabilising) the positive charge.",
  ["<b>tertiary > secondary > primary</b>", "alkyl groups <b>electron releasing</b> / <b>inductive effect</b>"],
  "Examiners (2023): many did not mention the inductive effect when explaining stability.",
  "MS 7404/2 Jun 2023 Q04.2; ER Jun 2023", 3, "cation1")
C(s, "explain", "Propene reacts with HBr to give 2-bromopropane as the major product and 1-bromopropane as the minor product. Explain why.",
  "2-bromopropane is formed via the more stable carbocation. Its intermediate is a secondary carbocation (CH_3C^+HCH_3), which is more stable than the primary carbocation (CH_3CH_2CH_2^+) that leads to 1-bromopropane, because it has more electron-releasing alkyl groups (inductive effect).",
  ["major product formed <b>via the more stable carbocation</b>", "<b>secondary carbocation more stable than primary</b>", "more alkyl groups: <b>inductive effect</b>"],
  "Talk about the stability of the CARBOCATION INTERMEDIATES, not the products; the products are not carbocations (examiners 2019, 2022, 2023).",
  "MS 7404/2 Jun 2019 Q06.3; MS Jun 2022 Q07.7; MS Jun 2023 Q04.2; ER Jun 2019, 2022, 2023", 3, "bromo2propane")
C(s, "recall", "Name the major product when 2-methylpropene reacts with HBr, and the carbocation it forms through.",
  "2-bromo-2-methylpropane, via the tertiary carbocation (CH_3)_3C^+ (more stable than the primary carbocation that would give 1-bromo-2-methylpropane).",
  ["<b>2-bromo-2-methylpropane</b>", "via <b>tertiary carbocation</b>"],
  "", "MS 7404/2 Jun 2023 Q04.2 (analogous)", 2)
C(s, "recall", "Why does but-2-ene give only one product with HBr but but-1-ene gives two?",
  "But-2-ene is symmetrical: H adding to either C of the C=C gives the same secondary carbocation and only 2-bromobutane. But-1-ene is unsymmetrical: it gives 2-bromobutane (major, via secondary carbocation) and 1-bromobutane (minor, via primary carbocation).",
  ["but-2-ene <b>symmetrical</b>: one product (<b>2-bromobutane</b>)", "but-1-ene: <b>major 2-bromobutane</b>, <b>minor 1-bromobutane</b>"],
  "", "Spec 3.3.4.2", 2)
C(s, "explain", "Iodine monochloride, ICl, adds to propene. Predict the major product.",
  "Cl is more electronegative, so I is δ+ and acts as the electrophile. I bonds to C1 so that the more stable secondary carbocation forms on C2; Cl^- then attacks C2. Major product: 2-chloro-1-iodopropane, CH_2ICHClCH_3.",
  ["<b>Iδ+</b> is the electrophile", "via <b>secondary carbocation</b>: <b>CH_2ICHClCH_3</b>"],
  "Examiners (2018 Q11): the most common wrong answer put I and Cl the wrong way round; use the polarity of I-Cl.",
  "ER 7404/2 Jun 2018 Q11", 1)
C(s, "shape", "What is the shape of a carbocation around the positive carbon?",
  "Trigonal planar, bond angles 120° (three bonding pairs, no lone pair).",
  ["<b>trigonal planar</b>, <b>120°</b>"],
  "", "Spec 3.3.4.2", 1, "cation2")

# ---------------- 3.3.4.3 Addition polymers ----------------
s = "3.3.4.3"
C(s, "definition", "What is addition polymerisation?",
  "Many small unsaturated molecules (monomers containing C=C) join together to form a long saturated chain; no other product is formed.",
  ["<b>monomers with C=C</b> join", "<b>long chain</b>, <b>no other product</b>"],
  "", "Spec 3.3.4.3; MS Nov 2021 Q05.1", 2)
C(s, "shape", "Draw the repeating unit of poly(propene).",
  "-[CH_2-CH(CH_3)]-: two carbons in the main chain, with the CH_3 as a branch on one of them.",
  ["two-carbon repeat <b>-CH_2-CH(CH_3)-</b> with CH_3 as a <b>side group</b>"],
  "Only 30.9% drew it correctly in 2018: the CH_3 is not part of the chain (three C in a row in the chain is wrong).",
  "MS 7404/2 Jun 2018 Q4.6; ER Jun 2018", 3)
C(s, "equation", "Write an equation for the formation of poly(chloroethene) (PVC) from its monomer.",
  "n CH_2=CHCl → -[CH_2-CHCl]_n-",
  ["monomer <b>CH_2=CHCl</b>", "repeating unit <b>-CH_2-CHCl-</b>", "<b>n</b> on both sides"],
  "", "MS 7404/2 Nov 2020 Q06.1", 2)
C(s, "recall", "A section of polymer is -CH_2-CH(CN)-CH_2-CH(CN)-. Identify the monomer and name the polymer.",
  "Monomer CH_2=CHCN, propenenitrile; polymer poly(propenenitrile). The repeating unit is two main-chain C atoms.",
  ["monomer <b>CH_2=CHCN</b> (propenenitrile)", "<b>poly(propenenitrile)</b>"],
  "The monomer is propENEnitrile (has C=C), not propanenitrile; the polymer is saturated (examiners 2022 Q11).",
  "MS 7404/2 Jun 2022 Q11; ER Jun 2022", 2)
C(s, "explain", "Explain why poly(alkenes) are chemically unreactive.",
  "They are saturated (no C=C) and contain only strong, non-polar C-C and C-H bonds, so there is nothing to attract electrophiles or nucleophiles.",
  ["<b>saturated</b> / no C=C", "<b>non-polar</b> (strong) C-C and C-H bonds"],
  "MS Nov 2021: credit 'no polar bonds (in chain)'; do not accept mentioning only C-H.",
  "MS 7404/2 Nov 2021 Q05.2", 2)
C(s, "test", "What is seen when bromine water is shaken with PVC, and why?",
  "No reaction: the mixture stays orange (yellow-orange). PVC is saturated; it has no C=C double bonds.",
  ["<b>no reaction</b> / stays <b>orange</b>", "polymer is <b>saturated</b> / no C=C"],
  "Examiners (2018 Q19): many wrongly thought the polymer contains C=C and decolourises bromine water.",
  "MS 7404/2 Nov 2020 Q06.2; ER Jun 2018 Q19", 2)
C(s, "explain", "Explain why poly(chloroethene) has a much higher melting point than chloroethene.",
  "PVC molecules are much longer, with more electrons (larger M_{r} and surface area), so the intermolecular forces (van der Waals and dipole-dipole) between the chains are much stronger. Melting does not break covalent bonds.",
  ["PVC <b>bigger / more electrons / greater M_{r}</b>", "<b>stronger forces between molecules</b>"],
  "CE = 0 for any mention of hydrogen bonds or breaking covalent bonds on melting (examiners 2017: many lost this).",
  "MS 7404/2 Jun 2017 Q09.1; ER Jun 2017; MS Jun 2022 Q10", 3)
C(s, "explain", "Why is a plasticiser added to PVC, and how does it work?",
  "To make PVC flexible (less brittle), e.g. for cable insulation. Plasticiser molecules get between the polymer chains, pushing them apart and weakening the forces between them, so the chains can slide over each other.",
  ["makes PVC <b>flexible / less brittle</b>", "molecules <b>between chains</b>, <b>weaken intermolecular forces</b>, chains <b>slide</b>"],
  "Examiners (2017): very few knew why plasticisers are added. 'More elastic' is ignored; unplasticised PVC (rigid) is used for window frames.",
  "MS 7404/2 Jun 2017 Q09.3; MS Nov 2020 Q06.3; MS Jun 2018 Q19; ER Jun 2017", 2)
C(s, "recall", "Why is it useful to develop biodegradable polymers to replace poly(alkenes)?",
  "Poly(alkenes) are not biodegradable, so waste builds up in landfill; biodegradable polymers can be broken down by natural processes.",
  ["prevents <b>build-up of waste</b> in landfill", "<b>broken down by natural processes</b>"],
  "", "MS 7404/2 Nov 2021 Q05.3", 1)
