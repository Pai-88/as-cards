import json, math
cards = []
def C(spec, topic, typ, front, back, marks, trap, source, freq, img=""):
    cards.append(dict(spec=spec, topic=topic, type=typ, front=front, back=back, marks=marks,
                      trap=trap, source=source, freq=freq, img=img))

# ---------------- verified numbers ----------------
assert abs(-math.log10(2.5e-4) - 3.60) < 0.005
assert abs(10**-7.4 - 3.98e-8) < 0.01e-8
assert abs(2.8/40 - 0.07) < 1e-9
assert abs(1/25 - 0.040) < 1e-9
assert 0.5/20*100 + 0.05/2*100 == 5.0
assert round((12.1+12.5+12.3)/3, 1) == 12.3
assert abs(2.4e9/60/5e6 - 8.0) < 1e-9
assert abs(3.6/8.0 - 0.45) < 1e-9
assert 20**3 == 8000
assert 0.2*10/1.0 == 2.0
assert (6*2, 12*2-2, 6*2-1) == (12, 22, 11)
assert (6*3, 12*3-4, 6*3-2) == (18, 32, 16)
assert (100-2*31)/2 == 19
assert (100-2*18)/2*4000/100 == 1280
assert round(1.7e3/0.34) == 5000
assert 2/8*100 == 25
assert abs(-math.log10(1e-3) - 3) < 1e-9

S1 = "3.1.1"; T1 = "Monomers and polymers"
C(S1,T1,"definition","Define the terms <b>monomer</b> and <b>polymer</b>.",
  "Monomers are smaller units from which larger molecules are made.<br>Polymers are molecules made from a large number of monomers joined together.",
  ["Monomer: <b>smaller units</b> from which larger molecules are made","Polymer: <b>many monomers joined</b> together"],
  "Calling a triglyceride a polymer: it is not made of repeating monomers.","Spec 3.1.1",2)
C(S1,T1,"definition","What is a <b>condensation</b> reaction?",
  "A reaction that joins two molecules together with the formation of a chemical bond and involves the <b>elimination of a molecule of water</b>.",
  ["<b>joins two molecules</b> / forms a chemical bond","<b>releases / eliminates water</b>"],
  "Writing 'hydrolysis releases water': condensation releases water, hydrolysis uses it.","Spec 3.1.1; MS 7401/1 Jun 2022 Q05.1",3)
C(S1,T1,"definition","What is a <b>hydrolysis</b> reaction?",
  "A reaction that breaks a chemical bond between two molecules and involves the <b>use of a water molecule</b>.",
  ["<b>breaks a bond</b> between two molecules","<b>uses / adds water</b>"],
  "Saying hydrolysis breaks hydrogen bonds: it breaks covalent bonds such as glycosidic, peptide and ester bonds (ER 7401/2 2023 Q06.1).","Spec 3.1.1; MS 7401/2 Jun 2023 Q06.1",3)
C(S1,T1,"recall","Name the three types of monomer in the specification and the polymer each forms.",
  "Monosaccharides form polysaccharides.<br>Amino acids form polypeptides (proteins).<br>Nucleotides form polynucleotides (DNA and RNA).",
  ["<b>monosaccharide</b> to polysaccharide","<b>amino acid</b> to polypeptide","<b>nucleotide</b> to polynucleotide"],"","Spec 3.1.1",2)
C(S1,T1,"recall","Name the bond formed by condensation in each case: two monosaccharides; two amino acids; two nucleotides; glycerol and a fatty acid.",
  "Glycosidic bond; peptide bond; phosphodiester bond; ester bond.",
  ["<b>glycosidic</b>","<b>peptide</b>","<b>phosphodiester</b>","<b>ester</b>"],
  "Saying phospholipids contain phosphodiester bonds: the fatty acids are joined by ester bonds (ER 7401/1 2023 Q03.2).","Spec 3.1.2 to 3.1.5",3)
C(S1,T1,"calculation","A polysaccharide chain is made from 50 glucose molecules. How many water molecules were released when it formed?",
  "49. Each glycosidic bond releases one water molecule, and a chain of n monomers has n − 1 bonds.",
  ["n − 1 = <b>49</b>"],"Answering 50: the number of bonds, not monomers, sets the number of water molecules.","Spec 3.1.1 (MS 0.1)",1)

S2 = "3.1.2"; T2 = "Carbohydrates"
C(S2,T2,"recall","Name three monosaccharides in the specification.",
  "Glucose, galactose and fructose.",["<b>glucose</b>","<b>galactose</b>","<b>fructose</b>"],"","Spec 3.1.2",2)
C(S2,T2,"recall","Give the monosaccharides that make up maltose, sucrose and lactose.",
  "Maltose = glucose + glucose<br>Sucrose = glucose + fructose<br>Lactose = glucose + galactose",
  ["maltose: <b>glucose + glucose</b>","sucrose: <b>glucose + fructose</b>","lactose: <b>glucose + galactose</b>"],
  "Saying sucrose is two glucose molecules.","Spec 3.1.2; MS 7401/2 Jun 2023 Q03.2",3)
C(S2,T2,"definition","How is a glycosidic bond formed?",
  "By a condensation reaction between two monosaccharides, releasing a molecule of water.",
  ["<b>condensation</b> (reaction)","between two <b>monosaccharides</b>, water released"],"","Spec 3.1.2",3)
C(S2,T2,"recall","What is the structural difference between α-glucose and β-glucose?",
  "They are isomers. On carbon 1, the OH group is below the ring in α-glucose and above the ring in β-glucose (H and OH are reversed).",
  ["<b>isomers</b>","position of <b>OH (and H) on carbon 1</b> is reversed"],
  "Saying the OH is on a different carbon: only carbon 1 differs.","Spec 3.1.2; MS 7401/2 Jun 2022 Q02.1 (isomer)",3)
C(S2,T2,"calculation","Glucose is C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>. Give the molecular formula of maltose.",
  "C<sub>12</sub>H<sub>22</sub>O<sub>11</sub>. Two glucose molecules (C<sub>12</sub>H<sub>24</sub>O<sub>12</sub>) minus one H<sub>2</sub>O lost in condensation.",
  ["2 × C<sub>6</sub>H<sub>12</sub>O<sub>6</sub> − H<sub>2</sub>O = <b>C<sub>12</sub>H<sub>22</sub>O<sub>11</sub></b>"],
  "Forgetting to subtract the water lost in condensation.","Spec 3.1.2 (MS 0.1)",2)
C(S2,T2,"calculation","A trisaccharide is formed from three hexose molecules, each C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>. Give its molecular formula.",
  "C<sub>18</sub>H<sub>32</sub>O<sub>16</sub>. Three hexoses (C<sub>18</sub>H<sub>36</sub>O<sub>18</sub>) minus two H<sub>2</sub>O (two glycosidic bonds).",
  ["C = <b>18</b>, H = <b>32</b>, O = <b>16</b>"],
  "Subtracting only one water: three monomers need two bonds.","MS 7401/1 Jun 2020 Q01.2",2)
C(S2,T2,"recall","Which polysaccharides are made of α-glucose and which of β-glucose?",
  "Starch and glycogen: α-glucose.<br>Cellulose: β-glucose.",
  ["starch and glycogen: <b>α-glucose</b>","cellulose: <b>β-glucose</b>"],"","Spec 3.1.2; MS 7401/1 Jun 2020 Q01.1",3)
C(S2,T2,"explain","Describe the structure of starch and explain how it suits its role as a storage molecule in plants.",
  "Polysaccharide of α-glucose (1,4 and 1,6 glycosidic bonds). Amylose is coiled (helical) so compact; amylopectin is branched, giving many ends for rapid hydrolysis. Insoluble, so it does not affect water potential; large, so it cannot leave the cell.",
  ["<b>α-glucose</b> polymer","<b>coiled / helical so compact</b>","<b>branched</b> so many ends for <b>faster hydrolysis</b>","<b>insoluble</b> so does not affect <b>water potential</b> / osmosis","large so cannot cross membranes / leave cell"],
  "Saying starch is a good store because it is soluble: it is insoluble, which is the point.","Spec 3.1.2; MS 7401/1 Jun 2021 Q05.1",3)
C(S2,T2,"explain","Explain how the structure of glycogen is related to its function.",
  "Highly branched, so many ends for enzymes to hydrolyse at once, releasing glucose rapidly for respiration. Coiled and branched, so compact. Insoluble, so it does not affect water potential and is not lost from the cell. A polymer of glucose, so it is easily hydrolysed to respiratory substrate.",
  ["<b>branched</b> so <b>more ends</b> for <b>faster hydrolysis</b>","<b>helix / coiled / branched so compact</b>","polymer of <b>glucose</b> so provides <b>respiratory substrate</b>","<b>insoluble</b> so does not affect <b>water potential</b> / not lost from cell"],
  "Writing 'compact' without the link to the function, or 'branched so it is stronger'.","MS 7401/1 Jun 2021 Q05.1",3)
C(S2,T2,"explain","Glycogen is more branched than starch. Suggest why this suits animals.",
  "More branches give more ends for hydrolysis, so glucose can be released more rapidly. Animals are more active and have a higher metabolic rate than plants, so need glucose for respiration quickly.",
  ["<b>more ends</b> so <b>faster hydrolysis</b> / glucose release","animals have <b>higher metabolic / respiratory rate</b>"],"","Spec 3.1.2",2)
