from common import C

C("3.3.1.3", "explain", "6-mark style: explain the difference between structural isomers and stereoisomers, using isomers of C_4H_8 as examples.",
  "Structural isomers: same molecular formula, different structural formula: chain (methylpropene vs but-1-ene), position (but-1-ene vs but-2-ene), functional group (cyclobutane vs but-1-ene).<br>Stereoisomers: same structural formula, different arrangement in space: E- and Z-but-2-ene, which exist because there is no rotation about the C=C and each C has two different groups (H and CH_3).",
  ["<b>structural</b>: same molecular, <b>different structural formula</b>", "<b>stereo</b>: same structural, <b>different arrangement in space</b>",
   "<b>lack of rotation about C=C</b>", "<b>E and Z but-2-ene</b> drawn and named correctly", "examples of <b>chain, position, functional group</b> isomers"],
  "Levels of response: all three areas (definitions, E-Z cause and naming, structural isomer types) are needed for Level 3.",
  "MS 7404/2 Nov 2020 Q05; MS Jun 2017 Q03", 3, "zbut2ene")
C("3.3.1.1", "calculation", "Show that the M_{r} of an alkane with n carbon atoms is 14n + 2 (A_{r} C 12.0, H 1.0).",
  "Alkane C_nH_{2n+2}: M_{r} = 12.0n + 1.0(2n + 2) = 14.0n + 2.0",
  ["<b>C_nH_{2n+2}</b>", "<b>14n + 2</b>"],
  "", "MS 7404/2 Jun 2018 Q4.1", 1)
C("3.3.3.1", "practical", "Describe how to prepare a sample of 2-chloro-2-methylpropane from 2-methylpropan-2-ol and concentrated hydrochloric acid.",
  "Shake the alcohol with concentrated HCl in a separating funnel (release pressure often). Let the layers separate and discard the aqueous layer. Wash the organic layer with NaHCO_3(aq) to remove acid (release CO_2 pressure), then water. Dry with anhydrous CaCl_2 or Na_2SO_4, then distil, collecting the fraction at the boiling point.",
  ["shake with <b>conc HCl</b> in a <b>separating funnel</b>", "wash with <b>NaHCO_3(aq)</b>, <b>release pressure</b>", "<b>dry</b> and <b>distil</b>"],
  "", "Spec 3.3.3.1 (practical opportunity)", 1)
C("3.3.3.1", "calculation", "3.00 cm^{3} of 1-bromobutane (density 1.27 g cm^{-3}, M_{r} 136.9) is hydrolysed, giving 1.32 g of butan-1-ol (M_{r} 74.0). Calculate the percentage yield.",
  "Mass = 3.00 × 1.27 = 3.81 g<br>n = 3.81 / 136.9 = 0.0278 mol<br>Expected mass of butan-1-ol = 0.0278 × 74.0 = 2.06 g<br>% yield = 1.32 / 2.06 × 100 = 64.1%",
  ["mass from <b>volume × density</b> (3.81 g)", "moles <b>0.0278</b>; expected <b>2.06 g</b>", "<b>64.1%</b>"],
  "Examiners (2017 Q6.2): combining volume and density was beyond many students.",
  "MS 7404/2 Jun 2017 Q06.2 (own numbers); ER Jun 2017", 2)
C("3.3.4.2", "recall", "Name the major organic product when propene reacts with concentrated sulfuric acid and the product is then warmed with water.",
  "Propan-2-ol (via the secondary carbocation, giving CH_3CH(OSO_3H)CH_3, which is hydrolysed).",
  ["<b>propan-2-ol</b>"],
  "The minor product (via the primary carbocation) is propan-1-ol.", "MS 7404/2 Jun 2019 Q06.2; MS Jun 2022 Q07.7", 2, "propan2ol")
