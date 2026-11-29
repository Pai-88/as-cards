from common import C

# ---------------- 3.3.5.1 Alcohol production ----------------
s = "3.3.5.1"
C(s, "recall", "Give the equation and conditions for the industrial hydration of ethene.",
  "CH_2=CH_2(g) + H_2O(g) <=> CH_3CH_2OH(g)<br>Steam, phosphoric acid (H_3PO_4) catalyst, about 300 °C and 6 to 7 MPa (60 to 70 atm).",
  ["<b>steam</b>", "<b>H_3PO_4</b> (acid) <b>catalyst</b>", "<b>high temperature and pressure</b> (about 300 °C, 6 to 7 MPa)"],
  "", "Spec 3.3.5.1", 3)
C(s, "mechanism", "Outline the mechanism for the acid-catalysed hydration of ethene to ethanol.",
  "1: arrow from the C=C to H^+ (from H_3O^+ or the acid) gives the carbocation CH_3CH_2^+.<br>2: arrow from a lone pair on the O of H_2O to the C^+, giving CH_3CH_2OH_2^+.<br>3: arrow from an O-H bond to the O; H^+ is lost and the catalyst is regenerated.",
  ["arrow from <b>C=C to H^+</b>", "<b>carbocation</b>", "<b>lone pair on O of H_2O</b> to C^+", "<b>loss of H^+</b> (O-H bond to O)"],
  "Same pattern as electrophilic addition of H_2SO_4; the acid is regenerated so it is a catalyst.",
  "Spec 3.3.5.1", 2)
C(s, "recall", "Give the equation and conditions for making ethanol by fermentation.",
  "C_6H_12O_6(aq) → 2C_2H_5OH(aq) + 2CO_2(g)<br>Yeast (enzymes), aqueous, 30 to 40 °C (about 35 °C), anaerobic (absence of air/oxygen).",
  ["<b>C_6H_12O_6 → 2C_2H_5OH + 2CO_2</b>", "<b>yeast</b>, <b>30 to 40 °C</b>", "<b>anaerobic</b>"],
  "", "Spec 3.3.5.1; MS Jun 2022 Q07.1", 3)
C(s, "explain", "Justify the conditions used for fermentation.",
  "Temperature about 35 °C is a compromise: high enough for a reasonable rate, but not so high that the yeast enzymes are denatured. Air is excluded so the yeast respires anaerobically to give ethanol, and the ethanol is not oxidised to ethanoic acid.",
  ["<b>compromise</b>: fast enough but <b>enzymes not denatured</b>", "<b>anaerobic</b>: stops ethanol being <b>oxidised</b> (to ethanoic acid)"],
  "", "Spec 3.3.5.1", 2)
C(s, "recall", "How is ethanol separated from the fermentation mixture?",
  "Fractional distillation.",
  ["<b>fractional distillation</b>"],
  "", "Spec 3.3.5.1; MS Nov 2020 Q18", 2)
C(s, "definition", "What is a biofuel? Give an example.",
  "A fuel produced from biomass (plant material, a renewable source), e.g. bioethanol made by fermenting sugar from crops.",
  ["fuel made from <b>biomass / plants</b> (renewable)", "e.g. <b>bioethanol</b>"],
  "", "Spec 3.3.5.1", 2)
C(s, "definition", "Define the term <i>carbon-neutral</i>.",
  "An activity that has no net (overall) emissions of carbon dioxide to the atmosphere.",
  ["<b>no net emissions</b> of <b>carbon dioxide</b> to the <b>atmosphere</b>"],
  "Examiners (2023): many wrote 'carbon' instead of carbon dioxide and few mentioned the atmosphere.",
  "MS 7404/2 Jun 2023 Q02.7; ER Jun 2023", 3)