C(S2,T2,"explain","Describe the structure of cellulose and explain how it provides strength.",
  "Long, straight, unbranched chains of β-glucose; alternate molecules are rotated 180°. Many hydrogen bonds form between parallel chains, giving microfibrils (then fibres) with high tensile strength.",
  ["<b>β-glucose</b>","<b>straight / unbranched</b> chains","chains run <b>parallel</b> with <b>hydrogen bonds</b> between them (cross-links)","form <b>microfibrils</b> giving <b>strength</b>"],
  "Calling cellulose coiled or branched: those describe starch and glycogen.","Spec 3.1.2",3)
C(S2,T2,"explain","Explain why cellulose cell walls are important to plant cells.",
  "They provide strength and rigidity and resist the pressure of water entering by osmosis, so the cell becomes turgid and does not burst; turgid cells support the plant.",
  ["<b>strength / rigidity</b>","prevents cell <b>bursting</b> when water enters by <b>osmosis</b>","<b>turgid</b> cells give support"],"","Spec 3.1.2",2)
C(S2,T2,"explain","Give two differences between the structures of starch and cellulose.",
  "Starch is made of α-glucose, cellulose of β-glucose.<br>Starch is coiled / branched, cellulose is straight and unbranched.<br>Cellulose chains are held parallel by hydrogen bonds into microfibrils, starch chains are not.",
  ["<b>α-glucose</b> in starch <b>v β-glucose</b> in cellulose","<b>coiled / branched v straight / unbranched</b>","<b>microfibrils</b> (H bonds between chains) only in cellulose"],
  "Writing two separate descriptions: each point must state both sides of the comparison.","Spec 3.1.2",3)
C(S2,T2,"test","Describe the test for a reducing sugar.",
  "Add Benedict's reagent to the sample and heat in a boiling water bath. A colour change from blue to green, yellow, orange or brick-red precipitate shows reducing sugar.",
  ["add <b>Benedict's</b> and <b>heat</b> (water bath)","<b>blue</b> to <b>brick-red / orange / green</b> (precipitate)"],
  "Forgetting to heat, or giving only the final colour.","Spec 3.1.2",3)
C(S2,T2,"test","A sample gives a negative Benedict's test. Describe how you would show that it contains a non-reducing sugar.",
  "Heat with dilute hydrochloric acid to hydrolyse the glycosidic bonds, then neutralise with sodium hydrogencarbonate. Heat with Benedict's reagent: a red precipitate (colour change) shows non-reducing sugar was present.",
  ["<b>heat with acid</b> and <b>neutralise</b> (e.g. HCl, NaHCO<sub>3</sub>)","<b>heat with Benedict's</b>","<b>red precipitate</b> / colour change"],
  "Missing the neutralising step; Benedict's does not work in acid.","MS 7401/1 Jun 2020 Q01.3",3)
C(S2,T2,"test","Describe the test for starch.",
  "Add iodine in potassium iodide solution. Colour changes from orange-brown to blue-black if starch is present.",
  ["<b>iodine (in potassium iodide)</b>","<b>orange / brown to blue-black</b>"],"Giving only 'turns blue' with no starting colour.","Spec 3.1.2",3)
C(S2,T2,"practical","Benedict's test results judged by eye are subjective. Give one method that makes the test quantitative.",
  "Filter and dry the precipitate, then find its mass. Or measure absorbance or transmission with a colorimeter and use a calibration curve.",
  ["<b>filter and dry</b> the precipitate","<b>find the mass</b> / weigh","OR use a <b>colorimeter</b> (absorbance / transmission)"],"Saying 'use a colorimeter' without what it measures.","MS 7401/1 Jun 2019 Q03.2, Q03.4",2)
C(S2,T2,"practical","Samples were heated with Benedict's and the mixtures read in a colorimeter. Which samples contain most reducing sugar?",
  "Those with the highest absorbance (lowest transmission), because more precipitate forms and less light passes through. (If the precipitate is filtered off and the blue filtrate read, the reverse holds.)",
  ["<b>higher absorbance</b> = more sugar","OR <b>lower transmission</b> = more sugar"],
  "Only saying the colour is redder, with no link to absorbance or transmission (ER 7401/2 2022 Q02.2).","MS 7401/2 Jun 2022 Q02.2",2)
C(S2,T2,"practical","Describe how you would use a calibration curve to find the glucose concentration of an unknown solution.",
  "Make a dilution series of glucose of known concentrations. Do the Benedict's test on each in the same way and measure absorbance with a colorimeter. Plot absorbance against concentration. Test the unknown, then read its concentration off the curve (interpolate).",
  ["<b>known concentrations</b> / <b>dilution series</b>","same Benedict's method; measure <b>absorbance / transmission</b>","<b>plot</b> absorbance against concentration","read unknown off the curve (<b>interpolate</b>)"],
  "Explaining how to make the curve but not how to read the unknown value from it (ER 7401/1 2022 Q04.3).","Spec 3.1.2 (AT c); ER 7401/1 2022 Q04.3",3)
C(S2,T2,"calculation","How would you make 10 cm<sup>3</sup> of 0.2 mol dm<sup>−3</sup> glucose from a 1.0 mol dm<sup>−3</sup> stock?",
  "Volume of stock = 0.2 ÷ 1.0 × 10 = 2 cm<sup>3</sup>. Mix 2 cm<sup>3</sup> stock with 8 cm<sup>3</sup> distilled water.",
  ["<b>2 cm<sup>3</sup></b> stock","<b>8 cm<sup>3</sup></b> water"],"Giving only the stock volume and forgetting the water (ER 7401/2 2023 Q08.1: dilutions poorly answered).","Spec 3.1.2 (AT c); ER 7401/2 2023 Q08.1",2)
C(S2,T2,"practical","In a quantitative Benedict's test, name variables that must be kept the same.",
  "Volume and concentration of Benedict's reagent; volume of sample; temperature of the water bath; duration of heating.",
  ["<b>volume</b> of Benedict's","<b>concentration</b> of Benedict's","<b>volume of sample</b>","<b>temperature</b>","<b>time</b> heated"],
  "Writing 'amount' instead of volume: not accepted (ER 7401/2 2022 Q02.3).","MS 7401/2 Jun 2022 Q02.3",3)
C(S2,T2,"calculation","In chromatography of sugars, a spot moved 3.6 cm and the solvent front 8.0 cm. Calculate the R<sub>f</sub> value.",
  "R<sub>f</sub> = distance moved by spot ÷ distance moved by solvent front = 3.6 ÷ 8.0 = 0.45 (no units).",
  ["R<sub>f</sub> = spot ÷ solvent front","= <b>0.45</b>"],"Putting units on R<sub>f</sub>, or dividing the wrong way (answer must be below 1).","Spec 3.1.2 (AT g)",1)
C(S2,T2,"explain","Starch in a sample was hydrolysed by amylase. Explain why the water potential of the sample decreased.",
  "Starch is insoluble so does not affect water potential. Hydrolysis produces maltose (or glucose), which is soluble, so the water potential falls.",
  ["<b>starch hydrolysed</b>","<b>maltose / glucose is soluble</b> (starch insoluble)"],
  "Saying evaporation of water lowered the water potential (ER 7401/2 2022 Q02.5).","MS 7401/2 Jun 2022 Q02.5",2)
C(S2,T2,"recall","Sucrose is a non-reducing sugar. What must happen to it before it gives a positive Benedict's test?",
  "Its glycosidic bond must be hydrolysed (by boiling with acid) into glucose and fructose, which are reducing sugars.",
  ["<b>hydrolysis</b> of glycosidic bond","to <b>glucose and fructose</b> (reducing)"],"","Spec 3.1.2",2)

S3 = "3.1.3"; T3 = "Lipids"
C(S3,T3,"recall","Describe the structure of a triglyceride.",
  "One molecule of glycerol joined to three fatty acids by ester bonds, formed by condensation reactions.",
  ["<b>glycerol</b>","<b>three fatty acids</b>","<b>ester bonds</b> (condensation)"],"","Spec 3.1.3",3)
C(S3,T3,"recall","How is an ester bond formed in a triglyceride?",
  "By a condensation reaction between glycerol and a fatty acid (the OH of glycerol and the COOH of the fatty acid), releasing water.",
  ["<b>condensation</b> / loss of water","between <b>glycerol and fatty acid</b>"],"","MS 7401/1 Jun 2020 Q02.2",3)
C(S3,T3,"definition","What is the difference between a saturated and an unsaturated fatty acid?",
  "Saturated: no carbon-carbon double bonds in the hydrocarbon chain (R group).<br>Unsaturated: at least one C=C double bond in the chain.",
  ["saturated: <b>no C=C double bonds</b>","unsaturated: <b>one or more C=C double bonds</b>"],
  "Mixing them up when reading a diagram: count the C=C bonds (ER 7401/1 2023 Q03.4).","Spec 3.1.3; ER 7401/1 2023 Q03.4",3)
C(S3,T3,"recall","In a fatty acid, which part is the R group?",
  "The hydrocarbon chain: everything except the carboxyl (COOH) group.",
  ["<b>all of the molecule except the COOH</b>"],"Most students could not identify it in 2023; many boxed the COOH group.","MS 7401/1 Jun 2023 Q03.1; ER 7401/1 2023",2)
