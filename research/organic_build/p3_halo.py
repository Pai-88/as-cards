from common import C

# ---------------- 3.3.3.1 Nucleophilic substitution ----------------
s = "3.3.3.1"
C(s, "explain", "Why is the carbon atom of a C-Br bond attacked by nucleophiles?",
  "Br is more electronegative than C, so the C-Br bond is polar: C is δ+ and Br is δ−. The electron-deficient δ+ C attracts the lone pair of a nucleophile.",
  ["Br <b>more electronegative</b> so C-Br is <b>polar</b>", "<b>δ+ C</b> attracts the <b>lone pair</b> of the nucleophile"],
  "", "Spec 3.3.3.1", 2, "bromoethane")
C(s, "recall", "Give the reagent, conditions and organic product when 1-bromopropane reacts with hydroxide ions.",
  "Aqueous sodium (or potassium) hydroxide, warm / heat under reflux. Product: propan-1-ol (nucleophilic substitution).",
  ["<b>NaOH(aq)</b> / KOH(aq)", "<b>warm / reflux</b>", "<b>propan-1-ol</b>"],
  "Name the full reagent (sodium hydroxide), not 'OH^-' or 'hydroxide ions' (MS general instructions 3.11).",
  "Spec 3.3.3.1; MS 7404/2 Jun 2019 general instructions 3.11", 3)
C(s, "mechanism", "Name and outline the mechanism for the reaction of bromoethane with aqueous hydroxide ions.",
  "Nucleophilic substitution.<br>M2: curly arrow from a lone pair on the O of OH^- to the δ+ C of C-Br.<br>M3: curly arrow from the C-Br bond to the Br.<br>Products CH_3CH_2OH + Br^-.",
  ["M1 <b>nucleophilic substitution</b>", "M2 arrow from <b>lone pair on O of OH^-</b> to the <b>C of C-Br</b>", "M3 arrow from the <b>C-Br bond to the Br</b>"],
  "Lost marks: formal charges or wrong δ+/δ− on C-Br; extra arrows on NaOH; arrows that look like an elimination. An SN1 version (C-Br breaks first, then OH^- attacks the carbocation) is also credited.",
  "MS 7404/2 Jun 2017 Q06.1; MS Jun 2023 Q03.1; MS Jun 2018 Q6.3", 3)
C(s, "recall", "Give the reagent and conditions to convert 1-bromopropane into butanenitrile. Why is this reaction useful?",
  "Potassium cyanide (KCN) dissolved in ethanol and water (aqueous ethanol), heat under reflux. Product CH_3CH_2CH_2CN, butanenitrile. It adds one carbon to the chain.",
  ["<b>KCN</b> in <b>aqueous ethanol</b>", "<b>reflux</b>", "<b>butanenitrile</b>; chain <b>extended by one C</b>"],
  "'Cyanide ion' or 'CN^-' is not a reagent; KCN is (MS general instructions 3.11). Name the nitrile counting the CN carbon.",
  "MS 7404/2 Jun 2019 Q02; MS Nov 2021 Q14", 3)
C(s, "mechanism", "Outline the mechanism for the reaction of bromoethane with cyanide ions.",
  "Nucleophilic substitution.<br>M1: arrow from the lone pair on the <b>C</b> of :C≡N^- to the δ+ C of C-Br.<br>M2: arrow from the C-Br bond to the Br.<br>Product CH_3CH_2CN (propanenitrile) + Br^-.",
  ["M1 arrow from <b>lone pair on C of CN^-</b> to the <b>C of the CH_2 group</b>", "M2 arrow from <b>C-Br bond to Br</b>"],
  "Most common error (examiners 2019): leaving the negative charge off the cyanide ion. Students also struggled to name propanenitrile.",
  "MS 7404/2 Jun 2019 Q02.1, Q02.2; ER Jun 2019", 3)
C(s, "recall", "Give the reagent and conditions for making ethylamine from bromoethane, and explain why the ammonia is in excess.",
  "Excess ammonia dissolved in ethanol, heated in a sealed tube (under pressure). Excess NH_3 makes the primary amine the main product (reduces further substitution) and the second NH_3 removes H^+ from the intermediate.",
  ["<b>excess ammonia</b> in <b>ethanol</b>", "<b>heat</b> in a <b>sealed tube / pressure</b>", "excess limits <b>further substitution</b>"],
  "", "Spec 3.3.3.1; MS Nov 2020 Q01.5", 2)