C(s, "equation", "Use equations to show why bioethanol is described as carbon-neutral.",
  "Photosynthesis: 6CO_2 + 6H_2O → C_6H_12O_6 + 6O_2<br>Fermentation: C_6H_12O_6 → 2C_2H_5OH + 2CO_2<br>Combustion: 2C_2H_5OH + 6O_2 → 4CO_2 + 6H_2O<br>6 CO_2 taken in = 2 + 4 = 6 CO_2 given out.",
  ["<b>photosynthesis</b> equation", "<b>fermentation</b> equation", "<b>combustion</b> equation", "<b>6 CO_2 absorbed = 6 CO_2 released</b>"],
  "Examiners (2022 Q7.1): few could give all three equations; the question was not answered well.",
  "MS 7404/2 Jun 2022 Q07.1; ER Jun 2022", 3)
C(s, "explain", "Give reasons why bioethanol is not truly carbon-neutral.",
  "Fossil fuels are burned (releasing CO_2) to power farm machinery, make fertilisers, transport the crops and ethanol, and supply energy for fractional distillation.",
  ["CO_2 from <b>transport</b> / <b>farm machinery</b>", "<b>fertiliser</b> manufacture / <b>distillation</b> energy"],
  "", "MS 7404/2 Jun 2022 Q07.2", 2)
C(s, "explain", "Give environmental and ethical issues of using crops to make biofuels.",
  "Land used for fuel crops instead of food crops (food shortages, higher food prices); deforestation and loss of habitats to clear land; fertiliser run-off.",
  ["<b>land for fuel instead of food</b>", "<b>deforestation</b> / habitat loss"],
  "", "Spec 3.3.5.1", 1)
C(s, "explain", "Compare hydration of ethene with fermentation as ways of making ethanol.",
  "Hydration: fast, continuous, pure product, 100% atom economy, but uses non-renewable ethene from crude oil and high energy (temperature, pressure).<br>Fermentation: renewable sugar, low temperature, but slow, batch process, impure product needing fractional distillation, atom economy 51.1%.",
  ["hydration: <b>fast, pure, continuous</b> but <b>non-renewable</b>", "fermentation: <b>renewable</b> but <b>slow, batch, impure</b>"],
  "", "Spec 3.3.5.1", 2)
C(s, "calculation", "Calculate the percentage atom economy for making ethanol by fermentation of glucose (M_{r} glucose 180.0, ethanol 46.0).",
  "C_6H_12O_6 → 2C_2H_5OH + 2CO_2<br>Atom economy = (2 × 46.0) / 180.0 × 100 = 51.1%",
  ["<b>2 × 46.0</b> / <b>180.0</b> × 100", "<b>51.1%</b>"],
  "Use the mass of the desired product from the balanced equation (2 mol ethanol), not 1 mol.",
  "Spec 3.3.5.1 (own numbers)", 2)

# ---------------- 3.3.5.2 Oxidation ----------------
s = "3.3.5.2"
C(s, "definition", "How are alcohols classified as primary, secondary or tertiary? Give an example of each.",
  "By the number of carbon atoms bonded to the C carrying the OH: primary 1 (propan-1-ol), secondary 2 (propan-2-ol), tertiary 3 (2-methylpropan-2-ol).",
  ["number of <b>C atoms attached to the C-OH carbon</b>", "examples of <b>1°, 2°, 3°</b>"],
  "", "Spec 3.3.5.2", 3, "propan2ol")
C(s, "recall", "Name the oxidising agent used to oxidise alcohols and its colour change.",
  "Acidified potassium dichromate(VI), K_2Cr_2O_7 with H_2SO_4. Orange (Cr_2O_7^{2-}) to green (Cr^{3+}).",
  ["<b>acidified potassium dichromate(VI)</b>", "<b>orange to green</b>"],
  "Penalised: 'dichromate' alone, 'dichromate(IV)', wrong formula, no acid. 'Yellow' or 'red' for dichromate are ignored.",
  "MS 7404/2 Jun 2019 Q01.2; MS Nov 2020 Q07.2", 3)