C(S3,T3,"recall","Give the general formula of a saturated fatty acid.",
  "CH<sub>3</sub>(CH<sub>2</sub>)<sub>n</sub>COOH: a hydrocarbon chain with a carboxyl group at one end.",
  ["hydrocarbon chain + <b>COOH</b> group"],"","Spec 3.1.3",1)
C(S3,T3,"explain","Give two differences between the structure of a triglyceride and a phospholipid.",
  "Triglyceride has 3 fatty acids, phospholipid has 2.<br>Triglyceride has 3 ester bonds, phospholipid 2 (to fatty acids).<br>Phospholipid has a phosphate-containing group, triglyceride does not.",
  ["<b>3 fatty acids rather than 2</b>","<b>3 ester bonds rather than 2</b>","<b>no phosphate group</b> in triglyceride"],
  "Saying phospholipids contain phosphodiester bonds, or calling phosphate a 'phosphorus group' (ER 7401/1 2023 Q03.2).","MS 7401/1 Jun 2023 Q03.2",3)
C(S3,T3,"explain","Explain why phospholipids form a bilayer in water but triglycerides do not.",
  "Phospholipids have a hydrophilic phosphate head (charged, attracts water) and hydrophobic fatty acid tails. Heads face the water on either side, tails point inwards away from water. Triglycerides are only hydrophobic (non-polar), so they cannot.",
  ["phospholipid both <b>hydrophobic and hydrophilic</b> / phosphate is <b>charged</b>","triglycerides <b>only hydrophobic</b> / non-polar","<b>phosphate (head) attracts water</b>, tails point away"],
  "Calling the phosphate head hydrophobic, or not linking the head to attracting water.","MS 7401/1 Jun 2023 Q03.3; MS 7401/1 Jun 2020 Q02.1",3)
C(S3,T3,"explain","Explain how the structure of triglycerides suits them as energy stores.",
  "High ratio of energy-storing C-H bonds to carbon atoms, so they release a lot of energy per gram. Insoluble, so they do not affect water potential. Low mass for the energy stored. Release water when oxidised.",
  ["many <b>C-H bonds</b> so <b>lots of energy per gram</b>","<b>insoluble</b> so no effect on <b>water potential</b>","release <b>water when oxidised</b> (metabolic water)"],
  "Writing 'more energy' without 'per gram' / unit mass.","Spec 3.1.3",3)
C(S3,T3,"test","Describe the emulsion test for lipids.",
  "Shake the sample with ethanol, then pour the ethanol into water and shake. A milky-white emulsion shows lipid is present.",
  ["shake with <b>ethanol</b>","add to <b>water</b>","<b>milky / white emulsion</b>"],
  "Adding water before ethanol: the lipid must dissolve in ethanol first.","Spec 3.1.3",3)
C(S3,T3,"explain","Explain why a milky emulsion forms in the emulsion test.",
  "Lipids dissolve in ethanol but are insoluble in water. When the ethanol solution is added to water, the lipid comes out of solution as tiny droplets that scatter light.",
  ["lipid <b>dissolves in ethanol</b>","<b>insoluble in water</b> so forms <b>droplets</b>"],"","Spec 3.1.3",1)
C(S3,T3,"explain","Explain how increasing the proportion of unsaturated fatty acids in membrane phospholipids affects membrane fluidity.",
  "Unsaturated fatty acids have C=C double bonds that cause kinks (bends) in the tails, so phospholipids cannot pack closely and are further apart. The membrane becomes more fluid.",
  ["<b>double bonds</b> cause <b>kinks / bends</b> in tails","phospholipids <b>further apart</b> / less tightly packed","<b>more fluid</b>"],
  "Writing about cholesterol when the data are about fatty acids (ER 7401/1 2023 Q03.4).","MS 7401/1 Jun 2023 Q03.4",2)
C(S3,T3,"calculation","How many water molecules are released when one triglyceride is formed?",
  "3: one for each ester bond between glycerol and a fatty acid.",["<b>3</b>"],"","Spec 3.1.3",2)
C(S3,T3,"recall","Explain why a triglyceride is not a polymer.",
  "It is not made of many repeating monomers: it is one glycerol joined to three fatty acids.",
  ["no <b>repeating monomers</b>","glycerol + 3 fatty acids only"],"","Spec 3.1.1, 3.1.3",1)
C(S3,T3,"recall","Describe the hydrolysis of a triglyceride by lipase.",
  "Lipase hydrolyses the ester bonds, adding water, producing glycerol (or monoglycerides) and fatty acids.",
  ["<b>breaking of ester bonds</b>","<b>by addition of water</b>"],
  "Saying hydrogen bonds or glycosidic bonds are broken (ER 7401/2 2023 Q06.1).","MS 7401/2 Jun 2023 Q06.1",2)
C(S3,T3,"explain","Explain how the structure of phospholipids relates to their role in membranes.",
  "Hydrophilic heads and hydrophobic tails make them form a bilayer. The hydrophobic core stops water-soluble (polar, charged) substances passing, so the membrane controls what enters and leaves.",
  ["form a <b>bilayer</b> (hydrophilic heads out, hydrophobic tails in)","<b>hydrophobic core</b> stops <b>polar / charged / water-soluble</b> substances"],"","Spec 3.1.3; MS 7401/2 Jun 2019 Q09.2",2)

S41 = "3.1.4.1"; T41 = "Proteins"
C(S41,T41,"recall","Describe the general structure of an amino acid.",
  "A central carbon atom bonded to an amine group (NH<sub>2</sub>), a carboxyl group (COOH), a hydrogen atom and a variable side chain (R group).",
  ["<b>amine / NH<sub>2</sub></b> group","<b>carboxyl / COOH</b> group","<b>R group</b> (and H on central C)"],"","Spec 3.1.4.1; MS 7401/1 Jun 2017 Q05.2",3)
C(S41,T41,"recall","How do the 20 amino acids found in proteins differ from one another?",
  "Only in their side chain (R group).",["different <b>R groups</b>"],"Saying they differ in their amine or carboxyl groups: these are the same in all.","Spec 3.1.4.1; MS 7401/1 Jun 2019 Q08.2",3)
C(S41,T41,"explain","Give similarities and one difference between the structures of two different amino acids.",
  "Similarities: both have an amine (NH<sub>2</sub>) group, a carboxyl (COOH) group, and contain C, H, O and N. Difference: different R groups.",
  ["<b>amine / NH<sub>2</sub></b> in both","<b>carboxyl / COOH</b> in both","difference: <b>variable / different R group</b>"],"","MS 7401/1 Jun 2019 Q08.2",2)
C(S41,T41,"recall","Describe how a peptide bond is formed.",
  "Condensation reaction between the amine group of one amino acid and the carboxyl group of another, releasing a molecule of water.",
  ["<b>condensation</b> (water released)","between <b>amine</b> group and <b>carboxyl</b> group"],"Saying a peptide bond forms by hydrolysis.","Spec 3.1.4.1",3)
C(S41,T41,"definition","Define dipeptide and polypeptide.",
  "Dipeptide: two amino acids joined by a peptide bond (condensation).<br>Polypeptide: many amino acids joined by peptide bonds. A functional protein may contain one or more polypeptides.",
  ["dipeptide: <b>two amino acids</b>","polypeptide: <b>many amino acids</b>, peptide bonds"],"","Spec 3.1.4.1",2)
C(S41,T41,"definition","Describe the primary structure of a protein.",
  "The sequence (order) of amino acids in a polypeptide chain, joined by peptide bonds formed in condensation reactions.",
  ["<b>sequence / order of amino acids</b>","joined by <b>peptide bonds</b>","(formed by <b>condensation</b>)"],
  "Writing 'a chain of amino acids' without sequence or order, or 'amino acid base sequence' (ER 7401/1 2022 Q05.1, 2023 Q01.1).","MS 7401/1 Jun 2022 Q05.1; MS 7401/1 Jun 2023 Q01.1",3)
C(S41,T41,"recall","Describe the secondary structure of a protein.",
  "The polypeptide chain coils into an α-helix or folds into a β-pleated sheet, held by hydrogen bonds between the N-H and C=O groups of the chain.",
  ["<b>α-helix</b> or <b>β-pleated sheet</b>","held by <b>hydrogen bonds</b>"],"Saying secondary structure is held by peptide bonds.","Spec 3.1.4.1; MS 7401/1 Jun 2023 Q09.4",3)
C(S41,T41,"recall","Describe the tertiary structure of a protein.",
  "Further folding of the polypeptide into a specific 3D shape, held by hydrogen bonds, ionic bonds and disulfide bridges between R groups.",
  ["further folding into <b>specific 3D shape</b>","<b>hydrogen</b> and <b>ionic bonds</b> and <b>disulfide bridges</b>","between <b>R groups</b>"],
  "Giving only hydrogen bonds; name all three if the marks allow.","Spec 3.1.4.1",3)
C(S41,T41,"definition","What is the quaternary structure of a protein? Give an example.",
  "A protein made of more than one polypeptide chain joined together, e.g. haemoglobin (four polypeptides) or an antibody.",
  ["<b>more than one polypeptide</b>","example: <b>haemoglobin</b> / antibody"],
  "Confusing quaternary with tertiary structure (ER 7401/2 2023 Q02.1).","Spec 3.1.4.1; ER 7401/2 2023 Q02.1",3)
C(S41,T41,"recall","What is a disulfide bridge?",
  "A strong covalent bond between the sulfur atoms of two cysteine R groups. It helps hold tertiary (and quaternary) structure.",
  ["<b>covalent</b> bond between <b>sulfur</b> atoms (cysteine R groups)"],"","Spec 3.1.4.1",2)
