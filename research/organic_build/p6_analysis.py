from common import C

# ---------------- 3.3.6.1 Functional group tests (RP6) ----------------
s = "3.3.6.1"
C(s, "test", "RP6: Give the test and positive result for a carboxylic acid.",
  "Add sodium carbonate or sodium hydrogencarbonate (solid or solution): effervescence (fizzing); the gas turns limewater cloudy. (Universal indicator also turns red/orange, pH below 7.)",
  ["<b>Na_2CO_3 / NaHCO_3</b> (or Mg)", "<b>effervescence / bubbles / fizzing</b>"],
  "'Carbon dioxide is given off' is not an observation; say effervescence. Alcohols and ketones give no visible change.",
  "MS 7404/2 Jun 2019 Q01.1; MS Jun 2019 general instructions 3.11", 3)
C(s, "test", "RP6: Give the test and results for primary/secondary alcohols compared with tertiary alcohols.",
  "Warm with acidified potassium dichromate(VI) in a water bath. Primary and secondary alcohols (and aldehydes): orange to green. Tertiary alcohol: stays orange.",
  ["<b>acidified K_2Cr_2O_7</b>, <b>warm</b>", "1°/2°: <b>orange to green</b>", "3°: <b>stays orange</b>"],
  "No acid, or 'dichromate(IV)', loses the reagent mark (later marks can still score).",
  "MS 7404/2 Jun 2019 Q01.2; MS Jun 2022 Q02", 3)
C(s, "test", "RP6: Give the test and result for an aldehyde.",
  "Warm with Tollens' reagent in a water bath: silver mirror. Or warm with Fehling's solution: blue to red precipitate.",
  ["<b>Tollens'</b>: <b>silver mirror</b>", "<b>Fehling's</b>: <b>red precipitate</b>"],
  "Wrong observations listed by AQA: 'silver precipitate' with Tollens' is allowed, but 'green precipitate' with dichromate is not.",
  "MS 7404/2 Jun 2019 Q01.2; MS Jun 2018 Q7.1", 3)
C(s, "test", "RP6: Give the test and result for an alkene.",
  "Shake with bromine water: orange to colourless.",
  ["<b>bromine water</b>", "<b>orange to colourless</b>"],
  "Alternative credited: acidified KMnO_4, purple to colourless.", "MS 7404/2 Jun 2023 Q01.2", 3)
C(s, "test", "Give a chemical test to distinguish butanone from butanoic acid.",
  "Add sodium carbonate solution. Butanoic acid: effervescence. Butanone: no visible change.",
  ["<b>Na_2CO_3</b> (or NaHCO_3 / Mg)", "acid: <b>effervescence</b>", "ketone: <b>no visible change</b>"],
  "Examiners (2019): some mistook a skeletal ketone for an aldehyde and used Tollens'; test for the ACID instead.",
  "MS 7404/2 Jun 2019 Q01.1; ER Jun 2019", 2)
C(s, "test", "Give a chemical test to distinguish cyclohexane from cyclohexene.",
  "Bromine water: cyclohexene decolourises it (orange to colourless); cyclohexane stays orange.",
  ["<b>bromine water</b>", "cyclohexene: <b>colourless</b>; cyclohexane: <b>stays orange</b>"],
  "", "MS 7404/2 Jun 2023 Q01.2; ER Jun 2023", 2)
C(s, "practical", "Plan how to identify propanal, propanone, propan-1-ol and propanoic acid using test-tube reactions.",
  "Test all four each time. 1: Na_2CO_3(aq): only propanoic acid fizzes. 2: warm with Tollens': only propanal gives a silver mirror. 3: warm the remaining two with acidified K_2Cr_2O_7: propan-1-ol turns orange to green; propanone stays orange.",
  ["<b>carbonate</b>: acid <b>effervescence</b>", "<b>Tollens'</b>: aldehyde <b>silver mirror</b>", "<b>dichromate</b> (after Tollens'): alcohol <b>orange to green</b>, ketone no change"],
  "Do the aldehyde test before dichromate, because the aldehyde also turns dichromate green. Start each test with all compounds (examiners 2018).",
  "MS 7404/2 Jun 2018 Q7.1; MS Jun 2022 Q02; ER Jun 2018, Jun 2022", 3)