C(s, "explain", "How do the conditions decide whether a primary alcohol is oxidised to an aldehyde or to a carboxylic acid?",
  "Aldehyde: heat with acidified dichromate and distil off the aldehyde as soon as it forms (use excess alcohol), so it is not oxidised further.<br>Carboxylic acid: heat under reflux with excess acidified dichromate so the aldehyde stays in the flask and is fully oxidised.",
  ["aldehyde: <b>distil</b> off <b>as it forms</b>", "acid: <b>reflux</b> with <b>excess oxidising agent</b>"],
  "The aldehyde can be distilled off because it has the lowest boiling point (no hydrogen bonding between its molecules).",
  "MS 7404/2 Nov 2020 Q07.2; Spec 3.3.5.2", 3)
C(s, "equation", "Write equations using [O] for the oxidation of ethanol to (a) ethanal and (b) ethanoic acid.",
  "(a) CH_3CH_2OH + [O] → CH_3CHO + H_2O<br>(b) CH_3CH_2OH + 2[O] → CH_3COOH + H_2O",
  ["<b>CH_3CH_2OH + [O] → CH_3CHO + H_2O</b>", "<b>CH_3CH_2OH + 2[O] → CH_3COOH + H_2O</b>"],
  "Ethanal is CH_3CHO, not CH_3COH (not credited).", "Spec 3.3.5.2; MS Jun 2019 general instructions 3.12", 3)
C(s, "equation", "Write an equation using [O] for the oxidation of propan-2-ol and name the product.",
  "CH_3CH(OH)CH_3 + [O] → CH_3COCH_3 + H_2O; product propanone (a ketone).",
  ["<b>CH_3CH(OH)CH_3 + [O] → CH_3COCH_3 + H_2O</b>", "<b>propanone</b>"],
  "", "Spec 3.3.5.2; MS Jun 2023 Q22", 3, "propanone")
C(s, "explain", "Why are tertiary alcohols not oxidised by acidified potassium dichromate(VI)?",
  "The C bearing the OH has no H atom attached, so a C=O cannot form without breaking a C-C bond. The dichromate stays orange.",
  ["<b>no H on the C bonded to OH</b>", "stays <b>orange</b>"],
  "", "Spec 3.3.5.2", 3, "mepropan2ol")
C(s, "recall", "Which alcohol is oxidised to butanone?",
  "Butan-2-ol, CH_3CH(OH)CH_2CH_3 (a secondary alcohol with the OH on C2).",
  ["<b>butan-2-ol</b>"],
  "Examiners (2022 Q15, 2019 Q18): students struggled to match ketones to alcohols; draw the structures.",
  "ER 7404/2 Jun 2022 Q15; ER Jun 2019 Q18", 2)
C(s, "test", "Describe how Tollens' reagent distinguishes an aldehyde from a ketone.",
  "Warm each with Tollens' reagent (ammoniacal silver nitrate) in a water bath. Aldehyde: silver mirror (or black precipitate). Ketone: no visible change (stays colourless).",
  ["<b>Tollens'</b> (ammoniacal silver nitrate), <b>warm</b>", "aldehyde: <b>silver mirror</b>", "ketone: <b>no visible change</b>"],
  "As a reagent, AgNO_3 alone, [Ag(NH_3)_2]^+ alone or 'the silver mirror test' are not credited (but later marks can score). 'Tolling's' is not credited.",
  "MS 7404/2 Jun 2019 Q01.2; MS Jun 2023 Q01.1", 3)
C(s, "test", "Describe how Fehling's solution distinguishes an aldehyde from a ketone.",
  "Warm with Fehling's solution. Aldehyde: blue solution gives a red (brick-red/orange) precipitate. Ketone: no visible change, stays blue.",
  ["<b>Fehling's</b>, <b>warm</b>", "aldehyde: <b>red precipitate</b>", "ketone: <b>stays blue</b>"],
  "Examiners (2019): many described only a colour change and missed the word precipitate.",
  "MS 7404/2 Jun 2019 Q01.2; ER Jun 2019", 3)