C(S41,T41,"explain","Explain how a change in one amino acid can stop a protein working.",
  "The primary structure changes, so hydrogen bonds, ionic bonds or disulfide bridges form in different places. The tertiary structure (3D shape) changes, so the active site or binding site is no longer complementary.",
  ["change in <b>primary structure</b>","bonds (H, ionic, disulfide) form in <b>different places</b>","<b>tertiary structure</b> changes","active / binding site <b>no longer complementary</b>"],"","Spec 3.1.4.1",3)
C(S41,T41,"test","Describe the biuret test for protein.",
  "Add biuret reagent (sodium hydroxide and copper(II) sulfate solution) to the sample. No heating. Colour changes from blue to purple (lilac) if protein is present.",
  ["add <b>biuret</b> (NaOH + CuSO<sub>4</sub>)","<b>purple / lilac / violet</b>"],"Heating the mixture, other final colours, or writing 'burette' (rejected).","MS 7401/1 Jun 2019 Q08.1; MS 7401/1 Jun 2017 Q05.1",3)
C(S41,T41,"recall","Name an element found in all amino acids but not in carbohydrates.",
  "Nitrogen (in the amine group). Some amino acids also contain sulfur.",["<b>nitrogen</b>"],"Writing the symbol N alone was ignored in 2017: write the name.","MS 7401/1 Jun 2017 Q05.3",1)
C(S41,T41,"calculation","How many water molecules are needed to hydrolyse completely a polypeptide of 150 amino acids?",
  "149: one for each peptide bond.",["<b>149</b>"],"","Spec 3.1.4.1 (MS 0.1)",1)
C(S41,T41,"calculation","How many different tripeptides could be made from the 20 amino acids?",
  "20 × 20 × 20 = 20<sup>3</sup> = 8000.",["20<sup>3</sup> = <b>8000</b>"],"","Spec 3.1.4.1 (MS 0.1)",1)
C(S41,T41,"explain","Which bonds in tertiary structure are most easily broken by heat and pH, and which are more resistant?",
  "Hydrogen bonds and ionic bonds are broken by high temperature and by changes in pH. Disulfide bridges (covalent) are stronger and more resistant.",
  ["<b>hydrogen and ionic bonds</b> broken","<b>disulfide bridges</b> stronger / covalent"],"","Spec 3.1.4.1",2)
C(S41,T41,"practical","How could amino acids in a mixture be identified by chromatography?",
  "Run the mixture on chromatography paper with a solvent, develop the spots (e.g. ninhydrin), calculate the R<sub>f</sub> value of each spot and compare with R<sub>f</sub> values of known amino acids run under the same conditions.",
  ["calculate <b>R<sub>f</sub></b> (spot ÷ solvent front)","<b>compare</b> with known amino acids / standards"],"","Spec 3.1.4.1 (AT g)",1)
C(S41,T41,"recall","What groups are found at each end of a polypeptide chain?",
  "An amine (NH<sub>2</sub>) group at one end and a carboxyl (COOH) group at the other.",["<b>NH<sub>2</sub></b> at one end","<b>COOH</b> at the other"],"","Spec 3.1.4.1; MS 7401/1 Jun 2019 Q08.2",1)

S42 = "3.1.4.2"; T42 = "Enzymes"
C(S42,T42,"recall","How do enzymes speed up reactions?",
  "They lower the activation energy of the reaction they catalyse.",["<b>lower / reduce activation energy</b>"],
  "Writing 'provide an alternative pathway' or 'catalyse the reaction' alone; also never 'give energy' (ER 7401/1 2022 Q05.3).","MS 7401/1 Jun 2022 Q05.3",3)
C(S42,T42,"explain","Describe the induced-fit model of enzyme action.",
  "The substrate binds to the active site, which is not quite complementary. The active site changes shape slightly to fit around the substrate, forming an enzyme-substrate complex. This puts strain on bonds in the substrate, so bonds break (or form) more easily, lowering activation energy.",
  ["<b>active site changes shape</b> as substrate binds","<b>enzyme-substrate complex</b> forms","<b>strain / stress on bonds</b>, bonds break or form","<b>lowers activation energy</b>"],
  "Saying the enzyme or the substrate changes shape: it is the active site (ER 7401/1 2022 Q05.2).","MS 7401/1 Jun 2019 Q07.1; Spec 3.1.4.2",3)
C(S42,T42,"explain","Give one similarity and one difference between the lock-and-key and induced-fit models.",
  "Similarity: in both, the substrate binds to the active site to form an enzyme-substrate complex.<br>Difference: in induced fit the active site changes shape (flexible); in lock and key it does not (rigid). Or: in induced fit the active site is not initially complementary; in lock and key it is.",
  ["similarity: substrate <b>binds to active site</b> / <b>enzyme-substrate complex</b>","difference: active site <b>changes shape</b> in induced fit, <b>does not</b> in lock and key"],
  "Saying the active site is complementary in both models, or giving only one side of the difference. Only 20% got both marks (ER 2022).","MS 7401/1 Jun 2022 Q05.2; ER 7401/1 2022",3)
C(S42,T42,"explain","Why was the lock-and-key model replaced by the induced-fit model?",
  "New evidence: enzymes were found to change shape when substrate binds, and lock and key cannot explain how strain on bonds lowers activation energy. Scientific models change when new evidence does not fit.",
  ["<b>new evidence</b> (active site changes shape)","lock and key could not explain lowering of activation energy / flexibility"],"","Spec 3.1.4.2",2)
C(S42,T42,"explain","Explain why enzymes are specific.",
  "The amino acid sequence (primary structure) determines the tertiary structure, so the active site has a specific shape. Only one substrate is complementary to it and can form an enzyme-substrate complex.",
  ["<b>tertiary structure</b> gives specific <b>active site</b> shape","only one substrate is <b>complementary</b>","forms <b>enzyme-substrate complexes</b>"],
  "Writing 'enzyme is complementary to the substrate' with no mention of the active site; writing 'same shape' (ER 7401/2 2023 Q02.2, Q03.3).","MS 7401/2 Jun 2023 Q03.3; ER 7401/2 2023",3)
C(S42,T42,"explain","Explain why the rate of an enzyme reaction increases as temperature rises to the optimum.",
  "Molecules gain kinetic energy, so enzyme and substrate move faster and there are more successful collisions per unit time, so more enzyme-substrate complexes form.",
  ["more <b>kinetic energy</b>","more <b>(successful) collisions</b>","more <b>enzyme-substrate complexes</b>"],"Writing 'E-S' as an abbreviation: not accepted (ER 7401/2 2023).","Spec 3.1.4.2",3)
C(S42,T42,"explain","Explain why the rate of an enzyme reaction falls above the optimum temperature.",
  "Hydrogen bonds and ionic bonds in the tertiary structure break. The active site changes shape, so the substrate is no longer complementary and fewer enzyme-substrate complexes form. The enzyme is denatured.",
  ["<b>hydrogen / ionic bonds break</b>","<b>tertiary structure</b> / <b>active site changes shape</b>","<b>not complementary</b>, <b>fewer enzyme-substrate complexes</b>","<b>denatured</b>"],
  "Saying the enzyme is killed; enzymes are not alive.","Spec 3.1.4.2",3)
C(S42,T42,"explain","Explain how a pH away from the optimum reduces enzyme activity.",
  "H<sup>+</sup> or OH<sup>−</sup> ions interact with charged R groups and break ionic and hydrogen bonds in the tertiary structure. The active site changes shape, so fewer enzyme-substrate complexes form.",
  ["H<sup>+</sup> / OH<sup>−</sup> ions affect <b>ionic / hydrogen bonds</b>","<b>tertiary structure / active site</b> changes","<b>fewer enzyme-substrate complexes</b>"],"","Spec 3.1.4.2",3)
C(S42,T42,"explain","On a graph of rate against substrate concentration, explain the rising part and the plateau.",
  "Rising: more substrate means more collisions and more enzyme-substrate complexes. Plateau: all active sites are occupied (saturated), so enzyme concentration is now the limiting factor.",
  ["rise: <b>more enzyme-substrate complexes</b>","plateau: <b>all active sites occupied / saturated</b>","<b>enzyme concentration limiting</b>"],
  "Saying the substrate has run out: on this graph substrate is in excess at the plateau.","Spec 3.1.4.2",3)
C(S42,T42,"explain","Explain the effect of enzyme concentration on the rate of reaction.",
  "With excess substrate, rate rises in proportion to enzyme concentration because more active sites are available. If substrate is limited, the rate levels off when substrate concentration becomes the limiting factor.",
  ["more <b>active sites</b> available","levels off when <b>substrate is limiting</b>"],"","Spec 3.1.4.2",2)
C(S42,T42,"explain","Explain how a competitive inhibitor reduces the rate of an enzyme-controlled reaction.",
  "It has a similar shape to the substrate, so it binds to (is complementary to) the active site. This prevents substrate binding, so fewer enzyme-substrate complexes form. Increasing substrate concentration reduces its effect.",
  ["<b>similar shape to substrate</b>","binds to <b>active site</b>","<b>fewer enzyme-substrate complexes</b>","effect overcome by <b>more substrate</b>"],"","Spec 3.1.4.2",3)
