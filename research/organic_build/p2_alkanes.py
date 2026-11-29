from common import C

# ---------------- 3.3.2.1 Fractional distillation ----------------
s = "3.3.2.1"
C(s, "definition", "What is meant by the terms <i>saturated</i> and <i>hydrocarbon</i> in 'alkanes are saturated hydrocarbons'?",
  "Saturated: contains only single C-C bonds (no C=C). Hydrocarbon: a compound of hydrogen and carbon only.",
  ["saturated: <b>single bonds only</b>", "hydrocarbon: <b>hydrogen and carbon only</b>"],
  "Saying 'contains hydrogen and carbon' is not enough: it must be ONLY H and C.", "Spec 3.3.2.1", 2, "butane")
C(s, "recall", "What is petroleum (crude oil)?",
  "A mixture consisting mainly of alkane hydrocarbons, separated into fractions by fractional distillation.",
  ["<b>mixture</b> of mainly <b>alkanes</b>"],
  "", "Spec 3.3.2.1", 1)
C(s, "definition", "Define the term <i>fraction</i> in the context of fractional distillation of crude oil.",
  "A mixture of compounds (hydrocarbons) with similar boiling points.",
  ["<b>mixture</b> of compounds with <b>similar boiling points</b>"],
  "'Same boiling point' is ignored by the mark scheme, and each fraction is still a mixture (MS 2018 Q14, 2022 Q9). Examiners (2023) said students struggled to define it.",
  "MS 7404/2 Jun 2023 Q02.1; ER Jun 2023", 3)
C(s, "explain", "Describe how crude oil is separated by fractional distillation.",
  "Crude oil is heated until it is vaporised and passed into a column that is hot at the bottom and cooler at the top (temperature gradient). Vapours rise and condense at the level where the temperature falls below their boiling point; fractions are drawn off at different heights. Short-chain, low-boiling fractions leave near the top; the residue stays at the bottom.",
  ["crude oil <b>heated / vaporised</b>", "column has a <b>temperature gradient</b> (hot bottom, cool top)", "fractions <b>condense at different heights</b> according to <b>boiling point</b>"],
  "The residue (bottom) is the most viscous; examiners (2022 Q9) found students thought fuel oil was more viscous than the residue.",
  "MS 7404/2 Nov 2021 Q05.1; ER Jun 2022 Q9", 3)
C(s, "explain", "Explain why the boiling points of alkanes increase as chain length increases.",
  "Longer chains have more electrons and a larger surface area of contact, so the van der Waals forces between molecules are stronger and need more energy to overcome. No covalent bonds are broken on boiling.",
  ["more <b>electrons</b> / larger <b>surface area</b>", "stronger <b>van der Waals forces between molecules</b>", "more <b>energy</b> to overcome"],
  "Any reference to breaking covalent bonds when alkanes boil scores zero (CE = 0). In 2018, 62% of students scored nothing on this.",
  "MS 7404/2 Jun 2018 Q4.2; ER Jun 2018; ER Jun 2017", 3)
C(s, "explain", "Nonane boils at a higher temperature than its branched isomer 2,2,4-trimethylhexane. Explain why.",
  "The straight-chain molecules can pack closer together with more surface contact, so the van der Waals forces between molecules are stronger and more energy is needed to separate them.",
  ["nonane molecules <b>pack closer</b> / <b>more surface contact</b>", "<b>stronger van der Waals forces between molecules</b>"],
  "Surface area alone is ignored; you need the packing/contact idea. Never mention breaking bonds.",
  "MS 7404/2 Jun 2018 Q4.2", 2)

# ---------------- 3.3.2.2 Cracking ----------------
s = "3.3.2.2"
C(s, "definition", "What is cracking?",
  "Breaking C-C bonds in long-chain alkane molecules to make shorter, more useful molecules (shorter alkanes and alkenes).",
  ["breaking <b>C-C bonds</b>", "long chains into <b>shorter alkanes and alkenes</b>"],
  "", "Spec 3.3.2.2; MS Nov 2020 Q9", 2)