C(s, "test", "Why can acidified potassium dichromate(VI) NOT be used to tell an aldehyde from a secondary alcohol?",
  "Both are oxidised, so both turn the dichromate from orange to green. Use Tollens' or Fehling's instead: only the aldehyde reacts.",
  ["<b>both</b> turn <b>orange to green</b>", "use <b>Tollens' / Fehling's</b>"],
  "Common incorrect answer in 2023 Q01.1 and 2018/2022 planning questions.",
  "ER 7404/2 Jun 2023 Q01.1; ER Jun 2022 Q2; ER Jun 2018 Q7.1", 3)
C(s, "definition", "What is meant by heating under reflux, and why is it used?",
  "Heating with a vertical condenser so vapours condense and drip back into the flask. The mixture can be boiled for a long time without losing volatile reactants or products, so the reaction goes to completion.",
  ["<b>vertical condenser</b>: vapour <b>condenses and returns</b> to the flask", "no loss of <b>volatile</b> substances; reaction <b>goes to completion</b>"],
  "", "Spec 3.3.5.2; MS Nov 2020 Q07.2", 3)
C(s, "calculation", "3CH_3CH_2CH_2OH + Cr_2O_7^{2-} + 8H^+ → 3CH_3CH_2CHO + 2Cr^{3+} + 7H_2O. Calculate the volume of 0.50 mol dm^{-3} K_2Cr_2O_7 needed to oxidise 4.5 g of propan-1-ol (M_{r} 60.0).",
  "n(propan-1-ol) = 4.5 / 60.0 = 0.075 mol<br>n(Cr_2O_7^{2-}) = 0.075 / 3 = 0.025 mol<br>V = 0.025 / 0.50 = 0.050 dm^{3} = 50 cm^{3}",
  ["moles alcohol = <b>0.075</b>", "÷ 3 = <b>0.025</b> mol dichromate", "<b>50 cm^{3}</b>"],
  "Use the 3:1 ratio from the equation; give the volume in the units asked (examiners 2019: watch rounding such as 66.666... to 67).",
  "MS 7404/2 Jun 2019 Q08.1 (own numbers)", 2)

# ---------------- 3.3.5.3 Dehydration and RP5 ----------------
s = "3.3.5.3"
C(s, "recall", "Give the reagent and conditions for the dehydration of an alcohol to an alkene.",
  "Concentrated sulfuric acid or concentrated phosphoric acid, hot (about 150 to 200 °C). (Alternatively pass the vapour over hot Al_2O_3.)",
  ["<b>conc H_2SO_4</b> or <b>conc H_3PO_4</b>", "<b>hot</b> (150 to 200 °C)"],
  "The name or formula of the acid must be correct; 'conc' can be given with the condition.",
  "MS 7404/2 Nov 2020 Q04.2", 3)
C(s, "mechanism", "Name and outline the mechanism for the acid-catalysed dehydration of propan-2-ol to propene.",
  "Elimination.<br>M2: arrow from a lone pair on the O of OH to H^+, giving the protonated intermediate with -OH_2^+.<br>M3: arrow from the C-O bond to the O (loss of H_2O), giving a carbocation.<br>M4: arrow from a C-H bond on an adjacent carbon to the C-C bond (loss of H^+), forming C=C.",
  ["M1 <b>elimination</b>", "M2 <b>lone pair on O to H^+</b>, intermediate with <b>+ on OH_2</b>", "M3 arrow from <b>C-O bond to O</b>", "M4 arrow from <b>adjacent C-H bond to C-C</b>"],
  "'Dehydration' alone is ignored as the mechanism name (MS 2023); M3 and M4 may be shown as one step. In 2023, under a quarter scored full marks.",
  "MS 7404/2 Jun 2023 Q07.2; MS Nov 2021 Q07.2; MS Nov 2020 Q04.2; MS Jun 2017 Q07.1; ER Jun 2023", 3)