C(S42,T42,"explain","Explain how a non-competitive inhibitor reduces the rate of an enzyme-controlled reaction.",
  "It binds to a site other than the active site. This changes the tertiary structure, so the active site changes shape and the substrate is no longer complementary. Fewer enzyme-substrate complexes form; adding more substrate does not overcome it.",
  ["binds <b>away from the active site</b>","changes <b>tertiary structure / active site shape</b>","substrate <b>not complementary</b>, fewer ES complexes","<b>more substrate has no effect</b>"],
  "Saying the inhibitor changes the substrate.","Spec 3.1.4.2",3)
C(S42,T42,"data","Rate was measured at increasing substrate concentrations with an inhibitor. At very high substrate concentration the rate reached the same maximum as without the inhibitor. Which type of inhibitor is it? Explain.",
  "Competitive. At high substrate concentration, substrate molecules outnumber inhibitor molecules, so they occupy most active sites and the rate reaches the same maximum.",
  ["<b>competitive</b>","substrate <b>outcompetes</b> inhibitor for <b>active sites</b>"],"","Spec 3.1.4.2",3)
C(S42,T42,"calculation","Calculate the pH of a solution with [H<sup>+</sup>] = 2.5 × 10<sup>−4</sup> mol dm<sup>−3</sup>.",
  "pH = −log<sub>10</sub>[H<sup>+</sup>] = −log<sub>10</sub>(2.5 × 10<sup>−4</sup>) = 3.60",
  ["pH = −log<sub>10</sub>[H<sup>+</sup>]","= <b>3.60</b> (3.6)"],"","Spec 3.1.4.2 (MS 0.5)",2)
C(S42,T42,"calculation","Blood has a pH of 7.4. Calculate its H<sup>+</sup> concentration.",
  "[H<sup>+</sup>] = 10<sup>−pH</sup> = 10<sup>−7.4</sup> = 3.98 × 10<sup>−8</sup> mol dm<sup>−3</sup> (4.0 × 10<sup>−8</sup>).",
  ["[H<sup>+</sup>] = 10<sup>−pH</sup>","= <b>3.98 × 10<sup>−8</sup> mol dm<sup>−3</sup></b>"],"Forgetting that a lower pH means a higher H<sup>+</sup> concentration.","Spec 3.1.4.2 (MS 0.5)",1)
C(S42,T42,"practical","Describe how to find the initial rate of reaction from a curve of product against time.",
  "Draw a tangent to the curve at time zero. Choose two points far apart on the tangent and calculate change in y ÷ change in x. Give units (e.g. cm<sup>3</sup> s<sup>−1</sup>).",
  ["<b>tangent at t = 0</b>","<b>gradient</b> = change in y ÷ change in x","<b>units</b>"],
  "Dividing the final amount by total time: that gives the mean rate, which is lower.","Spec 3.1.4.2 (MS 3.6)",3)
C(S42,T42,"calculation","A tangent drawn at time zero passes through (0 s, 0 cm<sup>3</sup>) and (40 s, 2.8 cm<sup>3</sup>) of oxygen. Calculate the initial rate.",
  "Rate = 2.8 ÷ 40 = 0.07 cm<sup>3</sup> s<sup>−1</sup>.",["gradient = 2.8 ÷ 40","<b>0.07 cm<sup>3</sup> s<sup>−1</sup></b>"],"Leaving out units.","Spec 3.1.4.2 (MS 3.6)",2)
C(S42,T42,"calculation","A disc took 25 s to rise in hydrogen peroxide. Calculate the rate as 1/time, to 2 significant figures.",
  "Rate = 1 ÷ 25 = 0.040 s<sup>−1</sup>.",["1 ÷ t","<b>0.040 s<sup>−1</sup></b> (2 s.f.)"],
  "Wrong number of significant figures (MS 2019 allowed only 1 mark).","MS 7401/1 Jun 2019 Q07.3",2)
C(S42,T42,"practical","Required practical 1: outline a method to investigate the effect of temperature on the rate of an enzyme-controlled reaction (e.g. amylase and starch).",
  "Set water baths at a range of temperatures (e.g. 20 to 60 °C). Equilibrate buffered enzyme and starch separately, then mix. Take samples at regular intervals into iodine on a spotting tile; record time until no blue-black (starch gone). Rate = 1/time. Repeat at each temperature and calculate a mean.",
  ["<b>range of temperatures</b> using <b>water baths</b>","<b>equilibrate</b> enzyme and substrate before mixing","measure <b>time</b> (or product) and calculate <b>rate</b>","keep <b>pH (buffer)</b>, volumes and concentrations constant","<b>repeat</b> and calculate <b>mean</b>"],"","Spec 3.1.4.2 (RP1)",3)
C(S42,T42,"practical","In RP1, why should enzyme and substrate be placed separately in the water bath before mixing?",
  "So both reach the required temperature first; otherwise the reaction would start at a different temperature and the rate would be inaccurate.",
  ["reach <b>temperature of water bath</b> before reaction starts"],"","Spec 3.1.4.2 (RP1)",2)
C(S42,T42,"practical","Why is a buffer used in enzyme investigations?",
  "To keep the pH constant, so pH is not a variable affecting the tertiary structure and active site of the enzyme.",
  ["keeps <b>pH constant</b>"],"","Spec 3.1.4.2 (RP1); MS 7401/1 Jun 2019 Q05.6",3)
C(S42,T42,"practical","Suggest a suitable control for an experiment on the effect of an enzyme.",
  "Repeat with boiled (denatured) enzyme, or with water instead of enzyme, everything else the same, to show the enzyme causes the change.",
  ["<b>boiled / denatured enzyme</b> (or no enzyme)","shows change is <b>due to enzyme</b>"],"","Spec 3.1.4.2 (RP1)",2)
C(S42,T42,"calculation","A 20 cm<sup>3</sup> cylinder (± 0.5 cm<sup>3</sup>) and a 2 cm<sup>3</sup> pipette (± 0.05 cm<sup>3</sup>) were used. Calculate the total percentage error.",
  "% error = uncertainty ÷ value × 100. Cylinder: 0.5 ÷ 20 × 100 = 2.5%. Pipette: 0.05 ÷ 2 × 100 = 2.5%. Total = 5%.",
  ["each: <b>uncertainty ÷ measured value × 100</b>","add them: <b>5%</b>"],"","MS 7401/1 Jun 2019 Q03.5 (PS 3.3)",2)
C(S42,T42,"calculation","Repeat readings were 12.1, 12.5, 3.2 and 12.3 cm<sup>3</sup>. Calculate a suitable mean.",
  "3.2 is anomalous, so ignore it: (12.1 + 12.5 + 12.3) ÷ 3 = 12.3 cm<sup>3</sup>.",
  ["<b>exclude anomaly</b>","mean = <b>12.3 cm<sup>3</sup></b>"],
  "Including the anomalous value in the mean (ER 7401/1 2023 Q05.2).","MS 7401/1 Jun 2023 Q05.2; ER 7401/1 2023",2)
C(S42,T42,"practical","An anomalous result is found in a set of repeats. What should be done?",
  "Ignore it when calculating the mean, and repeat that trial (with fresh materials, e.g. a new undamaged sample) to replace it.",
  ["<b>exclude</b> from mean","<b>repeat that reading</b> with new / undamaged sample"],"Just writing 'repeat': you must say what is repeated and how (ER 7401/1 2023 Q05.3).","MS 7401/1 Jun 2023 Q05.3",2)
C(S42,T42,"definition","Define independent, dependent and control variables.",
  "Independent: the variable you change. Dependent: the variable you measure. Control: variables kept constant so they do not affect the dependent variable.",
  ["independent: <b>changed</b>","dependent: <b>measured</b>","control: <b>kept the same</b>"],
  "Naming the substrate as the IV when the enzyme concentration was varied (ER 7401/1 2022 Q05.5).","ER 7401/1 2022 Q05.5 (PS 2.4)",3)
C(S42,T42,"practical","What makes a good graph of RP1 results?",
  "Independent variable on x axis, rate on y axis, linear scales using over half the grid, both axes labelled with units, points plotted accurately, joined point to point or with a smooth curve (not a ruled line of best fit through curved data, no extrapolation).",
  ["IV on <b>x axis</b>, <b>linear scales</b>","<b>labels with units</b>","<b>accurate plotting</b>, point-to-point or smooth curve"],"Drawing a bar chart for continuous data.","MS 7401/1 Jun 2019 Q07.4 (MS 3.2)",2)
C(S42,T42,"explain","Explain why the rate of an enzyme reaction decreases over time even at constant temperature.",
  "Substrate is used up, so substrate concentration falls, there are fewer collisions and fewer enzyme-substrate complexes form.",
  ["<b>substrate used up</b>","<b>fewer enzyme-substrate complexes</b>"],"","Spec 3.1.4.2",2)
C(S42,T42,"calculation","5 × 10<sup>6</sup> enzyme molecules formed 2.4 × 10<sup>9</sup> product molecules in 60 s. Calculate the number of product molecules made per enzyme molecule per second.",
  "2.4 × 10<sup>9</sup> ÷ 60 = 4 × 10<sup>7</sup> per second; ÷ 5 × 10<sup>6</sup> = 8 per enzyme per second.",
  ["÷ time and ÷ number of enzymes","<b>8</b>"],"","MS 7401/1 Jun 2022 Q05.4 (style)",1)