C(s, "mechanism", "Outline the mechanism for the reaction of 1-iodopropane with ammonia to form propylamine (5 marks).",
  "M1: nucleophilic substitution.<br>M2: arrow from lone pair on N of NH_3 to the δ+ C of C-I.<br>M3: arrow from the C-I bond to the I.<br>M4: intermediate CH_3CH_2CH_2NH_3^+ (+ on N).<br>M5: a second NH_3 removes H^+: arrow from an N-H bond to the N. Products CH_3CH_2CH_2NH_2 + NH_4I.",
  ["M1 <b>nucleophilic substitution</b>", "M2 <b>lone pair on N of NH_3</b> to <b>C of C-I</b>", "M3 <b>C-I bond to I</b>", "M4 <b>alkylammonium ion</b> with + on N", "M5 arrow from <b>N-H bond to N</b>"],
  "Examiners (2022): a common error was drawing ammonia with a negative charge. NH_3 is neutral.",
  "MS 7404/2 Jun 2022 Q05.1; MS Nov 2020 Q01.5; ER Jun 2022", 3)
C(s, "explain", "Explain why iodoalkanes are hydrolysed faster than chloroalkanes.",
  "The C-I bond is weaker (lower bond enthalpy, 228 kJ mol^{-1}) than the C-Cl bond (346 kJ mol^{-1}), so C-I breaks more easily and the reaction is faster.",
  ["<b>C-I is weaker</b> / has <b>lower bond enthalpy</b> than C-Cl", "so <b>breaks more easily</b>"],
  "Must compare the two C-X bonds. Polarity, electronegativity, bond length and atom size are ignored; 'iodine is more reactive than chlorine' is penalised.",
  "MS 7404/2 Jun 2018 Q6.6; MS Jun 2023 Q03.2; MS Nov 2021 Q16; ER Jun 2018", 3)
C(s, "explain", "C-F is the most polar C-X bond. Why are fluoroalkanes the slowest to undergo nucleophilic substitution?",
  "Rate is controlled by bond enthalpy, not polarity. C-F has the highest bond enthalpy (about 467 kJ mol^{-1}), so it is the hardest to break.",
  ["rate depends on <b>bond enthalpy</b> (not polarity)", "<b>C-F strongest</b>"],
  "Examiners (2017 Q16): many believed the fluoroalkane would react fastest.",
  "ER 7404/2 Jun 2017 Q16", 2)
C(s, "practical", "Describe how to compare the rates of hydrolysis of 1-chlorobutane, 1-bromobutane and 1-iodobutane.",
  "Put the same volume of each halogenoalkane in separate tubes with ethanol (solvent). Warm tubes of aqueous silver nitrate and the samples in a water bath at the same temperature (about 50 °C). Add the same volume of AgNO_3(aq) to each at the same time and time how long a precipitate takes to appear.",
  ["<b>same amounts</b>, <b>ethanol</b> as solvent", "<b>water bath</b>, same temperature", "add <b>AgNO_3(aq)</b>, time until <b>precipitate</b> forms"],
  "Ethanol is used because halogenoalkanes do not mix with water; water acts as the nucleophile.",
  "Spec 3.3.3.1 (practical opportunity)", 2)
C(s, "test", "Give the colour of the precipitate formed in the hydrolysis practical with AgNO_3 for chloro-, bromo- and iodoalkanes, and the order of appearance.",
  "AgCl white; AgBr cream; AgI yellow. The yellow AgI appears first, then cream AgBr, then white AgCl (iodo fastest).",
  ["<b>white</b> AgCl, <b>cream</b> AgBr, <b>yellow</b> AgI", "iodoalkane <b>fastest</b>"],
  "", "Spec 3.3.3.1; MS Jun 2023 Q03.2", 2)
C(s, "data", "A graph shows [I^-] and [Br^-] against time when an iodoalkane and a bromoalkane are hydrolysed. How does the graph show which reacts faster, and why?",
  "The iodide graph has the steeper gradient (I^- is produced more rapidly). This is because C-I is weaker than C-Br.",
  ["iodide produced <b>more rapidly</b> / <b>steeper gradient</b>", "<b>C-I weaker</b> than C-Br"],
  "Examiners (2023): fewer than one fifth scored both marks; describe the graph AND explain with bond enthalpy.",
  "MS 7404/2 Jun 2023 Q03.2; ER Jun 2023", 2)