C(s, "recall", "Give the conditions and main products of <b>thermal</b> cracking.",
  "High temperature (about 400 to 900 °C) and high pressure (up to about 7000 kPa). Main product: a high proportion of alkenes.",
  ["<b>high temperature</b> and <b>high pressure</b>", "mainly <b>alkenes</b>"],
  "Examiners (2017, 2018): thermal cracking is the one used to make alkenes.", "Spec 3.3.2.2; MS Jun 2018 Q4.5", 3)
C(s, "recall", "Give the conditions and main products of <b>catalytic</b> cracking.",
  "Slight (moderate) pressure, high temperature (about 450 °C), a zeolite catalyst. Mainly motor fuels: branched alkanes, cycloalkanes and aromatic hydrocarbons.",
  ["<b>slight pressure</b>, <b>high temperature</b>", "<b>zeolite</b> catalyst", "<b>motor fuels / aromatic hydrocarbons</b>"],
  "", "Spec 3.3.2.2", 3)
C(s, "recall", "What is the catalyst in catalytic cracking?",
  "A zeolite (an aluminosilicate).",
  ["<b>zeolite</b> / <b>aluminosilicate</b>"],
  "'Aluminium oxide' is ignored by the mark scheme.", "MS 7404/2 Jun 2023 Q02.2", 2)
C(s, "explain", "Explain the economic reasons for cracking.",
  "Demand for short-chain fractions (e.g. petrol) is greater than the supply from fractional distillation, while long-chain fractions are in surplus. Cracking converts low-value long chains into higher-value shorter alkanes (fuels) and alkenes (feedstock for polymers).",
  ["<b>demand</b> for shorter chains <b>exceeds supply</b>", "shorter chains / alkenes are <b>more valuable</b> (alkenes make <b>polymers</b>)"],
  "", "Spec 3.3.2.2", 3)
C(s, "equation", "Write an equation for the thermal cracking of C_14H_30 into octane and ethene only.",
  "C_14H_30 → C_8H_18 + 3C_2H_4",
  ["<b>C_14H_30 → C_8H_18 + 3C_2H_4</b> (check C and H totals)"],
  "Cracking gives at least one alkene, since there are not enough H atoms for all products to be alkanes.", "Spec 3.3.2.2; MS Jun 2022 Q8", 2)
C(s, "recall", "Is the mechanism of cracking required at AS?",
  "No. You need the conditions, products and economic reasons, not a mechanism.",
  ["mechanism <b>not required</b>"],
  "", "Spec 3.3.2.2", 1)

# ---------------- 3.3.2.3 Combustion ----------------
s = "3.3.2.3"
C(s, "equation", "Write the equation for the complete combustion of octane.",
  "C_8H_18 + 12½O_2 → 8CO_2 + 9H_2O (or 2C_8H_18 + 25O_2 → 16CO_2 + 18H_2O)",
  ["<b>C_8H_18 + 12½O_2 → 8CO_2 + 9H_2O</b> (multiples allowed)"],
  "State symbols are ignored; balance O last.", "MS 7404/2 Jun 2019 Q04.1; Jun 2018 Q4.3; Jun 2017 Q04.1", 3)
C(s, "equation", "Write equations for the incomplete combustion of octane forming (a) carbon monoxide and (b) carbon.",
  "(a) C_8H_18 + 8½O_2 → 8CO + 9H_2O<br>(b) C_8H_18 + 4½O_2 → 8C + 9H_2O",
  ["<b>C_8H_18 + 8½O_2 → 8CO + 9H_2O</b>", "<b>C_8H_18 + 4½O_2 → 8C + 9H_2O</b>"],
  "", "Spec 3.3.2.3", 2)
C(s, "explain", "Why is carbon monoxide from incomplete combustion dangerous, and why are carbon particulates a problem?",
  "CO is toxic: it binds to haemoglobin and reduces oxygen transport in the blood. Carbon (soot) particulates cause breathing problems and global dimming.",
  ["CO <b>toxic</b>: binds to <b>haemoglobin</b>", "carbon particulates: <b>respiratory problems</b>"],
  "", "Spec 3.3.2.3", 2)