C(s, "explain", "Why can 2,2-dimethylpropan-1-ol, (CH_3)_3CCH_2OH, be oxidised but not dehydrated?",
  "It is a primary alcohol (H atoms on the C-OH carbon), so it can be oxidised. Dehydration needs an H on a carbon next to the C-OH, but the adjacent C has no H atoms.",
  ["oxidation: <b>H on the C-OH carbon</b>", "dehydration needs <b>H on an adjacent C</b>; here there is <b>none</b>"],
  "Examiners (2017 Q17): students missed the need for an H on the carbon next to the C-OH.",
  "ER 7404/2 Jun 2017 Q17", 2)
C(s, "recall", "Name the alkenes formed when butan-2-ol is dehydrated.",
  "But-1-ene, E-but-2-ene and Z-but-2-ene.",
  ["<b>but-1-ene</b>", "<b>E-</b> and <b>Z-but-2-ene</b>"],
  "", "Spec 3.3.5.3", 2)
C(s, "explain", "Why is the dehydration of ethanol important for making polymers?",
  "Ethanol from fermentation (renewable) can be dehydrated to ethene, which is polymerised to poly(ethene). This makes polymers without using monomers from crude oil.",
  ["ethene from <b>ethanol</b> (fermentation)", "polymers <b>without crude oil</b>"],
  "", "Spec 3.3.5.3", 2)
C(s, "explain", "In an acid-catalysed dehydration, more product forms via a tertiary carbocation than via a secondary carbocation. Explain why.",
  "The tertiary carbocation is more stable than the secondary one because it has more alkyl groups releasing electrons towards the C^+ (inductive effect).",
  ["<b>more stable</b> carbocation", "<b>secondary to tertiary</b> / more <b>alkyl groups</b> (inductive effect)"],
  "Penalised: saying the product is more stable. Examiners (2017): answers were often unclear about which carbocation was meant.",
  "MS 7404/2 Jun 2017 Q07.3; ER Jun 2017", 1)
C(s, "practical", "RP5: Describe the set-up for distilling a product (e.g. cyclohexene) out of a reaction mixture.",
  "Round-bottomed flask with anti-bumping granules, heated (electric heater/water bath); still head with thermometer, bulb level with the side arm; condenser sloping downwards with water in at the lower end and out at the top; receiver (cooled) at the end, open to the air.",
  ["flask + <b>still head</b> with <b>condenser attached to the side</b>", "<b>water in at the bottom</b> of the condenser", "thermometer bulb at the <b>side arm</b>; system <b>sealed at joints but open at the collection end</b>"],
  "Examiners (2019): many drew reflux instead (a vertical condenser scores 0 for the apparatus). Draw in cross-section: no lines across the condenser tube or at joints.",
  "MS 7404/2 Jun 2019 Q08.2; ER Jun 2019", 3)
C(s, "practical", "RP5: Why should water enter the condenser at the bottom?",
  "So the condenser jacket fills completely with water; the condenser stays cooler and more vapour condenses.",
  ["condenser <b>fills with water</b>", "stays <b>cooler</b> / <b>more vapour condenses</b>"],
  "Examiners (2023 Q7.1): many were confused about what a condenser does.",
  "MS 7404/2 Jun 2023 Q07.1; MS Nov 2021 Q03.1; ER Jun 2023", 3)
C(s, "practical", "RP5: Why are anti-bumping granules added to the distillation flask?",
  "They make smaller bubbles so the mixture boils smoothly; this stops large bubbles and the mixture bumping or jumping into the condenser.",
  ["<b>smaller bubbles</b> / smooth boiling", "prevents <b>large bubbles</b> / mixture <b>jumping into the condenser</b>"],
  "", "MS 7404/2 Nov 2021 Q03.1", 2)
C(s, "practical", "RP5: Why should the top of the still head be closed with a thermometer rather than left open?",
  "A closed system stops vapour escaping. The thermometer measures the vapour temperature so only the product is collected, in the right boiling range, and other components are not distilled over.",
  ["closed to <b>stop gases/vapour escaping</b>", "thermometer to collect <b>only the product</b> at its <b>boiling range</b>"],
  "", "MS 7404/2 Nov 2021 Q03.1", 2)