C(S42,T42,"recall","Give one example of an intracellular and one of an extracellular enzyme.",
  "Intracellular: DNA polymerase, ATP hydrolase, ATP synthase, catalase. Extracellular: amylase, lipase, endopeptidases released into the gut.",
  ["intracellular, e.g. <b>DNA polymerase / ATP synthase</b>","extracellular, e.g. <b>amylase / lipase</b>"],"","Spec 3.1.4.2",1)
C(S42,T42,"practical","Suggest two ways to increase the rate of a catalase reaction using potato chips in hydrogen peroxide.",
  "Cut the potato into smaller pieces or discs (larger surface area), increase hydrogen peroxide concentration, or raise the temperature towards the optimum (below about 40 °C).",
  ["<b>increase surface area</b> of potato","<b>increase temperature</b> (below optimum) / substrate concentration"],"Suggesting temperatures above 40 °C: rejected.","MS 7401/1 Jun 2019 Q07.5",1)
C(S42,T42,"explain","Explain why a competitive inhibitor has less effect at high substrate concentration.",
  "The substrate and inhibitor compete for the active site. With much more substrate, a substrate molecule is more likely to collide with and occupy each active site, so more enzyme-substrate complexes form.",
  ["substrate and inhibitor <b>compete for active site</b>","more substrate so <b>more enzyme-substrate complexes</b>"],"","Spec 3.1.4.2",2)
C(S42,T42,"explain","An enzyme catalyses the synthesis of ATP from ADP and P<sub>i</sub>. Use enzyme ideas to explain how it does this.",
  "Its active site is complementary to ADP and P<sub>i</sub>, so they bind and form an enzyme-substrate complex, which lowers the activation energy for the condensation reaction.",
  ["<b>active site complementary</b> to ADP + P<sub>i</sub>","<b>enzyme-substrate complex</b> forms (write it in full)"],"Writing 'E-S' alone: insufficient.","MS 7401/2 Jun 2023 Q02.2",2)

S51 = "3.1.5.1"; T51 = "DNA and RNA structure"
C(S51,T51,"recall","Name the three components of a DNA nucleotide.",
  "Deoxyribose (pentose sugar), a phosphate group and a nitrogen-containing organic base: adenine, cytosine, guanine or thymine.",
  ["<b>deoxyribose</b>","<b>phosphate</b>","<b>base</b> (A, C, G or T)"],"Writing ribose for DNA.","Spec 3.1.5.1",3)
C(S51,T51,"recall","Name the components of an RNA nucleotide.",
  "Ribose (pentose sugar), a phosphate group and one of the bases adenine, cytosine, guanine or uracil.",
  ["<b>ribose</b>","<b>phosphate</b>","base with <b>uracil</b> (not thymine)"],"","Spec 3.1.5.1",3)
C(S51,T51,"recall","How is a phosphodiester bond formed?",
  "By a condensation reaction between the phosphate group of one nucleotide and the pentose sugar (deoxyribose) of the next, forming the sugar-phosphate backbone.",
  ["<b>condensation</b>","between <b>phosphate</b> of one nucleotide and <b>pentose / deoxyribose</b> of another"],
  "Saying phosphodiester bonds join the bases.","Spec 3.1.5.1; MS 7401/1 Jun 2017 Q01.2",3)
C(S51,T51,"recall","Name the bond between complementary bases and the bond between adjacent nucleotides in DNA.",
  "Between complementary bases: hydrogen bonds. Between adjacent nucleotides in a strand: phosphodiester bonds.",
  ["bases: <b>hydrogen</b>","nucleotides: <b>phosphodiester</b>"],"","MS 7401/1 Jun 2021 Q01.1",3)
C(S51,T51,"recall","Describe the structure of a DNA molecule.",
  "Two polynucleotide strands wound into a double helix. Each strand has a sugar-phosphate backbone of nucleotides joined by phosphodiester bonds. The strands are held by hydrogen bonds between complementary base pairs: adenine with thymine, cytosine with guanine.",
  ["<b>double helix</b> of two <b>polynucleotides</b>","<b>sugar-phosphate backbone</b> / phosphodiester bonds","<b>hydrogen bonds</b> between <b>complementary base pairs</b>","<b>A-T, C-G</b>"],"","Spec 3.1.5.1",3,"helix")
C(S51,T51,"explain","Give three differences between the structure of DNA and mRNA.",
  "DNA has deoxyribose, mRNA has ribose.<br>DNA has thymine, mRNA has uracil.<br>DNA is double-stranded (double helix), mRNA single-stranded.<br>DNA is long, mRNA short.<br>DNA has hydrogen bonds / base pairing between strands, mRNA does not.",
  ["<b>deoxyribose v ribose</b>","<b>thymine v uracil</b>","<b>double v single stranded</b>","<b>long v short</b>","<b>hydrogen bonds / base pairing v none</b>"],
  "Using letters (T, U) instead of the full base names, and not writing paired comparisons (ER 7401/1 2022 Q02.2; ER 7401/2 2023 Q10.1).","MS 7401/1 Jun 2022 Q02.2; MS 7401/2 Jun 2023 Q10.1",3)
C(S51,T51,"explain","Give similarities between the structures of DNA and RNA.",
  "Both are polymers of nucleotides; each nucleotide has a pentose, a nitrogen-containing base and a phosphate group; both contain adenine, cytosine and guanine; both have phosphodiester bonds.",
  ["<b>polymers of nucleotides</b>","nucleotide = <b>pentose + base + phosphate</b>","both have <b>adenine, cytosine, guanine</b>","both have <b>phosphodiester bonds</b>"],"","MS 7401/2 Jun 2023 Q10.1",2)
C(S51,T51,"recall","What are ribosomes made of?",
  "Ribosomal RNA (rRNA) and proteins.",["<b>RNA / rRNA</b>","<b>protein</b>"],
  "Writing tRNA or mRNA: rejected. Only 18% got both marks in 2022.","MS 7401/1 Jun 2022 Q02.1; ER 7401/1 2022",3)
C(S51,T51,"recall","State the roles of DNA and RNA.",
  "DNA holds genetic information. RNA transfers genetic information from DNA to the ribosomes. Ribosomes are formed from RNA and proteins.",
  ["DNA <b>holds genetic information</b>","RNA <b>transfers it from DNA to ribosomes</b>"],"","Spec 3.1.5.1",2)
C(S51,T51,"calculation","In a DNA molecule, 31% of the bases are adenine. Calculate the percentage of guanine.",
  "A = T = 31%, so A + T = 62%. C + G = 38%, and C = G, so guanine = 19%.",
  ["A = T so <b>T = 31%</b>","<b>G = (100 − 62) ÷ 2 = 19%</b>"],"Assuming G equals A.","Spec 3.1.5.1 (MS 0.3)",3)
C(S51,T51,"calculation","One DNA strand has 20% A, 30% T and 22% C. Give the percentage of each base in the complementary strand.",
  "Strand 1 G = 100 − 72 = 28%. Complementary strand: T = 20%, A = 30%, G = 22%, C = 28%.",
  ["strand 1 <b>G = 28%</b>","complementary: <b>T 20, A 30, G 22, C 28</b>"],
  "Applying A = T within one strand: the rule only holds between strands.","Spec 3.1.5.1 (MS 0.3)",2)
C(S51,T51,"calculation","A DNA molecule has 4000 nucleotides; 18% are thymine. How many are guanine?",
  "A = 18%, so A + T = 36%; G = (100 − 36) ÷ 2 = 32%. 0.32 × 4000 = 1280.",["<b>G = 32%</b>","<b>1280</b>"],"","Spec 3.1.5.1 (MS 0.3)",2)
C(S51,T51,"calculation","Each base pair adds 0.34 nm to the length of DNA. How many nucleotides are in a DNA molecule 1.7 μm long?",
  "1.7 μm = 1700 nm. 1700 ÷ 0.34 = 5000 base pairs = 10 000 nucleotides.",
  ["convert to <b>1700 nm</b>","<b>5000 base pairs</b>","× 2 = <b>10 000 nucleotides</b>"],"Forgetting to convert μm to nm, or forgetting each base pair is two nucleotides.","Spec 3.1.5.1 (MS 0.1)",1)
C(S51,T51,"explain","Why did many scientists doubt that DNA carried the genetic code?",
  "DNA seemed too simple: it has only four different bases (nucleotides), whereas proteins are made of 20 different amino acids and are more varied.",
  ["only <b>four bases</b> / chemically simple","proteins have <b>20 amino acids</b> (more variety)"],"Saying DNA was too small.","Spec 3.1.5.1",2)
C(S51,T51,"explain","Explain how the structure of DNA is related to its functions.",
  "Two strands, so each can act as a template for replication. Weak hydrogen bonds, so strands separate easily. Many hydrogen bonds overall and sugar-phosphate backbone, so stable. Long, so it carries a lot of information. Complementary base pairing allows accurate copying. Bases inside the helix are protected.",
  ["two strands: <b>both act as templates</b>","<b>hydrogen bonds</b> break easily for replication","<b>stable</b> (many H bonds, backbone)","<b>complementary base pairing</b> gives accurate copying","<b>long</b> so stores much information"],"","Spec 3.1.5.1",2)
C(S51,T51,"definition","What is meant by complementary base pairing?",
  "Each base pairs only with one specific base by hydrogen bonds: adenine with thymine (uracil in RNA), cytosine with guanine.",
  ["specific pairs held by <b>hydrogen bonds</b>","<b>A-T (A-U)</b>, <b>C-G</b>"],"Writing A pairs with G.","Spec 3.1.5.1",3)