C("3.3.4.2", "explain", "Why is the reaction of ethene with HBr described as electrophilic addition?",
  "The δ+ H of HBr is an electrophile: it accepts a pair of electrons from the C=C. Addition: two molecules combine to form a single product, with the C=C becoming a single bond.",
  ["<b>H δ+</b> is an <b>electrophile</b> (electron pair acceptor)", "<b>addition</b>: two reactants give <b>one product</b>"],
  "", "Spec 3.3.4.2", 2)
C("3.3.4.3", "recall", "Give an example of how knowledge of poly(alkenes) has developed over time.",
  "Poly(ethene) was first made by accident at very high pressure (giving branched, low-density poly(ethene)); later Ziegler-Natta catalysts allowed low-pressure production of unbranched, high-density poly(ethene). Plasticisers were developed to make flexible PVC.",
  ["<b>LDPE</b> at high pressure; later <b>catalysts</b> gave <b>HDPE</b>", "<b>plasticisers</b> for flexible PVC"],
  "", "Spec 3.3.4.3", 1)
C("3.3.5.2", "explain", "Explain why propan-2-ol has a higher boiling point than propanone.",
  "Propan-2-ol has hydrogen bonds between its molecules (O-H group). Propanone has only dipole-dipole and van der Waals forces. Hydrogen bonds are stronger, so more energy is needed to separate propan-2-ol molecules.",
  ["propan-2-ol has <b>stronger intermolecular forces</b>", "<b>hydrogen bonds between molecules</b>", "propanone: <b>dipole-dipole / van der Waals</b>"],
  "Any reference to breaking covalent bonds loses the first two marks.", "MS 7404/2 Nov 2021 Q03.4", 2)
C("3.3.6.2", "definition", "What does the molecular ion peak in a mass spectrum tell you?",
  "The molecular ion (M^+) is the whole molecule with one electron removed; its m/z (the peak furthest to the right, ignoring small isotope peaks) gives the M_{r}. In high resolution it gives the precise mass to 4 d.p.",
  ["<b>M^+</b>: molecule minus one electron", "its <b>m/z = M_{r}</b>"],
  "", "Spec 3.3.6.2", 2)
C("3.3.6.2", "calculation", "A compound has a molecular ion at m/z 60.0573. Is it CH_4N_2O, C_3H_8O or C_2H_4O_2? (^{1}H 1.0078, ^{12}C 12.0000, ^{14}N 14.0031, ^{16}O 15.9949)",
  "CH_4N_2O = 12.0000 + 4.0312 + 28.0062 + 15.9949 = 60.0323<br>C_3H_8O = 36.0000 + 8.0624 + 15.9949 = 60.0573<br>C_2H_4O_2 = 24.0000 + 4.0312 + 31.9898 = 60.0210<br>Answer: C_3H_8O.",
  ["precise M_{r}: <b>60.0323, 60.0573, 60.0210</b>", "<b>C_3H_8O</b>"],
  "", "Spec 3.3.6.2 (own numbers)", 2)
C("3.3.6.3", "explain", "Why is it hard to tell propan-1-ol from propan-2-ol by the main IR absorptions, and how can IR still be used?",
  "Both have the same bonds (O-H 3230 to 3550, C-O, C-H), so the functional group peaks are the same. Their fingerprint regions (below 1500 cm^{-1}) differ: compare each with database spectra for an exact match.",
  ["<b>same functional groups / same bonds</b>", "use the <b>fingerprint region</b>, <b>compare with known spectra</b>"],
  "", "MS 7404/2 Jun 2018 Q7.1 (indicative content)", 2)
C("3.3.6.3", "data", "A compound C_4H_8O has an IR peak at 1720 cm^{-1}, no O-H absorption and gives no silver mirror with Tollens'. Suggest its identity.",
  "C=O but no O-H, and not an aldehyde, so a ketone: butanone, CH_3COCH_2CH_3.",
  ["<b>C=O</b> (1680 to 1750), <b>no O-H</b>", "no Tollens' reaction: <b>ketone</b>, <b>butanone</b>"],
  "", "MS 7404/2 Jun 2018 Q7.1; Spec 3.3.6.3", 2)