C(s, "recall", "Which of these can act as a nucleophile: H_2O, OH^-, NH_3, NH_4^+, CN^-, H^+?",
  "H_2O, OH^-, NH_3, CN^- (each has a lone pair it can donate). NH_4^+ and H^+ have no lone pair.",
  ["species with a <b>lone pair</b>: <b>H_2O, OH^-, NH_3, CN^-</b>"],
  "Examiners (2018 Q18): NH_4^+ was often chosen wrongly.", "ER 7404/2 Jun 2018 Q18; ER Jun 2019 Q19", 2)
C(s, "recall", "Give three uses of halogenoalkanes and why CFC use is now restricted.",
  "Refrigerants, solvents, pharmaceuticals (and anaesthetics, fire retardants). CFCs are restricted because they deplete the ozone layer.",
  ["<b>refrigerants, solvents, pharmaceuticals</b>", "CFCs <b>deplete ozone</b>"],
  "", "Spec 3.3.3", 1)

# ---------------- 3.3.3.2 Elimination ----------------
s = "3.3.3.2"
C(s, "recall", "Give the reagent and conditions for elimination of HBr from 2-bromopropane, and name the organic product.",
  "Potassium hydroxide dissolved in ethanol (ethanolic KOH), heat (reflux). Product: propene.",
  ["<b>KOH in ethanol</b>", "<b>heat / reflux</b>", "<b>propene</b>"],
  "Aqueous, warm conditions favour substitution (alcohol); ethanolic, hot conditions favour elimination (alkene).",
  "Spec 3.3.3.2", 3)
C(s, "explain", "What is the role of the hydroxide ion in (a) substitution and (b) elimination reactions of halogenoalkanes?",
  "(a) Nucleophile: donates a lone pair to the δ+ C.<br>(b) Base: accepts a proton (H^+) from the C next to the C-X.",
  ["substitution: <b>nucleophile</b> (lone pair donor)", "elimination: <b>base</b> / <b>proton acceptor</b>"],
  "Examiners (2018, 2022): many did not know the role of OH^- in elimination. Only 'base' or 'proton acceptor' scores.",
  "MS 7404/2 Jun 2018 Q6.4; MS Jun 2022 Q22; ER Jun 2022", 3)
C(s, "mechanism", "Outline the elimination mechanism for 2-bromopropane with KOH in ethanol.",
  "M1: arrow from a lone pair on O of OH^- to an H on a C adjacent to the C-Br.<br>M2: arrow from that C-H bond to the C-C bond (forming C=C).<br>M3: arrow from the C-Br bond to the Br.<br>Products CH_2=CHCH_3 + H_2O + Br^-.",
  ["arrow from <b>lone pair on O of OH^-</b> to <b>H on adjacent C</b>", "arrow from <b>C-H bond to C-C bond</b>", "arrow from <b>C-Br bond to Br</b>", "<b>propene</b> structure"],
  "The C-H to C-C arrow only scores if OH^- is shown attacking that H. In 2023 just under a quarter got full marks on an elimination mechanism.",
  "MS 7404/2 Jun 2018 Q6.4; ER Jun 2018; ER Jun 2023", 3)
C(s, "explain", "2-bromopropane reacts with KOH to give two different organic products. Name them and the type of reaction forming each.",
  "Propan-2-ol by nucleophilic substitution (OH^- acting as nucleophile) and propene by elimination (OH^- acting as base). Both happen at the same time (concurrently).",
  ["<b>propan-2-ol</b>: <b>nucleophilic substitution</b>", "<b>propene</b>: <b>elimination</b>"],
  "", "Spec 3.3.3.2", 3, "bromo2propane")
C(s, "recall", "Name all the organic products of elimination when 2-bromobutane is heated with ethanolic KOH.",
  "But-1-ene, E-but-2-ene and Z-but-2-ene (H can be removed from C1 or C3).",
  ["<b>but-1-ene</b>", "<b>E- and Z-but-2-ene</b>"],
  "Examiners (2022 Q21): students found it hard to deduce which products form by substitution and/or elimination; the substitution product is butan-2-ol.",
  "ER 7404/2 Jun 2022 Q21", 2)