C(S51,T51,"recall","In a drawing of a nucleotide, where are the phosphate and the base attached to the pentose?",
  "Phosphate is attached to carbon 5 of the pentose; the base is attached to carbon 1.",
  ["phosphate on <b>C5</b>","base on <b>C1</b>"],"Drawing the base joined to the phosphate.","Spec 3.1.5.1",1)
C(S51,T51,"recall","Describe the structure of RNA as stated in the specification.",
  "A relatively short polynucleotide chain, single-stranded, with ribose and the bases A, C, G and U.",
  ["<b>relatively short</b>","<b>single</b> polynucleotide chain"],"Saying RNA is double-stranded.","Spec 3.1.5.1",2)

S52 = "3.1.5.2"; T52 = "DNA replication"
C(S52,T52,"definition","What is meant by semi-conservative replication?",
  "Each new DNA molecule contains one original (parental) strand and one newly synthesised strand.",
  ["<b>one original strand</b> and <b>one new strand</b> in each molecule"],"Saying half the molecules are new.","Spec 3.1.5.2",3,"daughter_a")
C(S52,T52,"explain","Describe the process of semi-conservative DNA replication.",
  "DNA helicase unwinds the helix and breaks hydrogen bonds between bases. Both strands act as templates. Free DNA nucleotides are attracted to exposed bases by complementary base pairing. DNA polymerase joins adjacent nucleotides by condensation, forming phosphodiester bonds. Each new molecule has one old and one new strand.",
  ["<b>DNA helicase</b> breaks <b>hydrogen bonds</b>","both strands act as <b>templates</b>","free nucleotides join by <b>complementary base pairing</b>","<b>DNA polymerase</b> joins nucleotides by <b>condensation</b> / phosphodiester bonds","one <b>original</b> and one <b>new</b> strand"],"","Spec 3.1.5.2",3)
C(S52,T52,"recall","What is the role of DNA helicase in replication?",
  "It unwinds the double helix and breaks the hydrogen bonds between complementary bases, separating the two strands.",
  ["<b>breaks hydrogen bonds</b> (between bases / strands)","unwinds DNA"],
  "Writing only 'unwinds' or 'unzips', or 'hydrolyses hydrogen bonds' (rejected in 2023).","MS 7401/1 Jun 2017 Q01.3; MS 7401/1 Jun 2023 Q06.2; ER 2023",3)
C(S52,T52,"recall","What is the role of DNA polymerase in replication?",
  "It joins adjacent nucleotides of the new strand in condensation reactions, forming phosphodiester bonds (the sugar-phosphate backbone).",
  ["joins <b>adjacent nucleotides</b>","<b>condensation</b> / forms <b>phosphodiester bonds</b>"],
  "Saying it forms hydrogen bonds, forms ester bonds, joins complementary bases or joins the two strands: all rejected (ER 2023).","MS 7401/1 Jun 2017 Q01.3; MS 7401/1 Jun 2023 Q06.2",3)
C(S52,T52,"explain","In replication, give the role of the original strands and of the free nucleotides.",
  "Original strands act as templates that determine the order of bases. Free nucleotides form complementary base pairs (A-T, C-G) with the exposed bases, forming the complementary strand.",
  ["strands are <b>templates</b>","determine <b>order of bases / nucleotides</b>","nucleotides form <b>complementary pairs</b>"],"","MS 7401/2 Jun 2019 Q03.3",2)
C(S52,T52,"explain","Why is semi-conservative replication important?",
  "It ensures genetic continuity: each daughter cell receives an identical copy of the DNA, because the template strand ensures the new strand has the complementary base sequence.",
  ["<b>genetic continuity</b> between generations of cells","<b>identical copies</b> via template / complementary pairing"],"","Spec 3.1.5.2",2)
C(S52,T52,"recall","Who proposed the double helix model of DNA?",
  "Watson and Crick (1953).",["<b>Watson and Crick</b>"],"Misspelling: correct spelling required.","MS 7401/2 Jun 2019 Q03.1",1)
C(S52,T52,"practical","Outline the Meselson and Stahl experiment.",
  "Bacteria were grown in medium with heavy nitrogen (<sup>15</sup>N) so all DNA was heavy, then moved to light nitrogen (<sup>14</sup>N). DNA was extracted after each generation and centrifuged; its position (band) in the tube shows its density.",
  ["grown in <b><sup>15</sup>N</b> then transferred to <b><sup>14</sup>N</b>","DNA extracted and <b>centrifuged</b>","band position shows <b>density</b>"],"","Spec 3.1.5.2",2)
C(S52,T52,"data","In the Meselson and Stahl experiment, what band was seen after one generation in <sup>14</sup>N, and what did it rule out?",
  "One intermediate band (hybrid <sup>15</sup>N/<sup>14</sup>N DNA). This rules out conservative replication, which would give one heavy and one light band.",
  ["<b>one intermediate band</b>","rules out <b>conservative</b> (heavy + light)"],"Saying a heavy and a light band were seen after one generation.","Spec 3.1.5.2",3)
C(S52,T52,"data","What did Meselson and Stahl see after two generations in <sup>14</sup>N, and why does this support semi-conservative replication?",
  "Two bands: half intermediate and half light. Each hybrid molecule separated, and each strand was a template for a new light strand, giving one hybrid and one light molecule. Dispersive replication would give a single band.",
  ["<b>intermediate and light</b> bands (1:1)","matches semi-conservative; <b>dispersive</b> ruled out"],"","Spec 3.1.5.2",3)
C(S52,T52,"calculation","Bacteria with all-<sup>15</sup>N DNA are grown for three generations in <sup>14</sup>N. What percentage of DNA molecules contain <sup>15</sup>N?",
  "After 3 generations there are 2<sup>3</sup> = 8 molecules; only 2 contain an original <sup>15</sup>N strand. 2 ÷ 8 × 100 = 25%.",
  ["<b>8 molecules</b>, <b>2 hybrid</b>","<b>25%</b>"],"","Spec 3.1.5.2 (MS 0.3)",2)
C(S52,T52,"data","What would conservative replication have predicted after one generation in <sup>14</sup>N?",
  "Two bands: one heavy (the original molecule intact) and one light (entirely new molecule).",["<b>one heavy and one light band</b>"],"","Spec 3.1.5.2",2)
C(S52,T52,"explain","How did the Meselson and Stahl experiment help validate the Watson-Crick model?",
  "Watson and Crick predicted that the two strands separate and each acts as a template (semi-conservative). The observed bands matched only the semi-conservative prediction, supporting the model.",
  ["Watson-Crick model predicts <b>semi-conservative</b>","results matched prediction; <b>conservative and dispersive rejected</b>"],"","Spec 3.1.5.2",2)

S6 = "3.1.6"; T6 = "ATP"
C(S6,T6,"recall","Describe the structure of ATP.",
  "A nucleotide derivative: adenine, ribose and three phosphate groups.",
  ["<b>adenine</b>","<b>ribose</b>","<b>three phosphate</b> groups"],"Writing deoxyribose: ATP is related to an RNA nucleotide.","Spec 3.1.6",3,"atp")
C(S6,T6,"explain","Give two differences between the structure of ATP and a DNA nucleotide.",
  "ATP has ribose, a DNA nucleotide has deoxyribose.<br>ATP has three phosphate groups, a DNA nucleotide has one.<br>ATP's base is always adenine; in DNA nucleotides the base varies (A, T, C or G).",
  ["<b>ribose v deoxyribose</b>","<b>3 phosphates v 1</b>","base <b>always adenine</b> v can vary"],"Naming uracil as a DNA base (rejected).","MS 7401/1 Jun 2017 Q01.4",2)
C(S6,T6,"equation","Write the equation for ATP hydrolysis and name the enzyme.",
  "ATP + H<sub>2</sub>O → ADP + P<sub>i</sub> (energy released). Catalysed by ATP hydrolase.",
  ["ATP + water → <b>ADP + P<sub>i</sub></b>","<b>ATP hydrolase</b>"],"Saying ATP synthase hydrolyses ATP.","Spec 3.1.6",3,"adp")
C(S6,T6,"recall","How is ATP resynthesised, and where?",
  "By condensation of ADP and P<sub>i</sub>, catalysed by ATP synthase, during respiration and photosynthesis.",
  ["<b>condensation</b> of ADP + P<sub>i</sub>","<b>ATP synthase</b>","in <b>respiration</b> and <b>photosynthesis</b>"],"Saying ATP is made by hydrolysis.","Spec 3.1.6",3)
C(S6,T6,"explain","Explain why ATP is suitable as the immediate energy source in cells.",
  "Hydrolysis releases energy in small, manageable amounts, in a single step, so energy is available quickly; it is soluble and moves easily within cells; it is quickly resynthesised; P<sub>i</sub> can phosphorylate other molecules, making them more reactive.",
  ["<b>small, manageable amounts</b> of energy","<b>single-step</b> hydrolysis, quick","<b>resynthesised</b> quickly","<b>phosphorylates</b> other compounds"],"Calling ATP a long-term energy store.","Spec 3.1.6",3)