C(s, "recall", "What wording do examiners accept for a test where nothing happens, and what is not accepted?",
  "Accept 'no visible change' or 'stays orange/blue/colourless'. 'No observation' and 'nothing happens' gain no credit.",
  ["<b>no visible change</b> / stays (colour)"],
  "Also describe what is SEEN: 'effervescence', 'white precipitate', not 'CO_2 is given off'.",
  "MS 7404/2 Jun 2019 general instructions 3.11", 2)
C(s, "recall", "Why does 'CN^- ions' or '[Ag(NH_3)_2]^+' not score as a reagent?",
  "A reagent must be something you can take out of a bottle: potassium cyanide (KCN), Tollens' reagent (ammoniacal silver nitrate), sodium hydroxide (not OH^-).",
  ["give the <b>complete reagent</b> (e.g. <b>KCN</b>, <b>Tollens' reagent</b>, <b>NaOH</b>)"],
  "", "MS 7404/2 Jun 2019 general instructions 3.11", 2)
C(s, "practical", "Why are tests with Tollens' reagent and acidified dichromate warmed in a water bath rather than over a flame?",
  "Organic compounds are flammable, and a water bath gives gentle, controlled heating at a steady temperature.",
  ["<b>flammable</b>: no naked flame", "<b>gentle / controlled</b> heating"],
  "", "Spec 3.3.6.1 (RP6)", 1)
C(s, "practical", "Two of four unknown compounds are carboxylic acids with the same M_{r}. How could they be told apart?",
  "Chemical tests and M_{r} cannot separate them. Record their IR spectra and compare the fingerprint regions (below 1500 cm^{-1}) with spectra of known compounds in a database; look for an exact match.",
  ["<b>IR spectroscopy</b>", "<b>fingerprint region</b>", "<b>exact match</b> to known spectra / database"],
  "Examiners (2022 Q2): students mixed up IR and mass spectrometry, or tried to use M_{r} when the acids had the same M_{r}.",
  "MS 7404/2 Jun 2022 Q02; ER Jun 2022", 2)

# ---------------- 3.3.6.2 Mass spectrometry ----------------
s = "3.3.6.2"
C(s, "recall", "How does high-resolution mass spectrometry find a molecular formula?",
  "It measures the m/z of the molecular ion to 4 decimal places. Calculate precise M_{r} values of possible formulae from precise atomic masses (^{1}H 1.0078, ^{12}C 12.0000, ^{14}N 14.0031, ^{16}O 15.9949) and pick the one that matches.",
  ["<b>precise m/z</b> of molecular ion (4 d.p.)", "compare with <b>precise M_{r}</b> from <b>precise atomic masses</b>"],
  "", "Spec 3.3.6.2", 3)
C(s, "calculation", "A compound has a molecular ion at m/z 44.0261. Is it C_3H_8, CO_2 or C_2H_4O? (^{1}H 1.0078, ^{12}C 12.0000, ^{16}O 15.9949)",
  "C_3H_8 = 3(12.0000) + 8(1.0078) = 44.0624<br>CO_2 = 12.0000 + 2(15.9949) = 43.9898<br>C_2H_4O = 2(12.0000) + 4(1.0078) + 15.9949 = 44.0261<br>Answer: C_2H_4O.",
  ["precise M_{r} of each: <b>44.0624</b>, <b>43.9898</b>, <b>44.0261</b>", "<b>C_2H_4O</b>"],
  "Show the working for each candidate; give values to 4 d.p.", "Spec 3.3.6.2 (own numbers); MS Jun 2023 Q01.3", 3)
C(s, "calculation", "A ketone gives a molecular ion at m/z 58.0417. Show that it is C_3H_6O and not C_4H_10.",
  "C_3H_6O = 3(12.0000) + 6(1.0078) + 15.9949 = 58.0417 (matches)<br>C_4H_10 = 4(12.0000) + 10(1.0078) = 58.0780",
  ["<b>C_3H_6O = 58.0417</b>", "<b>C_4H_10 = 58.0780</b>, so it is C_3H_6O"],
  "", "Spec 3.3.6.2 (own numbers)", 2)