C(s, "explain", "Explain how nitrogen monoxide, NO, is formed in a petrol engine.",
  "Nitrogen and oxygen from the air react at the high temperature inside the engine: N_2 + O_2 → 2NO.",
  ["<b>nitrogen and oxygen from air</b> react", "at <b>high temperature</b>"],
  "The nitrogen does not come from the fuel. 'Heat', 'hot', 'pressure' and 'incomplete combustion' are ignored (MS 2018).",
  "MS 7404/2 Jun 2018 Q4.4; ER Jun 2018", 3)
C(s, "recall", "Give one environmental problem caused by NO from car engines and how it is removed from exhaust gases.",
  "Problem: acid rain (or photochemical smog / respiratory problems). Removed in a catalytic converter.",
  ["<b>acid rain</b> / <b>smog</b> / respiratory problems", "<b>catalytic converter</b>"],
  "", "MS 7404/2 Jun 2023 Q02.6; MS Nov 2021 Q22", 2)
C(s, "equation", "Write an equation for the removal of NO and CO in a catalytic converter.",
  "2NO + 2CO → N_2 + 2CO_2",
  ["<b>2NO + 2CO → N_2 + 2CO_2</b>"],
  "Examiners (2019 Q4.2): this equation was not well known. Alternatives credited: 25NO + C_8H_18 → 12½N_2 + 9H_2O + 8CO_2, or 2NO → N_2 + O_2.",
  "MS 7404/2 Jun 2019 Q04.2; ER Jun 2019", 3)
C(s, "recall", "Name the pollutants from internal combustion engines and the device that removes them.",
  "Nitrogen oxides (NO_{x}), carbon monoxide, carbon (soot) and unburned hydrocarbons; a catalytic converter (Pt/Rh on a ceramic honeycomb) removes NO_{x}, CO and unburned hydrocarbons.",
  ["<b>NO_{x}, CO, carbon, unburned hydrocarbons</b>", "<b>catalytic converter</b>"],
  "", "Spec 3.3.2.3", 2)
C(s, "explain", "Explain why sulfur dioxide can be removed from flue gases using calcium oxide or calcium carbonate.",
  "SO_2 is an acidic oxide; CaO and CaCO_3 are bases, so they neutralise it (as a slurry):<br>CaO + SO_2 → CaSO_3<br>CaCO_3 + SO_2 → CaSO_3 + CO_2",
  ["SO_2 is <b>acidic</b>, CaO / CaCO_3 are <b>basic</b>: <b>neutralisation</b>", "<b>CaO + SO_2 → CaSO_3</b>"],
  "SO_2 comes from sulfur impurities in fuels and causes acid rain.", "Spec 3.3.2.3; MS Jun 2019 Q04.3", 3)
C(s, "calculation", "A power station burns 1.00 tonne of coal containing 2.0% sulfur by mass. Calculate the mass of CaCO_3 needed to remove all the SO_2 formed (S + O_2 → SO_2; CaCO_3 + SO_2 → CaSO_3 + CO_2). A_{r}: S 32.1, Ca 40.1, C 12.0, O 16.0.",
  "Mass S = 0.020 × 1.00 × 10^{6} g = 2.0 × 10^{4} g<br>n(SO_2) = n(S) = 2.0 × 10^{4} / 32.1 = 623 mol<br>n(CaCO_3) = 623 mol; M_{r} = 100.1<br>Mass = 623 × 100.1 = 6.24 × 10^{4} g = 62 kg",
  ["moles S = mass / <b>32.1</b> (= 623)", "1:1 ratio, mass CaCO_3 = 623 × <b>100.1</b> = <b>62 kg</b> (2 s.f.)"],
  "Examiners (2019 Q4.3): most errors were in converting tonnes to grams and grams to kilograms; give standard form if asked.",
  "ER 7404/2 Jun 2019 Q4.3 (own numbers)", 2)
C(s, "calculation", "Calculate the mass of CO_2 produced when 1.00 kg of octane (M_{r} 114.0) burns completely.",
  "n(C_8H_18) = 1000 / 114.0 = 8.77 mol<br>n(CO_2) = 8 × 8.77 = 70.2 mol<br>mass = 70.2 × 44.0 = 3090 g = 3.09 kg",
  ["moles octane = <b>8.77</b>", "× 8 × 44.0 = <b>3.09 kg</b>"],
  "", "Spec 3.3.2.3 (own numbers)", 1)