C(s, "practical", "RP5: How is a distillate (e.g. impure cyclohexene) purified in a separating funnel?",
  "Shake with sodium carbonate (or hydrogencarbonate) solution to remove acid, releasing the pressure (CO_2) often; let the layers separate and run off the aqueous layer; wash with water. Transfer the organic layer, dry with anhydrous CaCl_2 or MgSO_4 until clear, then decant/filter and redistil, collecting at the boiling point.",
  ["wash with <b>Na_2CO_3/NaHCO_3(aq)</b> to <b>remove acid</b>, <b>release pressure</b>", "<b>separate layers</b>, keep organic layer", "<b>dry</b> (anhydrous CaCl_2/MgSO_4) and <b>redistil</b>"],
  "", "Spec 3.3.5.3 (RP5)", 2)
C(s, "practical", "RP5: The organic product looks cloudy after separation. What does this show and what should be done?",
  "It contains water. Add an anhydrous drying agent (e.g. anhydrous calcium chloride or magnesium sulfate), swirl until the liquid is clear, then decant or filter.",
  ["cloudy = <b>water present</b>", "add <b>anhydrous drying agent</b> until <b>clear</b>"],
  "", "Spec 3.3.5.3 (RP5)", 2)
C(s, "practical", "Why should an electric heater or water bath be used rather than a Bunsen burner when distilling organic liquids?",
  "Organic liquids and vapours are flammable; a naked flame could ignite them. Electric heating is also easier to control.",
  ["organic vapours are <b>flammable</b>", "<b>no naked flame</b>"],
  "", "Spec 3.3.5.3 (RP5)", 2)
C(s, "explain", "Cyclohexene (b.p. 83 °C) is distilled from a mixture with cyclohexanol (b.p. 161 °C) and phosphoric acid. Explain why it distils first.",
  "Cyclohexene has only van der Waals forces between its molecules. Cyclohexanol and phosphoric acid both have hydrogen bonds between molecules, which are stronger. Cyclohexene has the weakest intermolecular forces, so the lowest boiling point, and boils off first.",
  ["cyclohexene: <b>van der Waals only</b>", "cyclohexanol / H_3PO_4: <b>hydrogen bonds between molecules</b>", "weakest forces so <b>lowest b.p.</b>, <b>distils first</b>"],
  "Covalent bonds are not broken on boiling; forces must be described as BETWEEN molecules (examiners 2017 Q7.5).",
  "MS 7404/2 Jun 2017 Q07.5; ER Jun 2017", 2)
C(s, "calculation", "12.0 cm^{3} of cyclohexanol (density 0.96 g cm^{-3}, M_{r} 100.0) is dehydrated, giving 6.15 g of cyclohexene (M_{r} 82.0). Calculate the percentage yield.",
  "Mass cyclohexanol = 12.0 × 0.96 = 11.52 g<br>n = 11.52 / 100.0 = 0.1152 mol<br>Theoretical mass of cyclohexene = 0.1152 × 82.0 = 9.45 g<br>% yield = 6.15 / 9.45 × 100 = 65.1%",
  ["mass = <b>volume × density</b> = 11.52 g", "moles <b>0.1152</b>, expected mass <b>9.45 g</b>", "% yield = <b>65.1%</b>"],
  "Yield is NOT mass of product / mass of reactant (examiners 2023). Convert volume to mass with density first.",
  "MS 7404/2 Jun 2023 Q07.3 (own numbers); ER Jun 2023", 3)
C(s, "explain", "Give reasons why the yield in an organic preparation is less than 100%.",
  "Incomplete reaction (or reversible); side reactions giving other products; product lost during transfer, separation and distillation (some left in the apparatus).",
  ["<b>incomplete reaction</b> / <b>side reactions</b>", "<b>losses</b> on transfer / purification"],
  "", "Spec 3.3.5.3 (RP5)", 2)