C(s, "calculation", "Which of CO, N_2 and C_2H_4 has a precise M_{r} of 28.0312? (^{14}N 14.0031)",
  "CO = 27.9949; N_2 = 28.0062; C_2H_4 = 24.0000 + 4.0312 = 28.0312. Answer: C_2H_4.",
  ["<b>C_2H_4</b> (28.0312)"],
  "Examiners (2017 Q20): spot the odd one out quickly; a molecule with no O or N stands apart from the others.",
  "ER 7404/2 Jun 2017 Q20 (own numbers)", 2)
C(s, "calculation", "Calculate the precise M_{r} of benzene, C_6H_6, to 4 decimal places (^{1}H 1.0078, ^{12}C 12.0000).",
  "6(12.0000) + 6(1.0078) = 72.0000 + 6.0468 = 78.0468",
  ["<b>78.0468</b> (4 d.p.)"],
  "Mark schemes penalise not giving answers to 4 d.p. (once).", "MS 7404/2 Jun 2023 Q01.3 (own numbers)", 2)
C(s, "recall", "In the mass spectrum of a chloroalkane with one Cl atom, why are there two molecular ion peaks 2 units apart, and what is their height ratio?",
  "Chlorine has two isotopes, ^{35}Cl and ^{37}Cl, in about a 3:1 ratio, so there are M and M+2 peaks with heights 3:1.",
  ["isotopes <b>^{35}Cl and ^{37}Cl</b>", "<b>M : M+2 = 3 : 1</b>"],
  "Examiners (2018 Q6.2): calculating M_{r} for molecules with different isotopes was a challenge; 62% scored 0 or did not attempt.",
  "MS 7404/2 Jun 2018 Q6.2; ER Jun 2018", 1)

# ---------------- 3.3.6.3 Infrared spectroscopy ----------------
s = "3.3.6.3"
C(s, "explain", "Explain why a molecule absorbs infrared radiation.",
  "Bonds vibrate (stretch and bend). A bond absorbs IR radiation at the frequency that matches its vibration, so each type of bond absorbs at a characteristic wavenumber.",
  ["<b>bonds vibrate</b>", "absorb IR at the <b>frequency of the bond vibration</b> / characteristic <b>wavenumber</b>"],
  "Examiners (2023 Q02.5): few described absorption at the frequency of the bond vibration.",
  "MS 7404/2 Jun 2023 Q02.5; ER Jun 2023", 3)
C(s, "data", "Give the Data Sheet IR wavenumber ranges for O-H (alcohols), O-H (acids), C=O and C=C.",
  "O-H alcohols 3230 to 3550 cm^{-1} (broad)<br>O-H acids 2500 to 3000 cm^{-1} (very broad)<br>C=O 1680 to 1750 cm^{-1}<br>C=C 1620 to 1680 cm^{-1}",
  ["O-H alcohol <b>3230 to 3550</b>", "O-H acid <b>2500 to 3000</b>", "C=O <b>1680 to 1750</b>", "C=C <b>1620 to 1680</b>"],
  "Always quote the bond AND its wavenumber range when using a spectrum.", "AQA Data Sheet; MS 7404/2 Jun 2018 Q6.5", 3)
C(s, "data", "Give the Data Sheet IR ranges for C-H, N-H (amines), C≡N and C-O.",
  "C-H 2850 to 3300; N-H 3300 to 3500; C≡N 2220 to 2260; C-O 1000 to 1300 (all cm^{-1}).",
  ["C-H <b>2850 to 3300</b>", "N-H <b>3300 to 3500</b>", "C≡N <b>2220 to 2260</b>", "C-O <b>1000 to 1300</b>"],
  "Almost every organic compound has C-H absorptions, so C-H peaks rarely identify anything.", "AQA Data Sheet", 2)
C(s, "data", "An IR spectrum has a very broad absorption from 2500 to 3000 cm^{-1} and a strong peak at 1710 cm^{-1}. Identify the functional group.",
  "Carboxylic acid: O-H (acid) 2500 to 3000 plus C=O 1680 to 1750.",
  ["<b>O-H acid</b> 2500 to 3000", "<b>C=O</b> 1680 to 1750: <b>carboxylic acid</b>"],
  "", "AQA Data Sheet", 3)