# ---------------- 3.3.2.4 Chlorination ----------------
s = "3.3.2.4"
C(s, "mechanism", "Outline the free-radical substitution of methane by chlorine: give the condition and the initiation step.",
  "Condition: ultraviolet (UV) light.<br>Initiation: Cl_2 → 2Cl•<br>UV provides the energy to break the Cl-Cl bond homolytically.",
  ["<b>UV light</b>", "<b>Cl_2 → 2Cl•</b>"],
  "Examiners (2018 Q23): a propagation step from ozone decomposition was mistaken for initiation; initiation only makes radicals from a non-radical.",
  "MS 7404/2 Nov 2020 Q01.3; ER Jun 2018 Q23", 3)
C(s, "mechanism", "Write the two propagation steps for the formation of chloromethane from methane and chlorine.",
  "CH_4 + Cl• → •CH_3 + HCl<br>•CH_3 + Cl_2 → CH_3Cl + Cl•",
  ["<b>CH_4 + Cl• → •CH_3 + HCl</b>", "<b>•CH_3 + Cl_2 → CH_3Cl + Cl•</b>"],
  "The first step makes HCl and •CH_3, not H• and CH_3Cl. The radical used in step 1 is regenerated in step 2 (examiners 2022).",
  "MS 7404/2 Jun 2019 Q15; MS Nov 2021 Q12; MS Jun 2023 Q10; ER Jun 2022", 3)
C(s, "mechanism", "Write three possible termination steps in the chlorination of methane.",
  "2Cl• → Cl_2<br>•CH_3 + Cl• → CH_3Cl<br>2•CH_3 → C_2H_6 (CH_3CH_3)",
  ["two radicals combine: <b>2Cl• → Cl_2</b>", "<b>•CH_3 + Cl• → CH_3Cl</b>", "<b>2•CH_3 → CH_3CH_3</b>"],
  "If asked for a structural formula of the product, write CH_3CH_3 not C_2H_6 (examiners 2022 Q6.3).",
  "MS 7404/2 Jun 2022 Q06.3; ER Jun 2022", 3)
C(s, "mechanism", "Write the propagation steps for the formation of 1-chloropropane from propane and chlorine.",
  "CH_3CH_2CH_3 + Cl• → •CH_2CH_2CH_3 + HCl<br>•CH_2CH_2CH_3 + Cl_2 → ClCH_2CH_2CH_3 + Cl•",
  ["<b>CH_3CH_2CH_3 + Cl• → •CH_2CH_2CH_3 + HCl</b>", "<b>•CH_2CH_2CH_3 + Cl_2 → ClCH_2CH_2CH_3 + Cl•</b>"],
  "The radical dot must be on the end carbon to give the 1-isomer; •C_3H_7 is penalised.",
  "MS 7404/2 Nov 2020 Q01.3", 2)
C(s, "explain", "Why does chlorination of methane give a mixture of products, and how can chloromethane be favoured?",
  "Cl• can also attack CH_3Cl, CH_2Cl_2 etc., giving further substitution (up to CCl_4), plus termination products such as ethane. Using excess methane favours CH_3Cl.",
  ["<b>further substitution</b> (CH_2Cl_2, CHCl_3, CCl_4)", "<b>excess methane</b>"],
  "", "Spec 3.3.2.4", 2)
C(s, "equation", "Write the overall equation for the complete substitution of methane to tetrachloromethane.",
  "CH_4 + 4Cl_2 → CCl_4 + 4HCl",
  ["<b>CH_4 + 4Cl_2 → CCl_4 + 4HCl</b>"],
  "Each substitution makes HCl; H_2 is never a product (examiners 2023 Q11).",
  "MS 7404/2 Jun 2023 Q11; ER Jun 2023", 2)
C(s, "explain", "Explain why the propagation steps are described as a chain reaction.",
  "The radical used up in the first propagation step is regenerated in the second, so each initiation can lead to many cycles of propagation before termination.",
  ["radical <b>regenerated</b> in the second step", "so <b>many cycles</b> per initiation"],
  "", "ER 7404/2 Jun 2022 Q6.2", 2)