C(s, "recall", "Name the type of reaction and the organic product when 2-bromo-2-methylpropane is heated with ethanolic KOH.",
  "Elimination; product methylpropene, (CH_3)_2C=CH_2.",
  ["<b>elimination</b> (allow base elimination)", "<b>methylpropene</b>"],
  "Examiners (2017): most knew it was elimination but few named methylpropene correctly.",
  "MS 7404/2 Jun 2017 Q06.3; ER Jun 2017", 2)
C(s, "explain", "How do conditions decide whether a halogenoalkane mainly undergoes substitution or elimination with hydroxide?",
  "Substitution is favoured by aqueous solution and lower (warm) temperature. Elimination is favoured by ethanol as solvent and higher (hot) temperature.",
  ["<b>aqueous, warm</b>: substitution", "<b>ethanolic, hot</b>: elimination"],
  "", "Spec 3.3.3.2", 2)

# ---------------- 3.3.3.3 Ozone depletion ----------------
s = "3.3.3.3"
C(s, "equation", "Write an equation to show how ultraviolet light produces chlorine radicals from CF_2Cl_2 in the upper atmosphere.",
  "CF_2Cl_2 → •CF_2Cl + Cl• (UV breaks the weakest bond, C-Cl, homolytically).",
  ["<b>CF_2Cl_2 → •CF_2Cl + Cl•</b> (dot on both radicals)"],
  "Examiners (2019 Q9.1): many missed a radical dot on one or both products. C-Cl breaks, not C-F, because C-Cl is weaker.",
  "MS 7404/2 Jun 2019 Q09.1; MS Nov 2021 Q04.2; ER Jun 2019", 3)
C(s, "equation", "Write two equations to show how chlorine radicals catalyse the decomposition of ozone.",
  "Cl• + O_3 → ClO• + O_2<br>ClO• + O_3 → 2O_2 + Cl•<br>Overall 2O_3 → 3O_2",
  ["<b>Cl• + O_3 → ClO• + O_2</b>", "<b>ClO• + O_3 → 2O_2 + Cl•</b>"],
  "These equations are in the spec, yet many did not score both marks (examiners 2019). Penalise missing dots once.",
  "MS 7404/2 Jun 2019 Q09.2; ER Jun 2019", 3)
C(s, "explain", "Explain why chlorine atoms act as a catalyst in ozone depletion.",
  "The Cl• used in the first step is regenerated in the second step, so it is not used up and one Cl• can destroy a very large number of O_3 molecules.",
  ["Cl• is <b>regenerated</b>", "<b>one Cl•</b> destroys <b>many O_3</b>"],
  "It is chlorine atoms (radicals), not chlorine molecules, that catalyse the decomposition (MCQ distractor, Nov 2020 Q10).",
  "MS 7404/2 Nov 2020 Q10; MS Nov 2021 Q04.3", 2)
C(s, "recall", "Why is the ozone layer beneficial?",
  "Ozone absorbs harmful ultraviolet radiation, protecting living things from it (e.g. skin cancer).",
  ["<b>absorbs (harmful) UV</b>"],
  "Other wavelengths/types of light are ignored.", "MS 7404/2 Nov 2021 Q04.4; MS Jun 2023 Q12", 2)
C(s, "recall", "How did research on ozone depletion lead to action, and what replaced CFCs?",
  "Results from different research groups gave evidence that CFCs deplete ozone, which led to legislation (Montreal Protocol) banning CFCs as solvents and refrigerants. Chemists developed chlorine-free alternatives such as HFCs.",
  ["research evidence led to <b>legislation banning CFCs</b>", "<b>chlorine-free</b> alternatives (e.g. <b>HFCs</b>)"],
  "", "Spec 3.3.3.3", 2)
C(s, "explain", "Suggest one reason why there was a delay between scientists' warnings about CFCs and the ban on their use.",
  "Any one: lack of evidence that ozone was being depleted; no alternatives to CFCs; commercial interest in continuing to use CFCs; hard to get international agreement.",
  ["<b>lack of evidence</b> / <b>no alternatives</b> / <b>commercial interest</b> / <b>international agreement</b>"],
  "", "MS 7404/2 Nov 2021 Q04.5", 1)