C(S6,T6,"recall","How is ATP hydrolysis used to drive energy-requiring reactions?",
  "Hydrolysis is coupled to energy-requiring reactions in the cell (e.g. active transport, muscle contraction, protein synthesis): the energy released is used directly.",
  ["<b>coupled</b> to energy-requiring reactions"],"","Spec 3.1.6",2)
C(S6,T6,"recall","What is the role of the inorganic phosphate released from ATP?",
  "It can be added to (phosphorylate) other compounds, often making them more reactive.",["<b>phosphorylates</b> other compounds","making them <b>more reactive</b>"],"","Spec 3.1.6; MS 7401/2 Jun 2019 Q09.1",2)
C(S6,T6,"recall","Mitochondria are described as the site of ATP production. Which wording scores and which is rejected?",
  "Scores: site of aerobic respiration; ATP is made / ADP is phosphorylated. Energy is released, never 'produced' or 'made'.",
  ["<b>aerobic respiration</b>","<b>ATP made / ADP phosphorylated</b>"],
  "'Energy is produced' is rejected (MS 2017 Q07.3, Q10.3; ER 7401/2 2022 Q01.4).","MS 7401/1 Jun 2017 Q07.3; ER 7401/2 2022",3)
C(S6,T6,"explain","Explain why cells cannot store large amounts of ATP.",
  "ATP is an immediate, short-term energy source: it is unstable and is hydrolysed rapidly, so it is continually resynthesised. Long-term energy stores are glycogen, starch and triglycerides.",
  ["<b>not a long-term store</b> / unstable","<b>continually resynthesised</b>","stores are <b>glycogen / starch / triglycerides</b>"],"","Spec 3.1.6",1)
C(S6,T6,"explain","Explain the role of ATP in translation.",
  "Hydrolysis of ATP releases energy for the formation of peptide bonds between amino acids (and for attaching amino acids to tRNA).",
  ["<b>releases / provides energy</b>","for <b>peptide bonds</b> / amino acid joining tRNA"],"'Produces energy' is rejected.","MS 7401/2 Jun 2022 Q01.4",2)
C(S6,T6,"explain","Explain why fewer mitochondria in muscle cells could cause muscle weakness.",
  "Less aerobic respiration, so less ATP is made for muscle contraction.",
  ["<b>less (aerobic) respiration</b>","<b>less ATP</b> for contraction"],"'Less energy produced' is rejected.","MS 7401/1 Jun 2017 Q10.3; ER 7401/1 2023 Q09.3",2)

S7 = "3.1.7"; T7 = "Water"
C(S7,T7,"explain","Explain why hydrogen bonds form between water molecules.",
  "Water is polar: oxygen is δ− and hydrogens are δ+. The δ+ H of one molecule is attracted to the δ− O of another, forming hydrogen bonds.",
  ["water is <b>polar</b> (δ+ H, δ− O)","attraction forms <b>hydrogen bonds</b> between molecules"],"","Spec 3.1.7",2,"water5")
C(S7,T7,"recall","Explain why water is an important metabolite.",
  "It is used in hydrolysis reactions and produced in condensation reactions.",["used in <b>hydrolysis</b>","produced in <b>condensation</b>"],"","Spec 3.1.7",2)
C(S7,T7,"recall","Explain why water is important as a solvent.",
  "Water is polar, so polar and ionic substances dissolve in it; metabolic reactions take place in solution and substances are transported dissolved in water.",
  ["<b>solvent</b> in which <b>metabolic reactions</b> occur","polar / ionic substances dissolve"],"Saying 'polar' unqualified as a property: not accepted on its own.","Spec 3.1.7; MS 7401/1 Jun 2017 Q08.1",2)
C(S7,T7,"explain","Explain how the high heat capacity of water is important to organisms.",
  "Hydrogen bonds mean a lot of energy is needed to raise its temperature, so water buffers changes in temperature, giving a stable environment for enzymes and aquatic organisms.",
  ["<b>high (specific) heat capacity</b>","<b>buffers changes in temperature</b>"],"","MS 7401/1 Jun 2020 Q02.3",3)
C(S7,T7,"explain","Explain how the large latent heat of vaporisation of water is important to organisms.",
  "A lot of energy is needed to evaporate water, so evaporation (e.g. sweating) provides a cooling effect with little loss of water.",
  ["<b>large latent heat of vaporisation</b>","<b>cooling</b> with <b>little loss of water</b>"],"Saying sweat cools because water is cold.","Spec 3.1.7",2)
C(S7,T7,"explain","Explain the importance of cohesion between water molecules.",
  "Hydrogen bonds cause cohesion, which supports columns of water in the xylem of plants and produces surface tension where water meets air (allowing small organisms to walk on it).",
  ["<b>cohesion</b> from <b>hydrogen bonds</b>","supports <b>columns of water in xylem</b>","<b>surface tension</b>"],"Confusing cohesion (water to water) with adhesion (water to walls).","Spec 3.1.7; MS 7401/2 Jun 2019 Q05.3",2)
C(S7,T7,"recall","Give three properties of water that are important in biology.",
  "Metabolite; solvent; relatively high heat capacity; relatively large latent heat of vaporisation; strong cohesion (hydrogen bonds between molecules).",
  ["<b>metabolite</b>","<b>solvent</b>","<b>high heat capacity</b>","<b>large latent heat of vaporisation</b>","<b>cohesion</b>"],"Writing just 'polar' without saying what it allows.","MS 7401/1 Jun 2017 Q08.1",2)
C(S7,T7,"explain","For any water property in an exam, what three things should a full answer include?",
  "The property, the reason (hydrogen bonding) and its importance to the organism.",
  ["<b>property</b>","<b>reason</b> (hydrogen bonds)","<b>importance</b> to living things"],"","Spec 3.1.7",1)

S8 = "3.1.8"; T8 = "Inorganic ions"
C(S8,T8,"recall","Where do inorganic ions occur in organisms?",
  "In solution in the cytoplasm and body fluids, some in high and some in very low concentrations; each has a specific role related to its properties.",
  ["in <b>solution</b> in <b>cytoplasm and body fluids</b>","<b>specific role</b>"],"","Spec 3.1.8",1)
C(S8,T8,"recall","What is the role of hydrogen ions?",
  "They determine pH: the higher the H<sup>+</sup> concentration, the lower the pH. pH affects enzyme tertiary structure and activity.",
  ["H<sup>+</sup> concentration <b>determines pH</b>","affects <b>enzymes</b> / proteins"],"","Spec 3.1.8",2)
C(S8,T8,"explain","Explain the role of iron ions in transporting oxygen.",
  "Fe<sup>2+</sup> is part of the haem group in haemoglobin; oxygen binds (associates) to it, forming oxyhaemoglobin, so oxygen is transported.",
  ["iron is <b>part of haem(oglobin)</b> / charged","<b>oxygen binds</b> / forms <b>oxyhaemoglobin</b> / transports oxygen"],
  "Writing that oxygen 'bonds' to haemoglobin; use 'binds' or 'associates' (ER 7401/1 2022 Q06.1).","MS 7401/1 Jun 2022 Q06.1; ER 2022",3)
C(S8,T8,"explain","Explain the role of sodium ions in absorbing glucose from the ileum.",
  "Na<sup>+</sup> is actively transported out of the epithelial cell into the blood, creating a Na<sup>+</sup> concentration gradient. Na<sup>+</sup> diffuses back in through a co-transporter protein, carrying glucose (or amino acids) with it.",
  ["<b>co-transport</b> of glucose / amino acids","Na<sup>+</sup> moved out by <b>active transport</b> (Na-K pump)","creates a <b>Na<sup>+</sup> concentration gradient</b>"],"Saying sodium ions 'transport glucose' without co-transport.","MS 7401/2 Jun 2019 Q09.1",3)
C(S8,T8,"recall","Give roles of phosphate ions in cells.",
  "Part of DNA and RNA nucleotides (sugar-phosphate backbone, phosphodiester bonds); part of ATP; used to phosphorylate other compounds; the hydrophilic part of phospholipids.",
  ["in <b>DNA / RNA</b> (backbone)","in <b>ATP</b>","<b>phosphorylates</b> compounds","<b>hydrophilic</b> part of <b>phospholipid</b>"],"","MS 7401/2 Jun 2019 Q09.1",2)
C(S8,T8,"explain","Describe the roles of iron ions, sodium ions and phosphate ions in cells (a 5-mark summary).",
  "Iron: part of haemoglobin, binds oxygen for transport. Sodium: co-transport of glucose / amino acids; actively pumped out to create a gradient; affects water potential. Phosphate: in DNA, RNA and ATP; phosphorylates other molecules; hydrophilic head of phospholipids.",
  ["iron: <b>haemoglobin binds / transports oxygen</b>","sodium: <b>co-transport</b>, <b>active transport</b> out, <b>gradient</b>","phosphate: <b>nucleotides / ATP / phosphorylation / phospholipids</b>"],
  "Writing 'ATP produces energy' (rejected).","MS 7401/2 Jun 2019 Q09.1",2)

# ---------- output ----------
out = []
for i, c in enumerate(cards, 1):
    d = {"id": f"b-m-{c['spec'].replace('.','')}-{i:03d}", "subject": "Biology", "area": "Biological molecules"}
    d.update({k: c[k] for k in ["spec","topic","type","front","back","marks","trap","source","freq","img"]})
    out.append(d)
json.dump(out, open("/Users/paing/Documents/aqa_chem_cards/data/cards_bio_molecules.json","w"), ensure_ascii=False, indent=1)
print(len(out))