C(s, "data", "An IR spectrum shows a broad peak centred on 3400 cm^{-1} and a strong peak at 1715 cm^{-1}. A student says it is a carboxylic acid. Explain why this is wrong.",
  "The O-H at 3400 cm^{-1} is in the alcohol range (3230 to 3550), not the acid range (2500 to 3000). With C=O at 1715 it is a molecule with an alcohol O-H and a C=O (e.g. a hydroxyketone), not an acid.",
  ["3400 is <b>alcohol O-H</b> (3230 to 3550), <b>not acid O-H</b> (2500 to 3000)", "plus <b>C=O</b> 1680 to 1750"],
  "Examiners (2017, 2019 and 2023): many students mistake an alcohol O-H for an acid O-H. Check the wavenumber.",
  "MS 7404/2 Jun 2019 Q23; ER Jun 2017 Q12, Jun 2019 Q23, Jun 2023 Q14", 3)
C(s, "data", "An IR spectrum has a strong absorption at 1715 cm^{-1} but nothing between 2500 and 3550 cm^{-1} except C-H peaks. What type of compound could it be?",
  "An aldehyde or ketone (C=O 1680 to 1750) with no O-H, so not an acid or alcohol.",
  ["<b>C=O</b> 1680 to 1750", "<b>no O-H</b>: aldehyde or <b>ketone</b>"],
  "Examiners (2017 Q12): many called this a carboxylic acid even though there was no acid O-H peak at all.",
  "ER 7404/2 Jun 2017 Q12", 3)
C(s, "data", "After heating 2-bromo-2-methylbutane with KOH, how could IR show that the product is an alkene, not an alcohol?",
  "Absorption at 1620 to 1680 cm^{-1} (C=C) and no broad absorption at 3230 to 3550 cm^{-1} (no alcohol O-H).",
  ["<b>C=C 1620 to 1680</b>", "or <b>no O-H 3230 to 3550</b>"],
  "Need the correct compound AND the bond with its wavenumber range.", "MS 7404/2 Jun 2018 Q6.5; ER Jun 2018", 2)
C(s, "data", "How could IR show that propan-1-ol has been oxidised to propanal, and that the product is impure?",
  "Propanal shows C=O at 1680 to 1750 cm^{-1}. If a broad O-H absorption (3230 to 3550 cm^{-1}) is still present, unreacted propan-1-ol is an impurity.",
  ["appearance of <b>C=O</b> 1680 to 1750", "remaining <b>O-H</b> 3230 to 3550 shows <b>alcohol impurity</b>"],
  "", "Spec 3.3.6.3", 2)
C(s, "definition", "What is the fingerprint region of an IR spectrum and how is it used?",
  "The region below about 1500 cm^{-1}; its pattern is unique to each compound. Comparing it with spectra of known compounds (database) identifies the compound or confirms its identity.",
  ["region <b>below 1500 cm^{-1}</b>", "<b>unique</b> to each compound; <b>compare with known spectra</b>"],
  "", "MS 7404/2 Nov 2020 Q13; MS Jun 2022 Q02", 3)
C(s, "explain", "Explain how carbon dioxide, methane and water vapour contribute to global warming.",
  "The Earth's surface emits infrared radiation. Bonds in CO_2, CH_4 and H_2O absorb this IR (the bonds vibrate) and re-emit energy, some back towards the Earth, so the lower atmosphere warms.",
  ["Earth emits <b>infrared</b>", "<b>bonds in CO_2/CH_4/H_2O absorb IR</b> (vibrate)", "energy <b>re-emitted</b>, atmosphere <b>warms</b>"],
  "Do not say CO_2 is a polar molecule (not allowed); its C=O bonds are polar and vibrate.",
  "Spec 3.3.6.3; MS 7404/2 Jun 2023 Q02.5", 2)
C(s, "explain", "Why are CFCs also greenhouse gases?",
  "They absorb infrared radiation, because their molecules have polar bonds (C-Cl, C-F) that vibrate.",
  ["<b>absorb infrared</b>", "<b>polar bonds</b>"],
  "", "MS 7404/2 Nov 2021 Q04.6", 1)
C(s, "data", "How would the IR spectrum of the product show that bromoethane has reacted with KCN?",
  "A sharp absorption at 2220 to 2260 cm^{-1} for C≡N appears in propanenitrile.",
  ["<b>C≡N 2220 to 2260</b>"],
  "", "AQA Data Sheet; Spec 3.3.6.3", 1)
