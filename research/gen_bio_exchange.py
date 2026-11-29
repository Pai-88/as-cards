import json, sys

TOPIC = {
    "3.3.1": "Surface area to volume ratio",
    "3.3.2": "Gas exchange",
    "3.3.3": "Digestion and absorption",
    "3.3.4.1": "Mass transport in animals",
    "3.3.4.2": "Mass transport in plants",
}
cards = []
def C(spec, typ, front, back, marks, trap, source, freq, img=""):
    cards.append(dict(spec=spec, type=typ, front=front, back=back, marks=marks,
                      trap=trap, source=source, freq=freq, img=img))

# ---------------- 3.3.1 Surface area to volume ratio ----------------
S = "3.3.1"
C(S, "recall", "How does surface area to volume ratio (SA:V) change as an organism gets larger, and why?",
  "As size increases, SA:V <b>decreases</b>. Surface area increases with the square of length but volume increases with the cube, so volume grows faster.",
  ["<b>Larger</b> organism has a <b>smaller SA:V</b>", "Volume increases faster than surface area"],
  "Students mix up which way round it goes: large organisms have a SMALL SA:V (ER 7401/1 Jun 2023).", "Spec 3.3.1; ER 7401/1 Jun 2023 Q5.5", 3)
C(S, "explain", "Explain why a single-celled organism can exchange gases across its body surface but a large multicellular organism needs a specialised gas exchange surface.",
  "Gases are exchanged by diffusion across the cell-surface membrane. A single cell has a large SA:V and a short diffusion distance. A large organism has a small SA:V, so the diffusion pathway to inner cells is too long and diffusion would be too slow to meet its needs.",
  ["Gas exchange by <b>diffusion</b> (across cell-surface membrane)", "Single-celled organisms have a <b>large(r) SA:V</b> OR large organisms have a <b>small(er) SA:V</b>", "(In large organisms) <b>diffusion pathway too long</b> OR diffusion <b>too slow</b>"],
  "Examiners saw active transport wrongly included, insects called single-celled, and answers not placed in the context of larger organisms (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q5.5; ER 2023", 3)
C(S, "calculation", "A cube of agar has sides of 3 cm. Calculate its surface area, volume and SA:V.",
  "SA = 6 × 3 × 3 = 54 cm<sup>2</sup><br>V = 3 × 3 × 3 = 27 cm<sup>3</sup><br>SA:V = 54 ÷ 27 = <b>2:1</b>",
  ["SA = <b>54 cm<sup>2</sup></b>", "V = <b>27 cm<sup>3</sup></b>", "Ratio <b>2:1</b> (given as x:1)"],
  "Dividing volume by surface area (the wrong way round) and not writing the ratio as x:1 (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q5.1 (method); ER 2023", 3)
C(S, "calculation", "A spherical cell has a diameter of 10 µm. Calculate its SA:V. (Sphere: SA = 4πr<sup>2</sup>, V = 4/3 πr<sup>3</sup>)",
  "r = 5 µm (half the diameter).<br>SA = 4 × π × 25 = 314 µm<sup>2</sup><br>V = 4/3 × π × 125 = 524 µm<sup>3</sup><br>SA:V = 314 ÷ 524 = <b>0.6:1</b>",
  ["Uses <b>radius = 5 µm</b>", "SA = 314 µm<sup>2</sup> and V = 524 µm<sup>3</sup>", "SA:V = <b>0.6:1</b>"],
  "Forgetting that the radius is half the diameter (ER 7401/1 Jun 2023 Q4.1).", "ER 7401/1 Jun 2023 Q4.1 (skill)", 2)
C(S, "calculation", "Cube X has sides of 1 cm and cube Y has sides of 5 cm. How many times larger is the SA:V of X than that of Y?",
  "X: 6 ÷ 1 = 6:1<br>Y: 150 ÷ 125 = 1.2:1<br>6 ÷ 1.2 = <b>5 times</b> larger",
  ["SA:V of X = <b>6:1</b>", "SA:V of Y = <b>1.2:1</b>", "<b>5</b> times"],
  "'Times larger' must be a single number, not a fraction or ratio (ER 7401/1 Jun 2023).", "Spec 3.3.1 (MS 4.1); ER 7401/1 Jun 2023", 2)
C(S, "explain", "Small mammals such as mice have a higher metabolic rate per gram than large mammals. Explain why.",
  "A small mammal has a larger SA:V, so it loses more heat per gram of body mass. It needs a faster rate of respiration (metabolic rate) to release enough heat to keep its body temperature constant.",
  ["(Smaller so) <b>larger SA:V</b>", "<b>More heat loss</b> per gram / per unit mass", "(So) <b>faster rate of respiration</b> to release heat"],
  "", "MS 7402/1 Jun 2019 Q9.4; Spec 3.3.1", 2)
C(S, "recall", "Name two ways in which large organisms overcome the problem of a small SA:V.",
  "1. Specialised exchange surfaces with a large surface area (e.g. alveoli, gill lamellae, villi).<br>2. Mass transport systems (blood circulation, xylem and phloem) to carry substances to and from cells.<br>Also: flattened or elongated body shape.",
  ["<b>Specialised exchange surfaces</b>", "<b>Mass transport</b> system", "Changes to body shape (flattened/elongated)"],
  "", "Spec 3.3.1, 3.3 intro", 2)
C(S, "recall", "Why does a large organism need a mass transport system rather than relying on diffusion alone?",
  "Diffusion over long distances is too slow. Mass transport moves substances quickly over long distances and keeps the composition of tissue fluid (and so the cells' environment) suitable for their activity.",
  ["Diffusion <b>too slow</b> over long distances", "Maintains the composition of <b>tissue fluid</b>"],
  "", "Spec 3.3 intro", 1)
C(S, "practical", "Describe how agar blocks containing an indicator can be used to show the effect of SA:V on the rate of diffusion.",
  "Cut cubes of different sizes from agar containing an indicator (e.g. phenolphthalein, pink in alkali). Put each in the same volume and concentration of acid at the same temperature. Time how long each takes to go colourless all the way through (or measure the depth of colour change after a set time). Small cubes (large SA:V) change fastest.",
  ["Cut <b>different sized</b> blocks (different SA:V)", "Place in <b>acid</b>; record <b>time</b> for indicator colour to disappear (or distance after fixed time)", "Control temperature and acid concentration"],
  "", "Spec 3.3.1 (PS 1.1); MS 7401/1 Jun 2023 Q5", 2)
C(S, "practical", "In an agar block investigation the independent variable is block shape. Give two variables that should be controlled.",
  "Any two: temperature; concentration of the acid; concentration of indicator; concentration or type of agar; pH/concentration of alkali in the blocks; making sure the whole surface of each block is in contact with the acid.",
  ["Any three for 2 marks: <b>temperature</b>; <b>concentration of acid</b>; <b>concentration of indicator</b>; <b>concentration/type of agar</b>; whole surface in contact with acid"],
  "Mass, shape and volume of the blocks were ignored (they are what is being changed). 'Same acid' or 'same agar' is too vague: say same concentration (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q5.4; ER 2023", 2)
C(S, "practical", "In repeat readings of the same block shape, one result is anomalous because the block was damaged. How should you calculate the mean, and what should you do next?",
  "Leave the anomalous value out and calculate the mean of the other repeats. Then repeat the test with a new, undamaged block of the same shape.",
  ["Mean calculated <b>without the anomalous result</b>", "<b>Repeat with an undamaged block</b> (of the same shape)"],
  "Just writing 'repeat' scores nothing; many included the anomaly in the mean (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q5.2, Q5.3; ER 2023", 2)
C(S, "explain", "Explain why a large agar cube takes longer to change colour all the way through than a small cube.",
  "The large cube has a smaller SA:V, so less surface is available per unit volume for acid to diffuse in, and the distance from the surface to the centre is greater.",
  ["<b>Smaller SA:V</b>", "<b>Longer diffusion distance</b> to the centre"],
  "", "Spec 3.3.1 (PS 1.1)", 1)

# ---------------- 3.3.2 Gas exchange ----------------
S = "3.3.2"
C(S, "recall", "Give the features shared by efficient gas exchange surfaces.",
  "Large surface area; thin surface so a short diffusion pathway; a steep concentration gradient kept up (by ventilation and/or blood flow).",
  ["<b>Large surface area</b>", "<b>Short diffusion pathway</b> (thin)", "<b>Steep concentration gradient</b> maintained"],
  "", "Spec 3.3.2", 3)
C(S, "explain", "Explain how a single-celled organism is adapted for gas exchange.",
  "Oxygen and carbon dioxide diffuse across its cell-surface membrane. It has a large SA:V and a short diffusion distance to all parts of the cell, so diffusion is fast enough.",
  ["<b>Diffusion</b> across the (cell-surface) membrane / body surface", "<b>Large SA:V</b>", "<b>Short diffusion distance</b>"],
  "", "Spec 3.3.2", 2)
C(S, "explain", "Describe and explain how the structure of the insect gas exchange system allows efficient gas exchange.",
  "Air enters through spiracles and moves into tracheae, then tracheoles. Oxygen diffuses through the system. Tracheoles are highly branched, giving a large surface area. Tracheole walls are thin and tracheoles enter or lie next to cells, so the diffusion distance is short. Tracheoles are permeable to oxygen.",
  ["<b>Spiracles, tracheae, tracheoles</b> named", "Spiracles allow <b>diffusion</b> (of oxygen) OR oxygen diffuses through tracheae/tracheoles", "Tracheoles <b>highly branched</b> so <b>large surface area</b>", "Tracheole walls <b>thin</b> OR tracheoles <b>enter cells</b> so <b>short diffusion distance</b>", "Tracheoles <b>permeable</b> to oxygen"],
  "Omitting the word 'diffusion' lost marks; abdominal pumping is not part of the 'structure' and was not credited (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q9.1; MS 7402/1 Jun 2023 Q2.2; ER 2022", 3)
C(S, "explain", "Describe how a terrestrial insect limits water loss while still exchanging gases.",
  "A waxy cuticle and exoskeleton (chitin) are impermeable to water. Spiracles can close (valves) so less water vapour diffuses out. Hairs around spiracles trap moist air.",
  ["<b>Cuticle/chitin/exoskeleton</b> (impermeable) so less water loss", "<b>Spiracles close</b> OR spiracles have <b>valves</b>", "<b>Hairs</b> around spiracles reduce water loss"],
  "", "MS 7401/2 Jun 2022 Q9.1 (MP 6 to 8)", 3)
C(S, "explain", "Explain the compromise an insect faces in controlling its spiracles.",
  "Open spiracles let oxygen in and carbon dioxide out but also let water vapour diffuse out. Closing spiracles cuts water loss but stops gas exchange, so they open only when needed (e.g. when carbon dioxide builds up).",
  ["Open spiracles allow <b>gas exchange</b> but also <b>water loss</b>", "Closing spiracles <b>reduces water loss</b> but limits oxygen uptake"],
  "", "Spec 3.3.2 (compromises)", 2)
C(S, "explain", "Suggest how gas exchange in an insect's flight muscles increases during activity.",
  "Abdominal pumping ventilates the tracheae (mass movement of air), keeping a steep gradient. Lactate from anaerobic respiration lowers the water potential of muscle cells, so water at the ends of tracheoles moves into cells by osmosis; air fills more of each tracheole, so gases diffuse faster to the muscle.",
  ["<b>Abdominal pumping</b> / ventilation moves air in and out", "Water withdrawn from <b>tracheole ends</b> into cells by <b>osmosis</b>", "So more air (larger surface area) reaches cells; faster <b>diffusion</b>"],
  "Keep this for 'how ventilation changes' questions; it is not credited when asked only about structure (ER 7401/2 Jun 2022).", "Spec 3.3.2; ER 7401/2 Jun 2022", 1)
C(S, "recall", "Describe the structure of fish gills.",
  "Each gill is made of many thin gill filaments. Each filament is covered in many gill lamellae at right angles to it. Lamellae have a thin epithelium and many capillaries.",
  ["Gills made of <b>filaments</b>", "Filaments covered in <b>lamellae</b>", "Lamellae have thin epithelium and many <b>capillaries</b>"],
  "", "Spec 3.3.2", 3, "gills")
C(S, "explain", "Explain how the counter-current principle makes gas exchange in fish gills efficient.",
  "Blood in the lamellae flows in the opposite direction to the water flowing over them. So blood always meets water with a higher oxygen concentration. A diffusion gradient for oxygen is kept along the whole length of the lamella, so more oxygen diffuses into the blood.",
  ["Water and blood flow in <b>opposite directions</b>", "Blood always meets water with a <b>higher oxygen concentration</b>", "<b>Diffusion/concentration gradient maintained along whole length</b> of lamella/gill", "So <b>more oxygen</b> absorbed"],
  "Saying only 'maintains a concentration gradient' without 'along the whole length' is weak; do not use counter-current where the question is about another animal (ER 7401/1 Jun 2022 lugworm question).", "Spec 3.3.2; ER 7401/1 Jun 2022 Q4.1", 3, "gills")
C(S, "explain", "Why would parallel flow of blood and water across gill lamellae be less efficient than counter-current flow?",
  "With parallel flow, the oxygen concentrations in blood and water become equal partway along the lamella (about 50%), so diffusion stops and less oxygen is absorbed.",
  ["Concentrations reach <b>equilibrium</b> partway along", "<b>Diffusion stops</b>, so less oxygen absorbed (about 50% saturation)"],
  "", "Spec 3.3.2", 2)
C(S, "explain", "Give and explain two features of gill lamellae that increase the rate of gas exchange.",
  "Many lamellae on many filaments give a large surface area. A thin epithelium gives a short diffusion distance between water and blood. (Also: many capillaries carry oxygen away, keeping a steep gradient.)",
  ["<b>Large surface area</b> (many lamellae/filaments)", "<b>Thin</b> epithelium so <b>short diffusion distance</b>", "Capillaries/blood flow maintain the <b>concentration gradient</b>"],
  "", "Spec 3.3.2; MS 7401/2 Jun 2023 Q9.3", 3)
C(S, "calculation", "A fish has 8 gill arches, each with 150 filaments. Each filament is 4 mm long and carries 30 lamellae per mm. Calculate the total number of lamellae, to 2 significant figures.",
  "8 × 150 = 1200 filaments<br>1200 × 4 mm = 4800 mm of filament<br>4800 × 30 = 144 000<br>= <b>1.4 × 10<sup>5</sup></b> lamellae (2 s.f.)",
  ["Total filament length = <b>4800 mm</b>", "Answer <b>1.4 × 10<sup>5</sup></b> (2 s.f.)"],
  "A correct answer not rounded to the asked significant figures loses a mark (MS 7401/2 Jun 2023 Q9.2).", "MS 7401/2 Jun 2023 Q9.2 (skill)", 1)
C(S, "explain", "A fish species with gills of larger total surface area is more active than a related species. Explain why.",
  "A larger gill surface area allows more oxygen uptake (gas exchange) by diffusion, so more aerobic respiration and more ATP (energy) for activity.",
  ["<b>More oxygen uptake</b>/diffusion OR more gas exchange", "<b>More ATP/energy from respiration</b>"],
  "'More' must be stated; choosing the wrong species scores zero (MS 7401/2 Jun 2023).", "MS 7401/2 Jun 2023 Q9.3", 2)
C(S, "explain", "Explain how a dicotyledonous leaf is adapted for gas exchange.",
  "Stomata let carbon dioxide in and oxygen out by diffusion. Air spaces in the spongy mesophyll allow gases to diffuse to and from mesophyll cells. Mesophyll cells give a large surface area. The leaf is thin, so diffusion distances are short.",
  ["<b>Stomata</b> allow diffusion of CO<sub>2</sub> in/O<sub>2</sub> out", "<b>Air spaces</b> in (spongy) mesophyll", "<b>Large surface area</b> of mesophyll cells", "Thin leaf: <b>short diffusion pathway</b>"],
  "", "Spec 3.3.2", 3)
C(S, "explain", "A plant has been genetically modified to have more stomata per mm<sup>2</sup> of leaf. Give one advantage and one disadvantage.",
  "Advantage: more carbon dioxide uptake, so more photosynthesis and faster growth.<br>Disadvantage: more water lost by transpiration, so the plant may wilt and photosynthesis/growth falls.",
  ["<b>More CO<sub>2</sub> uptake</b>", "<b>More photosynthesis</b> so faster growth", "<b>More water loss/transpiration</b>", "(So) less photosynthesis/growth when water short"],
  "", "MS 7401/1 Jun 2020 Q9.3; ER 2020", 2)
C(S, "explain", "Explain how stomata allow a compromise between gas exchange and water loss in a leaf.",
  "Guard cells open stomata (e.g. in light) so carbon dioxide can diffuse in for photosynthesis, but water vapour then diffuses out. Stomata close (e.g. at night or when water is short) to reduce water loss, which also cuts carbon dioxide uptake.",
  ["Stomata <b>open</b>: CO<sub>2</sub> in for photosynthesis but <b>water vapour lost</b>", "Stomata <b>close</b> to <b>reduce water loss</b>", "Closing reduces CO<sub>2</sub> uptake/photosynthesis"],
  "", "Spec 3.3.2; MS 7402/1 Jun 2019 Q8.5", 2)
C(S, "recall", "Give four structural adaptations of xerophytic plants that reduce water loss.",
  "Thick waxy cuticle; stomata sunken in pits; hairs on the leaf surface; rolled leaves; fewer stomata; small or needle-like leaves (reduced SA:V).",
  ["<b>Thick waxy cuticle</b>", "<b>Sunken stomata</b>", "<b>Hairs</b>", "<b>Rolled leaves</b>", "<b>Fewer stomata</b> / small leaves (lower SA:V)"],
  "", "Spec 3.3.2 (xerophytes)", 3)
C(S, "explain", "Explain how sunken stomata, leaf hairs and rolled leaves reduce water loss in a xerophyte.",
  "Each traps a layer of still, moist air next to the stomata. This raises the water potential of the air outside the stomata, reducing the water potential gradient, so less water vapour diffuses out.",
  ["<b>Trap moist air</b> / water vapour near stomata", "<b>Reduces water potential gradient</b> (between leaf and air)", "So <b>less evaporation/diffusion</b> of water"],
  "", "Spec 3.3.2 (xerophytes)", 3)
C(S, "explain", "Explain how a thick waxy cuticle reduces water loss.",
  "The waxy cuticle is waterproof and increases the diffusion distance, so less water evaporates from the leaf surface.",
  ["<b>Waterproof</b>/impermeable", "<b>Increases diffusion distance</b>, so less evaporation"],
  "", "Spec 3.3.2 (xerophytes)", 2)
C(S, "practical", "Give the rules for drawing a low-power tissue plan of a leaf section.",
  "Draw outlines of tissue layers only (e.g. upper epidermis, palisade mesophyll, spongy mesophyll, lower epidermis), not individual cells. Keep the relative widths of the bands like the specimen. Use clear continuous lines, no shading, and label the tissues.",
  ["<b>Bands of tissue</b> drawn (no individual cells)", "Band widths <b>in proportion</b> to the specimen", "<b>Correct label</b> of a tissue (e.g. palisade mesophyll)"],
  "Most students drew individual cells despite being told not to; sketchy overlapping lines were rejected (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q7.1; ER 2022", 1)
C(S, "recall", "List, in order, the structures air passes through from the nose to the site of gas exchange in humans.",
  "Trachea → bronchi → bronchioles → alveoli (in the lungs).",
  ["<b>Trachea</b>", "<b>Bronchi</b>", "<b>Bronchioles</b>", "<b>Alveoli</b>"],
  "", "Spec 3.3.2", 3, "alv_exploded")
C(S, "explain", "Explain how the alveolar epithelium is adapted for efficient gas exchange.",
  "It is a single layer of flattened (squamous) cells, so the diffusion distance is short. It is permeable to oxygen and carbon dioxide. There are millions of alveoli giving a large surface area, each surrounded by capillaries.",
  ["<b>Flattened cells</b> OR <b>single layer of cells</b>", "Reduces <b>diffusion distance/pathway</b>", "<b>Permeable</b>, allows diffusion of O<sub>2</sub>/CO<sub>2</sub>", "Many alveoli: <b>large surface area</b>"],
  "'Thin cell wall' or 'thin membrane' is rejected: say thin or flattened cells (MS 7401/2 Jun 2021 Q2.1).", "MS 7401/2 Jun 2021 Q2.1", 3, "alveoli")
C(S, "explain", "Explain how a steep concentration gradient of oxygen is maintained between alveoli and blood.",
  "Ventilation constantly brings in air with a high oxygen concentration. Blood flow constantly carries oxygenated blood away, so blood arriving at the alveoli always has a lower oxygen concentration.",
  ["<b>Ventilation</b> replaces alveolar air", "<b>Blood flow</b> removes oxygenated blood"],
  "", "Spec 3.3.2", 2)
C(S, "recall", "Name the layers an oxygen molecule crosses from the air in an alveolus to a red blood cell.",
  "Alveolar epithelium → capillary endothelium → plasma → red blood cell (to haemoglobin). It moves by diffusion.",
  ["<b>Alveolar epithelium</b>", "<b>Capillary endothelium</b>", "By <b>diffusion</b>"],
  "", "Spec 3.3.2", 2)
C(S, "explain", "Describe how breathing in (inspiration) happens.",
  "The diaphragm muscles contract and the diaphragm flattens. The external intercostal muscles contract and the ribcage moves up and out. Thoracic volume increases, so pressure in the thoracic cavity falls below atmospheric pressure. Air moves into the lungs down the pressure gradient.",
  ["<b>Diaphragm (muscles) contract</b> and diaphragm <b>flattens</b>", "<b>External intercostal muscles contract</b> and ribcage pulled <b>up/out</b>", "<b>Volume increase</b> and <b>pressure decrease</b> in thoracic cavity (below atmospheric)", "Air moves in <b>down a pressure gradient</b>"],
  "Each muscle action must be linked to the movement it causes (contracts AND flattens); describing the path air takes is not credited (ER 7401/2 Jun 2022, 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q2.3; MS 7401/2 Jun 2022 Q9.2; MS 7401/1 Jun 2020 Q5.1", 3)
C(S, "explain", "Describe how breathing out (expiration) happens.",
  "The diaphragm muscles relax and the diaphragm moves up (returns to its dome). The external intercostal muscles relax and the ribcage moves down and in (in forced expiration the internal intercostals contract). Thoracic volume decreases, pressure rises above atmospheric, and air moves out.",
  ["<b>Diaphragm relaxes</b> and moves <b>up</b>", "<b>External intercostals relax</b> and ribcage moves <b>down/in</b> (accept internal intercostals contract)", "<b>Volume decrease</b> and <b>pressure increase</b> (above atmospheric)"],
  "Saying 'chest' instead of thoracic cavity/lungs is penalised once (MS 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q9.2", 3)
C(S, "definition", "Why are the internal and external intercostal muscles described as antagonistic?",
  "They work in opposite directions: when the external intercostals contract to raise the ribcage, the internal intercostals relax; in forced expiration the internal intercostals contract to lower the ribcage while the external intercostals relax.",
  ["Act in <b>opposite directions</b>", "One <b>contracts</b> while the other <b>relaxes</b>"],
  "", "Spec 3.3.2", 2)
C(S, "definition", "Define tidal volume, breathing rate and pulmonary ventilation rate (PVR), and give the equation linking them.",
  "Tidal volume: volume of air breathed in or out in one normal breath.<br>Breathing rate: number of breaths per minute.<br>PVR: total volume of air moved into the lungs per minute.<br><b>PVR = tidal volume × breathing rate</b>",
  ["Tidal volume = <b>volume per breath</b>", "Breathing rate = <b>breaths per minute</b>", "<b>PVR = tidal volume × breathing rate</b>"],
  "", "Spec 3.3.2 (MS 2.2)", 3)
C(S, "calculation", "A person has a tidal volume of 0.50 dm<sup>3</sup> and a breathing rate of 15 breaths min<sup>−1</sup>. Calculate the PVR. Then find the tidal volume of a second person with PVR 6.0 dm<sup>3</sup> min<sup>−1</sup> and breathing rate 12 min<sup>−1</sup>.",
  "PVR = 0.50 × 15 = <b>7.5 dm<sup>3</sup> min<sup>−1</sup></b><br>Tidal volume = PVR ÷ breathing rate = 6.0 ÷ 12 = <b>0.50 dm<sup>3</sup></b>",
  ["<b>7.5 dm<sup>3</sup> min<sup>−1</sup></b>", "Rearranges to TV = PVR ÷ rate = <b>0.50 dm<sup>3</sup></b>"],
  "Keep units: PVR is a volume per minute.", "Spec 3.3.2 (MS 2.2)", 3)
C(S, "explain", "In a lung disease, air cannot be breathed out fully. Explain why this reduces the removal of carbon dioxide from the blood.",
  "Less carbon dioxide is exhaled, so more stays in the alveoli. This reduces the concentration (diffusion) gradient between blood and alveolar air, so less carbon dioxide diffuses out of the blood.",
  ["<b>Less CO<sub>2</sub> exhaled</b> OR more CO<sub>2</sub> remains in lungs", "<b>Reduced diffusion/concentration gradient</b> (blood to alveoli)", "<b>Less CO<sub>2</sub> moves out of blood</b>"],
  "", "MS 7401/2 Jun 2021 Q2.3", 2)
C(S, "explain", "In emphysema the walls of alveoli break down and lose elastic tissue. Explain how this affects gas exchange and breathing.",
  "Fewer, larger air spaces give a smaller surface area, so less oxygen diffuses into the blood. Loss of elastic tissue means the lungs do not recoil, so less air is exhaled and the concentration gradient is reduced.",
  ["<b>Reduced surface area</b> for diffusion", "Less <b>elastic recoil</b>, so less air exhaled", "<b>Reduced concentration gradient</b>"],
  "", "Spec 3.3.2 (lung disease data)", 2)
C(S, "data", "A study finds a statistically significant positive correlation between the number of cigarettes smoked per day and lung cancer deaths. Does this prove smoking causes lung cancer? Explain.",
  "No. A correlation shows the two variables change together but not that one causes the other. Other factors (e.g. air pollution, occupation, genetics) could be involved. Evidence of causation needs controlled experiments or a known mechanism (e.g. carcinogens in tar causing mutations).",
  ["<b>Correlation is not causation</b>", "Other <b>factors/variables</b> may be involved", "Causal link needs <b>controlled experiment</b> / mechanism"],
  "", "Spec 3.3.2 (correlations and causal relationships)", 3)
C(S, "data", "A table gives the P value for the link between several risk factors and asthma. For obesity P < 0.001; for burning wood indoors P = 0.30. What can you conclude?",
  "Obesity: P is below 0.05, so the link with asthma is (highly) significant; there is a less than 0.1% probability it is due to chance. Burning wood: P is above 0.05, so the link is not significant; it may be due to chance.",
  ["Link with obesity is <b>(statistically) significant</b>", "Link with burning wood is <b>not significant</b> OR <b>may be due to chance</b>"],
  "Saying 'the results are significant' is rejected: say the LINK or DIFFERENCE is significant (MS 7401/1 Jun 2020, ER Nov 2020).", "MS 7401/1 Jun 2020 Q5.4; ER 2020", 2)
C(S, "data", "Explain how scientists used epidemiological data on smoking to support laws restricting smoking (e.g. bans in public places).",
  "Large studies of many people in different countries consistently showed that smokers (and people exposed to second-hand smoke) had higher rates of lung cancer and heart disease, with risk rising with the amount smoked. Lab work showed tar contains carcinogens, giving a mechanism. The consistent, large-scale evidence led governments to restrict smoking to protect the public.",
  ["<b>Large samples</b>, consistent results", "Risk <b>increases with amount smoked</b>", "<b>Mechanism</b> (carcinogens) supports cause", "Evidence used to justify <b>statutory restrictions</b>"],
  "", "Spec 3.3.2 (evaluate data leading to statutory restrictions)", 1)
C(S, "data", "A spirometer gives FEV<sub>1</sub> (volume exhaled in the first second) and FVC (total volume forcibly exhaled). What does a low FEV<sub>1</sub>/FVC ratio suggest?",
  "Air cannot be breathed out quickly, suggesting the airways are narrowed or obstructed (e.g. asthma or emphysema), so ventilation and gas exchange are reduced.",
  ["Airways <b>narrowed/obstructed</b>", "<b>Less air exhaled per second</b>"],
  "", "MS 7401/2 Jun 2021 Q2.2 (data)", 1)
C(S, "explain", "Why are the gas exchange surfaces of mammals inside the body?",
  "Gas exchange surfaces are moist and permeable, so if exposed they would lose a lot of water by evaporation. Being internal reduces water loss (and protects the delicate surface).",
  ["Moist surfaces would <b>lose water</b> by evaporation", "Internal position <b>reduces water loss</b>"],
  "", "Spec 3.3.2", 1)
C(S, "practical", "During a dissection of fish gills, what observations show the adaptations for gas exchange?",
  "Many gill filaments stacked on each gill arch; filaments feel feathery because they carry many lamellae; the lamellae are red because of a dense blood supply (capillaries). Under a hand lens or microscope the thin lamellae can be seen.",
  ["Many <b>filaments</b> and <b>lamellae</b> (large surface area)", "Red: rich <b>blood supply</b>"],
  "", "Spec 3.3.2 (AT j dissection)", 1, "gills")
C(S, "explain", "Explain why a fish dies quickly when taken out of water, even though air contains more oxygen than water.",
  "Without water to support them, the gill lamellae stick together and collapse. The surface area for gas exchange falls greatly, so too little oxygen diffuses into the blood.",
  ["Lamellae <b>stick together/collapse</b>", "<b>Surface area reduced</b>"],
  "", "Spec 3.3.2", 1)
C(S, "explain", "A worm has gills on some body segments. Oxygen partial pressure in seawater is much higher than in its blood. Explain how oxygen enters its blood and why most enters at the gills.",
  "Oxygen enters by diffusion, down a partial pressure (concentration) gradient from seawater to blood. Most enters across the gills because they provide a larger surface area for diffusion.",
  ["Enters by <b>diffusion</b>", "<b>Down a concentration gradient</b> (high to low pO<sub>2</sub>)", "Gills give a <b>larger surface area</b>"],
  "Facilitated diffusion and 'along' a gradient were rejected; many confused pO<sub>2</sub> with water potential and wrote about osmosis (ER 7401/1 Jun 2022).", "MS 7401/1 Jun 2022 Q4.1; ER 2022", 2)

# ---------------- 3.3.3 Digestion and absorption ----------------
S = "3.3.3"
C(S, "definition", "What is meant by digestion?",
  "The hydrolysis of large (insoluble) biological molecules into smaller (soluble) molecules that can be absorbed across cell membranes.",
  ["<b>Hydrolysis</b>", "Large molecules into <b>smaller molecules</b> that can be <b>absorbed</b>"],
  "", "Spec 3.3.3", 2)
C(S, "recall", "Describe the digestion of starch in mammals.",
  "Amylase (from salivary glands and pancreas) hydrolyses glycosidic bonds in starch to produce maltose. Maltase, a membrane-bound disaccharidase on the ileum epithelium, hydrolyses maltose into α-glucose.",
  ["<b>Amylase</b> hydrolyses starch", "To <b>maltose</b>", "<b>Membrane-bound</b> disaccharidase (<b>maltase</b>)", "Hydrolyses maltose to <b>glucose</b> (glycosidic bonds)"],
  "Few students gave maltose as the product of amylase; 'breakdown' or 'digestion' is weaker than 'hydrolysis' (ER 7401/2 Nov 2020).", "MS 7401/2 Jun 2021 Q5.1; ER 7401/2 Nov 2020 Q5.4", 3)
C(S, "recall", "Name the membrane-bound disaccharidases and the products of each.",
  "Maltase: maltose → glucose + glucose.<br>Sucrase: sucrose → glucose + fructose.<br>Lactase: lactose → glucose + galactose.",
  ["<b>Maltase</b>: glucose", "<b>Sucrase</b>: glucose + fructose", "<b>Lactase</b>: glucose + galactose"],
  "", "Spec 3.3.3", 2)
C(S, "explain", "Suggest an advantage of disaccharidases being bound to the cell-surface membrane of ileum epithelial cells.",
  "Monosaccharides are produced right next to the co-transport carrier proteins, so they are absorbed straight away and a high concentration is kept at the membrane.",
  ["Products formed <b>close to carrier proteins</b>", "<b>Rapid absorption</b>"],
  "", "Spec 3.3.3", 1)
C(S, "recall", "Describe the digestion of proteins by the three types of peptidase.",
  "All hydrolyse peptide bonds. Endopeptidases hydrolyse peptide bonds in the middle of a polypeptide, giving shorter polypeptides. Exopeptidases hydrolyse peptide bonds at the ends, removing single amino acids (or dipeptides). Membrane-bound dipeptidases hydrolyse the bond in a dipeptide, giving two amino acids.",
  ["<b>Hydrolysis of peptide bonds</b>", "<b>Endopeptidase</b> acts in the <b>middle</b> of polypeptide (shorter polypeptides, more ends)", "<b>Exopeptidase</b> acts at the <b>end</b> (amino acids/dipeptides)", "<b>Dipeptidase</b> acts on a <b>dipeptide</b>, producing amino acids"],
  "Good answers lost marks by never saying 'hydrolysis of peptide bonds'; wrong products (e.g. 'endopeptidase produces dipeptides') and invented names like 'exodipeptidase' were rejected (MS and ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q1.1; ER 2019; MS 7402/1 Jun 2023", 3)
C(S, "explain", "Explain why the action of endopeptidases speeds up protein digestion by exopeptidases.",
  "Endopeptidases cut polypeptides into many shorter chains, which creates more ends for exopeptidases to act on.",
  ["Produces <b>more ends</b>", "<b>More sites</b> for exopeptidase action"],
  "", "MS 7401/2 Jun 2019 Q1.1 (MP 2)", 2)
C(S, "recall", "Describe the roles of lipase and bile salts in the digestion of lipids.",
  "Bile salts emulsify lipids into small droplets, increasing the surface area for lipase. Lipase hydrolyses the ester bonds in triglycerides, producing monoglycerides and fatty acids. Bile salts also form micelles with these products.",
  ["Bile salts <b>emulsify</b> lipids", "<b>Increase surface area</b> for lipase", "<b>Lipase hydrolyses ester bonds</b> (triglycerides → monoglycerides + fatty acids)", "Bile salts form <b>micelles</b>"],
  "Bile salts do not digest lipids or 'emulsify them into fatty acids and glycerol'; 'neutralise' is ignored (ER 7401/2 Jun 2023).", "MS 7401/2 Jun 2023 Q6.2; ER 2023", 3)
C(S, "definition", "What is meant by the hydrolysis of a triglyceride?",
  "Breaking the ester bonds between glycerol and fatty acids by the addition of water.",
  ["Breaking <b>ester bonds</b>", "By <b>addition of water</b>"],
  "Answers naming hydrogen or glycosidic bonds were wrong (ER 7401/2 Jun 2023).", "MS 7401/2 Jun 2023 Q6.1; ER 2023", 2)
C(S, "explain", "Give the advantage of (a) lipid droplet formation and (b) micelle formation during lipid digestion.",
  "(a) Droplets increase the surface area for lipase, so hydrolysis of triglycerides is faster.<br>(b) Micelles carry fatty acids and monoglycerides to the membrane of the epithelial cells for absorption.",
  ["Droplets <b>increase surface area</b> for lipase", "<b>Faster hydrolysis</b> of lipids", "Micelles <b>carry fatty acids and monoglycerides to the membrane</b>"],
  "Students lumped droplets and micelles together; 'easier digestion' does not mean faster; 'micelles increase surface area' is rejected (MS and ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q3.2; ER 2017", 2)
C(S, "explain", "Describe the role of micelles in the absorption of lipids and what happens inside the epithelial cell.",
  "Micelles contain bile salts, fatty acids and monoglycerides. They make fatty acids and monoglycerides more soluble and carry them to the epithelial cell lining, keeping a high concentration there. Fatty acids and monoglycerides are absorbed by diffusion (they are lipid-soluble). Inside the cell, triglycerides are re-formed (smooth ER), combined with proteins in the Golgi to form chylomicrons, and released by exocytosis (vesicles) into the lacteal.",
  ["Micelles contain <b>bile salts and fatty acids/monoglycerides</b>", "Make them <b>more soluble</b> OR carry them to the lining OR keep a high concentration there", "Fatty acids/monoglycerides absorbed by <b>diffusion</b>", "<b>Triglycerides re-formed</b> in cells", "<b>Vesicles</b> move to cell membrane (exocytosis)"],
  "Facilitated diffusion is rejected; micelles themselves are not absorbed (MS 7401/2 Jun 2020 Q9.1). Only 30% scored any mark here (ER 2020).", "MS 7401/2 Jun 2020 Q9.1; ER 2020", 3)
C(S, "explain", "Describe the role of the Golgi apparatus in processing absorbed lipids in ileum epithelial cells.",
  "The Golgi modifies the triglycerides, combines them with proteins to form lipoproteins (chylomicrons) and packages them into vesicles for release by exocytosis.",
  ["<b>Golgi</b> apparatus", "<b>Modifies/processes triglycerides</b>", "<b>Combines triglycerides with proteins</b>", "Packaged into <b>vesicles</b> / exocytosis"],
  "Generic 'packages and processes proteins' was not credited: it is about triglycerides; 'synthesises triglycerides' rejected (ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q3.3; ER 2017", 2)
C(S, "explain", "Describe how glucose is absorbed from the lumen of the ileum by co-transport.",
  "Sodium ions are actively transported out of the epithelial cell into the blood (Na<sup>+</sup>/K<sup>+</sup> pump, using ATP). This creates a sodium ion concentration gradient, lower inside the cell. Sodium ions diffuse into the cell from the lumen through a co-transporter protein, carrying glucose with them against its concentration gradient. Glucose then moves into the blood by facilitated diffusion.",
  ["Sodium ions <b>actively transported out</b> of cell into blood", "Creates a <b>sodium ion concentration/diffusion gradient</b>", "Na<sup>+</sup> and glucose enter by <b>co-transport</b> (carrier protein)", "Glucose leaves into blood by <b>facilitated diffusion</b>"],
  "Write 'sodium ions', not just 'sodium' (max 1 if ions not mentioned). Weak answers just said glucose is actively transported (MS and ER 7401/1 Jun 2022).", "MS 7401/1 Jun 2022 Q1.2; MS 7401/2 Jun 2019 Q9.1; ER 2022", 3)
C(S, "explain", "Explain how amino acids are absorbed in the ileum, including when their concentration in the lumen is high.",
  "When the lumen concentration is higher, amino acids enter by facilitated diffusion. Otherwise they are co-transported with sodium ions: sodium ions are actively transported from the cell into the blood, creating a sodium ion gradient, so Na<sup>+</sup> diffuses in carrying amino acids. Amino acids pass into the blood by facilitated diffusion.",
  ["<b>Facilitated diffusion</b> into cell when lumen concentration higher", "<b>Co-transport</b>", "Sodium ions <b>actively transported</b> from cell to blood", "<b>Sodium ion concentration gradient</b>", "<b>Facilitated diffusion</b> of amino acids into blood"],
  "Answers that described digestion when asked about absorption wasted time (ER 7401/1 Jun 2022).", "MS 7401/1 Jun 2022 Q1.2; ER 2022", 3)
C(S, "explain", "Explain how the epithelial cells lining the ileum are adapted for absorption.",
  "Microvilli increase the surface area for diffusion, facilitated diffusion and co-transport, and for more carrier and channel proteins. Many mitochondria release ATP for active transport (of sodium ions out of the cell).",
  ["<b>Microvilli increase surface area</b> for diffusion/co-transport OR for more <b>carrier/channel proteins</b>", "Many <b>mitochondria</b> release ATP for <b>active transport</b>"],
  "Microvilli are on single cells, so 'thin walls' or 'one cell thick' (features of villi) was a common confusion. A description without the explanation scores nothing (ER 7401/2 Jun 2022: 72% scored zero).", "MS 7401/2 Jun 2022 Q3.1; ER 2022", 3)
C(S, "recall", "How are villi adapted for absorption?",
  "Villi increase the surface area; they have a thin epithelium (one cell thick) so a short diffusion distance; a rich capillary network carries absorbed products away, keeping a concentration gradient; a lacteal absorbs lipids (chylomicrons).",
  ["<b>Large surface area</b>", "<b>Thin epithelium</b> (short diffusion pathway)", "<b>Capillary network</b> maintains gradient", "<b>Lacteal</b> for lipids"],
  "Do not mix villi (folds of the wall) with microvilli (folds of the cell membrane) (ER 7401/2 Jun 2022).", "Spec 3.3.3; ER 7401/2 Jun 2022", 2)
C(S, "calculation", "A microvillus is modelled as a cylinder 1.0 µm long and 0.1 µm in diameter. Ignoring the ends, calculate its surface area (curved surface = π × diameter × length).",
  "SA = π × 0.1 × 1.0 = <b>0.31 µm<sup>2</sup></b>",
  ["Uses π × d × L", "<b>0.31 µm<sup>2</sup></b>"],
  "If told to use π = 3.14, use it; show working so a method mark can be given (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q3.2 (skill)", 1)
C(S, "practical", "Describe how to test a sample for maltose (a reducing sugar) produced when amylase digests starch.",
  "Add Benedict's solution to the sample and heat in a boiling water bath. A green, orange or red (brick-red) precipitate shows a reducing sugar such as maltose is present.",
  ["<b>Heat with Benedict's</b> solution (water bath)", "<b>Green/orange/red</b> precipitate"],
  "Describing the non-reducing sugar test is rejected here (MS 7401/2 Jun 2021).", "MS 7401/2 Jun 2021 Q5.3", 2)
C(S, "practical", "In an amylase experiment, tube E has boiled amylase with starch and tube F has water with starch. Explain the purpose of each control.",
  "E: boiled amylase is denatured, showing that active (not denatured) enzyme is needed for starch hydrolysis.<br>F: shows that water alone does not hydrolyse starch, so amylase causes the hydrolysis.",
  ["(E) amylase is <b>denatured</b>", "(F) <b>amylase needed</b> for starch hydrolysis OR <b>water alone does not</b> hydrolyse starch"],
  "'It is a control' with no explanation is ignored (MS 7401/2 Jun 2021).", "MS 7401/2 Jun 2021 Q5.2", 2)
C(S, "practical", "Describe how Visking tubing can be used as a model of digestion and absorption in the gut.",
  "Put starch and amylase inside Visking tubing (the 'gut') and stand it in water (the 'blood') at 37 °C. Test the water at intervals: Benedict's turns positive as maltose diffuses out, but iodine stays negative because starch molecules are too large to pass through.",
  ["Starch + amylase inside tubing; water outside", "Test outside for <b>reducing sugar</b> (positive) and <b>starch</b> (negative)", "Small products <b>diffuse</b> through; starch too large"],
  "", "Spec 3.3.3 (PS 1.1)", 1)
C(S, "data", "A bar chart shows mean percentage of protein absorbed by rabbits fed diets with different protein content. The ± 2 SD bars all overlap. What can you conclude?",
  "There is no significant difference in percentage of protein absorbed because the ± 2 SDs overlap. So the mean percentage absorbed is not affected by the percentage of protein in the diet (over this range; a wider range should be tested).",
  ["<b>No significant difference</b>", "Because <b>(± 2) SDs overlap</b>", "Mean % absorbed <b>not affected</b> by % in diet", "Only a <b>small range</b> tested"],
  "Many ignored the error bars and described a trend, then contradicted themselves (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q1.2; ER 2019", 2)
C(S, "explain", "A drug inhibits amylase in the gut. Explain how it would affect carbohydrate absorption.",
  "Less starch is hydrolysed to maltose, so less glucose is produced and absorbed; more starch is egested in faeces.",
  ["<b>Less hydrolysis of starch</b>", "To <b>maltose</b>", "<b>Less absorption</b> of glucose OR more egested"],
  "Use 'hydrolysis' and name maltose; vague 'less digestion' rarely scored (ER 7401/2 Nov 2020).", "MS 7401/2 Jun 2020 Q5.4; ER 2020", 2)

# ---------------- 3.3.4.1 Mass transport in animals ----------------
S = "3.3.4.1"
C(S, "recall", "Describe the structure of a haemoglobin molecule.",
  "A protein with quaternary structure: four polypeptide chains (two α and two β), each with a haem group containing an iron ion (Fe<sup>2+</sup>). Each haem binds one oxygen molecule, so one haemoglobin carries four O<sub>2</sub>.",
  ["<b>Quaternary</b> structure / <b>four polypeptides</b>", "Each has a <b>haem</b> group with <b>Fe<sup>2+</sup></b>", "Carries <b>four</b> oxygen molecules"],
  "", "Spec 3.3.4.1", 3, "haemoglobin")
C(S, "explain", "Explain why iron ions are needed for oxygen transport.",
  "Iron ions are charged and form part of the haem group of haemoglobin, so oxygen can bind (associate) to haemoglobin, forming oxyhaemoglobin, and be transported.",
  ["Fe is <b>part of haem</b>(oglobin) OR is charged", "(So) <b>binds/associates</b> with oxygen OR forms oxyhaemoglobin"],
  "Oxygen BINDS to haemoglobin; do not say it 'bonds'. Associating oxygen with red blood cells only was not enough (ER 7401/1 Jun 2022, ER 7401/2 Jun 2019).", "MS 7401/1 Jun 2022 Q6.1; MS 7401/2 Jun 2019 Q9.1; ER 2022", 2)
C(S, "explain", "Explain how haemoglobin loads oxygen in the lungs and unloads it in respiring tissues.",
  "In the lungs pO<sub>2</sub> is high, so haemoglobin has a high affinity and loads (associates with) oxygen, forming oxyhaemoglobin. In respiring tissues pO<sub>2</sub> is low (and CO<sub>2</sub> high), so haemoglobin has a lower affinity and unloads (dissociates) oxygen.",
  ["<b>High pO<sub>2</sub></b> in lungs: <b>loads/associates</b>", "<b>Low pO<sub>2</sub></b> in tissues: <b>unloads/dissociates</b>", "Affinity changes with pO<sub>2</sub> (and CO<sub>2</sub>)"],
  "", "Spec 3.3.4.1", 3)
C(S, "explain", "Explain the S-shape (sigmoid) of the oxyhaemoglobin dissociation curve.",
  "At low pO<sub>2</sub> the first oxygen binds with difficulty, so the curve is shallow. Binding of the first oxygen changes the tertiary/quaternary shape of haemoglobin, making it easier for further oxygen molecules to bind (cooperative binding), so the curve becomes steep. At high pO<sub>2</sub> most sites are full, so it levels off.",
  ["First O<sub>2</sub> binds with <b>difficulty</b> (shallow start)", "Binding <b>changes the shape</b> (tertiary/quaternary) of haemoglobin", "<b>Easier</b> for further O<sub>2</sub> to bind: <b>cooperative binding</b> (steep)", "Levels off when nearly <b>saturated</b>"],
  "", "Spec 3.3.4.1", 3)
C(S, "explain", "Explain the Bohr effect.",
  "A higher concentration of carbon dioxide (e.g. in respiring tissue) lowers blood pH (more acidic). This decreases haemoglobin's affinity for oxygen, so more oxygen dissociates (unloads) at any pO<sub>2</sub>. The dissociation curve shifts to the right.",
  ["CO<sub>2</sub> <b>increases oxygen dissociation/unloading</b> OR <b>decreases haemoglobin's affinity</b> for O<sub>2</sub>", "By <b>decreasing (blood) pH</b> / increasing acidity", "Curve <b>shifts right</b>"],
  "Reject any reference to an 'active site'. Examiners flagged 'carbon dioxide binds to haemoglobin' as a misconception in these answers: explain the effect through pH; link the change to pH, not to rate of respiration; a LEFT shift means HIGHER affinity (MS and ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q2.1; ER 2019", 3)
C(S, "explain", "Explain why the Bohr effect is an advantage during exercise.",
  "Exercising muscles respire faster and produce more CO<sub>2</sub>, which lowers blood pH. Haemoglobin's affinity for oxygen decreases, so more oxygen is unloaded to the muscles for aerobic respiration.",
  ["<b>More respiration</b> so <b>more CO<sub>2</sub></b>", "<b>Lower pH</b> so <b>lower affinity</b>", "<b>More O<sub>2</sub> unloaded</b> to muscles"],
  "", "Spec 3.3.4.1; ER 7401/2 Jun 2019", 3)
C(S, "explain", "Explain why the Bohr effect helps haemoglobin load oxygen in the lungs.",
  "In the lungs carbon dioxide diffuses out of the blood, so blood pH rises. Haemoglobin's affinity for oxygen increases and the curve shifts left, so more oxygen is loaded.",
  ["CO<sub>2</sub> <b>removed</b> in lungs", "<b>pH rises</b>, so <b>affinity increases</b>", "<b>More O<sub>2</sub> loaded</b>"],
  "", "Spec 3.3.4.1", 2)
C(S, "data", "An animal living in a low-oxygen environment (e.g. a lugworm in mud, or a llama at altitude) has a dissociation curve to the LEFT of human haemoglobin. Explain the advantage.",
  "Its haemoglobin has a higher affinity for oxygen, so it is more saturated (loads more oxygen) at the low pO<sub>2</sub> of its environment, supplying enough oxygen for respiration.",
  ["<b>Higher affinity</b> for oxygen", "<b>Loads/associates more oxygen at low pO<sub>2</sub></b>", "Enough O<sub>2</sub> for <b>respiration</b>"],
  "", "Spec 3.3.4.1 (different haemoglobins)", 3)
C(S, "data", "A mouse's haemoglobin dissociation curve is to the RIGHT of a horse's. Explain how this suits the mouse.",
  "Mouse haemoglobin has a lower affinity for oxygen, so it is less saturated at the pO<sub>2</sub> in tissues and more oxygen dissociates (is unloaded) for its high rate of respiration (high metabolic rate due to large SA:V).",
  ["<b>Lower affinity</b> for oxygen (less saturated at tissue pO<sub>2</sub>)", "<b>More oxygen unloaded/dissociated</b> for respiration", "High metabolic rate (large SA:V, more heat loss)"],
  "Reject 'oxygen loaded more readily' for a right-shifted curve (MS 7402/1 Jun 2019).", "MS 7402/1 Jun 2019 Q9.3; Q9.4", 3)
C(S, "explain", "Fetal haemoglobin has a higher affinity for oxygen than adult haemoglobin. Explain why this is important.",
  "At the placenta the pO<sub>2</sub> is low. Fetal haemoglobin has a higher affinity, so it can load oxygen at this low pO<sub>2</sub> while the mother's haemoglobin unloads, so oxygen moves from mother to fetus.",
  ["<b>Higher affinity</b> than maternal haemoglobin", "Loads O<sub>2</sub> at the <b>low pO<sub>2</sub> at the placenta</b>", "Mother's Hb <b>unloads</b> to fetus"],
  "", "Spec 3.3.4.1; MS 7401/1 Jun 2022 Q9.1 (context)", 2)
C(S, "explain", "Myoglobin in seal muscle has a higher affinity for oxygen than haemoglobin. Explain how this helps seals dive for long periods.",
  "Myoglobin dissociates oxygen less readily (holds it at lower pO<sub>2</sub>), so it acts as an oxygen store in muscle. It releases oxygen when pO<sub>2</sub> is very low (after haemoglobin has unloaded), allowing aerobic respiration during the dive and delaying anaerobic respiration/lactate.",
  ["<b>Higher affinity</b> OR dissociates oxygen <b>less readily</b>", "Acts as an <b>oxygen store</b> OR allows <b>aerobic respiration</b> at low pO<sub>2</sub> OR <b>delays anaerobic respiration</b>"],
  "Talk about the affinity of the myoglobin, not 'the seal's affinity' (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q2.2; ER 2019", 2)
C(S, "calculation", "Blood is 97% saturated with oxygen in the lungs and 25% saturated in a muscle. Fully saturated blood carries 20.0 cm<sup>3</sup> O<sub>2</sub> per 100 cm<sup>3</sup>. Calculate the volume of oxygen unloaded per 100 cm<sup>3</sup> of blood.",
  "Percentage unloaded = 97 − 25 = 72%<br>72% × 20.0 = <b>14.4 cm<sup>3</sup></b> per 100 cm<sup>3</sup> blood",
  ["Difference = <b>72%</b>", "<b>14.4 cm<sup>3</sup></b>"],
  "Read saturation values carefully from the y-axis at the stated pO<sub>2</sub> values.", "Spec 3.3.4.1 (data)", 2)
C(S, "recall", "What is meant by 'haemoglobins are a group of chemically similar molecules'?",
  "Different organisms have different types of haemoglobin with slightly different amino acid sequences (and so shapes), giving different oxygen affinities suited to their environment and metabolic rate.",
  ["Different <b>amino acid sequences</b>/structures", "<b>Different affinities</b> for oxygen", "Suited to environment / activity"],
  "", "Spec 3.3.4.1", 2)
C(S, "recall", "Name the blood vessels entering and leaving the heart, lungs and kidneys.",
  "Heart: vena cava (in, to right atrium), aorta (out, from left ventricle), pulmonary artery (out, from right ventricle), pulmonary vein (in, to left atrium), coronary arteries (supply heart muscle).<br>Lungs: pulmonary artery (in), pulmonary vein (out).<br>Kidneys: renal artery (in), renal vein (out).",
  ["<b>Vena cava, aorta, pulmonary artery, pulmonary vein</b>", "<b>Coronary arteries</b>", "<b>Renal artery, renal vein</b>"],
  "", "Spec 3.3.4.1 (names required)", 3)
C(S, "recall", "Give the route of blood from a kidney to the lungs.",
  "Renal vein → vena cava → right atrium → right ventricle → pulmonary artery → lungs.",
  ["<b>Renal vein</b>", "<b>Vena cava to right atrium</b>", "<b>Right ventricle to pulmonary artery</b>"],
  "", "MS 7401/1 Jun 2022 Q6.1", 3)
C(S, "recall", "What is the function of the coronary arteries, and what happens if one is blocked?",
  "They carry oxygenated blood (with glucose) to the heart muscle. If one is blocked, part of the heart muscle receives too little oxygen, cannot respire aerobically and may die (myocardial infarction, heart attack).",
  ["Supply <b>heart muscle</b> with oxygenated blood", "Blockage: less O<sub>2</sub>, less aerobic respiration, muscle <b>dies</b> (heart attack)"],
  "", "Spec 3.3.4.1", 2)
C(S, "explain", "Mammals have a double circulation. Explain the advantage over the single circulation of a fish.",
  "Blood returns to the heart after passing through the lungs, so it can be pumped again at high pressure to the body. This gives rapid delivery of oxygen to respiring tissues, and the lungs receive blood at lower pressure. Oxygenated and deoxygenated blood are kept separate.",
  ["Blood <b>returns to heart</b> after the lungs", "Pumped at <b>high pressure</b> to the body (rapid delivery)", "<b>Oxygenated and deoxygenated</b> blood kept separate"],
  "", "MS 7402/1 Jun 2022 Q8.4; Spec 3.3.4.1", 2)
C(S, "explain", "Explain why the wall of the left ventricle is thicker than the wall of the right ventricle.",
  "The left ventricle has more (cardiac) muscle, so it contracts with more force and produces a higher pressure, pumping blood all around the body. The right ventricle pumps only to the nearby lungs at lower pressure (which also avoids damaging lung capillaries).",
  ["<b>More muscle</b>", "<b>Higher pressure</b> / stronger contraction", "Pumps blood to the <b>whole body</b> (right side only to lungs)"],
  "", "Spec 3.3.4.1", 3)
C(S, "explain", "Explain how heart valves open and close.",
  "Valves are moved by pressure differences. Atrioventricular valves open when pressure in the atrium is higher than in the ventricle and close when ventricular pressure is higher. Semilunar valves open when ventricular pressure is higher than in the artery and close when arterial pressure is higher. Closing prevents backflow.",
  ["Valves move due to <b>pressure differences</b>", "AV valves <b>open when atrial pressure > ventricular</b>; close when ventricular > atrial", "Semilunar valves <b>open when ventricular > arterial</b>; close when arterial > ventricular", "<b>Prevent backflow</b>"],
  "Answers about valve size instead of whether valves are open or closed scored little (ER 7401/2 Nov 2020).", "Spec 3.3.4.1; ER 7401/2 Nov 2020 Q3.2", 3)
C(S, "recall", "Describe what happens during atrial systole, ventricular systole and diastole.",
  "Atrial systole: atria contract, ventricles relaxed, AV valves open, blood pushed into ventricles.<br>Ventricular systole: ventricles contract, pressure rises, AV valves close, semilunar valves open, blood forced into aorta and pulmonary artery.<br>Diastole: atria and ventricles relax, semilunar valves close, blood returns from veins into the atria (and passively into ventricles).",
  ["Atrial systole: <b>atria contract</b>, blood into ventricles", "Ventricular systole: <b>AV valves close, semilunar valves open</b>", "Diastole: <b>muscle relaxed</b>, semilunar valves close, chambers fill"],
  "", "Spec 3.3.4.1", 3)
C(S, "data", "On a graph of pressure in the left atrium, left ventricle and aorta during one cardiac cycle, how do you identify when the AV valve closes and when the semilunar valve opens?",
  "AV valve closes where ventricular pressure first rises above atrial pressure (lines cross). Semilunar valve opens where ventricular pressure rises above aortic pressure. Semilunar valve closes where ventricular pressure falls below aortic pressure. AV valve opens where ventricular pressure falls below atrial pressure.",
  ["AV closes: <b>ventricle > atrium</b>", "SL opens: <b>ventricle > aorta</b>", "SL closes: <b>ventricle < aorta</b>", "AV opens: <b>ventricle < atrium</b>"],
  "An unfamiliar graph layout caused 55% to score zero; always ask which pressure is higher on each side of the valve (ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q4.1; ER 2017", 3)
C(S, "data", "A pressure graph shows a point where blood flows from the atria into the ventricles while there is no blood flow into the arteries. Explain what is happening in the ventricles, arteries and atria.",
  "Ventricular muscle is relaxed and the semilunar valves are closed, so no blood flows into or back from the arteries (the arteries have recoiled). The atria are contracting, pushing blood through the open AV valves into the ventricles.",
  ["<b>Ventricles relaxed</b> OR arteries recoiled", "<b>No backflow</b> / no blood movement in arteries", "<b>Atria contracted</b>", "<b>Blood moves from atria into ventricles</b>"],
  "", "MS 7401/2 Jun 2020 Q3.2; ER 2020", 2)
C(S, "calculation", "One cardiac cycle lasts 0.80 s. Left ventricle volume is 130 cm<sup>3</sup> at the end of filling and 55 cm<sup>3</sup> after contraction. Calculate heart rate, stroke volume and cardiac output.",
  "Heart rate = 60 ÷ 0.80 = 75 beats min<sup>−1</sup><br>Stroke volume = 130 − 55 = 75 cm<sup>3</sup><br>Cardiac output = 75 × 75 = <b>5625 cm<sup>3</sup> min<sup>−1</sup></b> (5.6 dm<sup>3</sup> min<sup>−1</sup>)",
  ["Heart rate = <b>60 ÷ cycle time</b> = 75", "Stroke volume = <b>75 cm<sup>3</sup></b>", "<b>CO = SV × HR</b> = 5625 cm<sup>3</sup> min<sup>−1</sup>"],
  "Over half scored zero on this type in 2017, adding and dividing numbers at random; read volumes and times carefully from the graph (ER 7401/1 Jun 2017, 7401/2 Jun 2022).", "MS 7401/1 Jun 2017 Q4.2; MS 7401/2 Jun 2022 Q6.2; ER 2017, 2022", 3)
C(S, "calculation", "Cardiac output is 5.2 dm<sup>3</sup> min<sup>−1</sup> and heart rate is 65 beats min<sup>−1</sup>. Calculate stroke volume in cm<sup>3</sup>.",
  "SV = CO ÷ HR = 5200 cm<sup>3</sup> ÷ 65 = <b>80 cm<sup>3</sup></b>",
  ["Converts 5.2 dm<sup>3</sup> to <b>5200 cm<sup>3</sup></b>", "<b>SV = CO ÷ HR</b> = 80 cm<sup>3</sup>"],
  "Round to the significant figures asked; in Nov 2020 over half lost a mark by not giving 2 s.f. (ER 7401/2 Nov 2020).", "Spec 3.3.4.1 (MS 2.2); ER 7401/2 Nov 2020 Q3.4", 3)
C(S, "data", "Cardiac output rises from rest to moderate exercise and again from moderate to intense exercise. Stroke volume rises from rest to moderate but then stays constant. Explain the increases in cardiac output.",
  "Rest to moderate: both stroke volume and heart rate increase. Moderate to intense: only heart rate increases (stroke volume has reached its maximum). Cardiac output = stroke volume × heart rate.",
  ["(Rest to moderate) <b>increased stroke volume and heart rate</b>", "(Moderate to intense) <b>increased heart rate</b> only"],
  "Writing about more respiration needing more oxygen was irrelevant (ER 7401/2 Jun 2023).", "MS 7401/2 Jun 2023 Q4.2; ER 2023", 2)
C(S, "explain", "Explain how the structure of an artery is related to its function.",
  "Thick muscular wall withstands high pressure without bursting and can constrict. Elastic tissue stretches when the ventricle contracts and recoils in diastole, maintaining (smoothing) high pressure and blood flow. Smooth endothelium reduces friction. Relatively narrow lumen maintains pressure.",
  ["<b>Thick wall</b>/muscle withstands <b>high pressure</b>", "<b>Elastic tissue stretches and recoils</b>", "<b>Maintains/smooths pressure</b> and flow", "<b>Smooth endothelium</b> reduces friction"],
  "", "Spec 3.3.4.1", 3)
C(S, "explain", "Explain how arterioles reduce the blood flow into capillaries.",
  "The smooth (circular) muscle in the arteriole wall contracts, constricting (narrowing) the lumen, so less blood flows to the capillaries.",
  ["<b>Muscle contracts</b>", "<b>Constricts/narrows</b> the arteriole lumen"],
  "Arterioles do not have valves; most students did not know the role of muscle in arteriole walls (ER 7401/2 Nov 2020).", "MS 7401/2 Jun 2020 Q3.1; ER 2020", 3)
C(S, "explain", "During exercise, blood flow to skeletal muscle increases. Explain how arterioles cause this.",
  "Smooth muscle in the walls of arterioles supplying the muscle relaxes. This causes vasodilation (widens the lumen), increasing blood flow.",
  ["<b>Arteriole</b>", "(Circular/smooth) <b>muscle relaxes</b>", "<b>Vasodilation</b> / widens lumen so <b>increases blood flow</b>"],
  "Writing about constricting to increase pressure or diverting blood elsewhere was not credited (ER 7401/2 Jun 2023).", "MS 7401/2 Jun 2023 Q4.3; ER 2023", 2)
C(S, "explain", "Explain how the structure of a vein is related to its function.",
  "Blood is at low pressure, so the wall is thin with little muscle and elastic tissue. The wide lumen reduces resistance to flow. Valves prevent backflow of blood. Contraction of surrounding skeletal muscles squeezes veins to push blood back to the heart.",
  ["<b>Wide lumen</b>", "<b>Thin wall</b> / little muscle (low pressure)", "<b>Valves prevent backflow</b>"],
  "", "Spec 3.3.4.1; MS 7401/1 Jun 2022 Q6.2", 3)
C(S, "data", "In a micrograph of a blood vessel, what features identify it as a vein rather than an artery?",
  "A wider lumen and a thinner wall (relative to the lumen), with little muscle and elastic tissue.",
  ["<b>Vein</b>", "<b>Wider lumen</b> OR <b>thinner wall</b>"],
  "", "MS 7401/1 Jun 2022 Q6.2", 2)
C(S, "recall", "In which blood vessel is the blood pressure lowest?",
  "The vena cava (blood pressure falls continuously from the aorta through arteries, arterioles, capillaries and veins).",
  ["<b>Vena cava</b>"],
  "Half of students wrongly chose capillaries (ER 7401/2 Nov 2020).", "MS 7401/2 Jun 2020 Q3.3; ER 2020", 2)
C(S, "explain", "Explain how capillaries are adapted for exchange.",
  "Walls are a single layer of flattened endothelial cells, so the diffusion pathway is short. They are highly branched (large surface area) and close to cells. Narrow lumen slows red blood cells and brings them near the wall. Gaps (pores) between endothelial cells allow tissue fluid to form.",
  ["Wall <b>one cell thick</b> (endothelium): <b>short diffusion pathway</b>", "<b>Many/branched</b>: large surface area", "<b>Narrow lumen</b>", "<b>Gaps between cells</b> let fluid out"],
  "", "Spec 3.3.4.1", 3)
C(S, "explain", "Explain how tissue fluid is formed at the arteriole end of a capillary.",
  "Contraction of the ventricles produces a high blood (hydrostatic) pressure. At the arteriole end this pressure is higher than in the tissue fluid, so it forces water and small dissolved substances (e.g. glucose, ions) out of the capillary. Large plasma proteins and cells stay in the blood.",
  ["<b>Contraction of ventricle(s)</b> produces <b>high hydrostatic pressure</b>", "<b>Forces water</b> (and dissolved substances) <b>out</b> of capillaries"],
  "'Blood', 'plasma' or 'tissue fluid' forced out is rejected: say WATER. 'The heart pumping' is not enough: say ventricles contract. 74% scored zero (MS and ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q4.3; ER 2017", 3)
C(S, "explain", "Explain how water returns from the tissue fluid to the capillary at the venule end.",
  "Plasma proteins remain in the capillary, so the blood has a lower water potential than the tissue fluid. Hydrostatic pressure has fallen (as fluid left). Water moves back into the capillary by osmosis. Excess tissue fluid is returned by the lymphatic system.",
  ["<b>(Plasma) proteins remain</b> in blood", "<b>Lower water potential</b> of blood / water potential gradient", "Water returns by <b>osmosis</b>", "Excess returns via <b>lymphatic system</b>"],
  "", "MS 7401/1 Jun 2022 Q6.3", 3)
C(S, "explain", "Suggest why a blockage of the lymphatic system causes tissue swelling.",
  "Excess tissue fluid cannot be drained (returned to the blood) by the lymph vessels, so it builds up in the tissues.",
  ["<b>Excess</b> tissue fluid <b>cannot be drained/reabsorbed</b>", "Fluid <b>builds up</b>"],
  "The idea of EXCESS fluid is essential. Many wrote about blood clots or atheroma, which is not on the spec (ER 7401/1 Jun 2017: 73% scored zero).", "MS 7401/1 Jun 2017 Q4.4; ER 2017", 2)
C(S, "explain", "Explain why high blood pressure leads to an accumulation of tissue fluid.",
  "Higher hydrostatic pressure in the capillaries forces more fluid out at the arteriole end, and less water returns by osmosis at the venule end, so tissue fluid builds up.",
  ["<b>Higher hydrostatic pressure</b>", "<b>More fluid forced out</b> (arteriole end)", "<b>Less water returns</b> by osmosis"],
  "", "MS 7402/1 Jun 2017 Q3.3 (salt and tissue fluid)", 2)
C(S, "explain", "A person with a protein-deficient diet has a low concentration of plasma proteins. Explain why tissue fluid builds up.",
  "The water potential of the blood is higher (less negative) than normal, so the water potential gradient back into the capillaries is reduced and less water returns to the blood by osmosis.",
  ["<b>Higher water potential</b> of blood (smaller gradient)", "<b>Less water returns</b> to capillary by <b>osmosis</b>"],
  "", "MS 7402/1 Jun 2023 Q9.6 (principle)", 2)
C(S, "recall", "List risk factors for cardiovascular disease.",
  "Smoking; high blood pressure; high blood cholesterol (LDL); obesity; lack of exercise; diet high in saturated fat or salt; genetic factors (family history); increasing age; male sex.",
  ["Any: <b>smoking, high blood pressure, high cholesterol, obesity, inactivity, diet, genetics, age</b>"],
  "", "Spec 3.3.4.1", 2)
C(S, "data", "Two treatments for high blood pressure were trialled on a large number of patients. Treatment 2 lowered mean blood pressure more than treatment 1, but neither reached normal levels. Evaluate the treatments.",
  "Treatment 2 is more effective than treatment 1. But neither achieves normal blood pressure, so patients remain at a higher risk than normal. No statistical test was done, so we do not know if the difference is significant (or due to chance). Side effects and duration of treatment are unknown. A large sample makes the results representative.",
  ["Treatment 2 <b>more effective</b>", "Neither reaches normal: <b>still at higher risk</b>", "<b>No statistical test</b>: unknown if <b>significant</b>", "<b>Side effects</b>/duration unknown", "<b>Large sample</b> so representative"],
  "Fewer than 2% got full marks; the standard evaluation points (stats test, side effects, duration, sample size) were rarely given (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q6.3; ER 2022", 3)
C(S, "data", "Give reasons why two studies on the same CVD risk factor (e.g. dietary fat) might give conflicting conclusions.",
  "Different sample sizes or populations (age, sex, ethnicity); other variables not controlled (smoking, exercise); different study lengths; self-reported diet may be inaccurate; correlation not causation; possible bias in funding.",
  ["Different <b>sample size/population</b>", "<b>Other variables</b> not controlled", "<b>Correlation not causation</b>", "Reliability of data (self-reporting, bias)"],
  "", "Spec 3.3.4.1 (evaluate conflicting evidence)", 2)
C(S, "practical", "RP5: give three ways to reduce the risk of injury when cutting tissue with a scalpel during a dissection.",
  "Carry the scalpel with the blade protected or pointing down; cut away from your body (and fingers); cut onto a hard surface such as a dissecting board or tile; use a sharp blade (less force needed); dispose of used blades as instructed (e.g. into a tray).",
  ["<b>Carry with blade protected</b> (must be one of the three)", "<b>Cut away from body</b>", "<b>Cut onto hard surface</b> (board/tile)", "<b>Sharp blade</b>", "<b>Dispose of blade as instructed</b>"],
  "Generic answers (goggles, gloves, wash hands, 'take care') were ignored; risk assessments must be specific to the practical (ER 7401/2 Jun 2022, Jun 2019).", "MS 7401/2 Jun 2022 Q6.1; MS 7401/2 Jun 2019 Q5.4; ER 2019, 2022", 3)
C(S, "practical", "RP5: outline how to dissect a mammalian heart to show its chambers and valves.",
  "Identify the ventral (front) side and the major vessels. Insert a glass rod or finger into vessels to see which chamber they lead to. Cut down through the right side from the vena cava/right atrium into the right ventricle and up into the pulmonary artery to see the AV (tricuspid) and semilunar valves; repeat on the left side. Compare the thickness of the ventricle walls. Record observations with labelled drawings.",
  ["Identify <b>vessels</b> and the side of the heart", "Cut to expose <b>chambers and valves</b>", "Compare <b>left and right ventricle wall thickness</b>", "Record with <b>labelled diagram</b>"],
  "", "Spec 3.3.4.1 RP5 (AT j)", 2)
C(S, "practical", "RP5: give two ethical or hygiene points to consider when dissecting animal organs.",
  "Ethics: organs should come from animals killed for food (not for the practical); treat specimens with respect; consider whether a model or video is an alternative. Hygiene: wear gloves or wash hands after, disinfect surfaces and instruments, dispose of tissue properly.",
  ["<b>Ethical</b>: source of animal / respect / alternatives", "<b>Hygiene</b>: wash hands, disinfect, dispose properly"],
  "", "Spec 3.3.4.1 RP5", 1)
C(S, "practical", "Describe how to investigate the effect of caffeine concentration on the heart rate of Daphnia.",
  "Place a Daphnia in a cavity slide with a small volume of pond water (or caffeine solution of a known concentration) and let it acclimatise. Count heartbeats under a microscope for a set time (e.g. 20 s) and convert to beats per minute. Repeat for each concentration with new Daphnia, keeping temperature, volume and Daphnia size constant.",
  ["<b>Acclimatise</b> then count beats under <b>microscope</b> for a set time", "<b>Different caffeine concentrations</b>; repeats", "Control <b>temperature</b> (and size of Daphnia)"],
  "", "Spec 3.3.4.1 (AT h, Daphnia)", 1)
C(S, "explain", "Explain why blood pressure in the aorta does not fall to zero between heartbeats.",
  "The elastic tissue in the aorta wall stretches during ventricular systole and recoils during diastole, pushing blood on and maintaining pressure.",
  ["<b>Elastic tissue</b> in wall", "<b>Stretches</b> then <b>recoils</b>", "Maintains/<b>smooths pressure</b>"],
  "", "Spec 3.3.4.1", 2)

# ---------------- 3.3.4.2 Mass transport in plants ----------------
S = "3.3.4.2"
C(S, "recall", "How is the structure of xylem vessels related to their function?",
  "Long, continuous hollow tubes made of dead cells with no end walls and no cytoplasm, so water flows as an unbroken column with no barrier. Lignin strengthens the walls (stops collapse under tension) and waterproofs them. Pits allow lateral water movement.",
  ["<b>No end walls</b>/hollow: <b>continuous water column</b>, no barrier", "<b>Lignin</b> strengthens/waterproofs", "<b>Pits</b> for sideways movement"],
  "", "Spec 3.3.4.2; MS 7402/1 Jun 2023 Q2.3", 2)
C(S, "explain", "Explain how water moves up the xylem according to the cohesion-tension theory.",
  "Water evaporates from mesophyll cells in leaves and diffuses out through stomata (transpiration). This lowers the water potential of the mesophyll cells, so water moves into them from the xylem by osmosis. This creates tension (negative pressure) in the xylem. Hydrogen bonds between water molecules give cohesion, so a continuous column of water is pulled up. Adhesion of water to xylem walls helps.",
  ["Water <b>evaporates/transpires</b> from leaves", "<b>Lower water potential</b> in leaf cells: water drawn from xylem (osmosis)", "<b>Creates tension</b> (negative pressure) in xylem", "<b>Hydrogen bonds</b> between water molecules: <b>cohesion</b>", "<b>Continuous column</b> of water pulled up (adhesion helps)"],
  "Only evaporation/transpiration creates the tension: cohesion does NOT create tension, and water does not move up the xylem by osmosis. Do not mix in source and sink (translocation) (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q5.3; MS 7402/1 Jun 2023 Q2.3; ER 2019", 3)
C(S, "definition", "What is transpiration?",
  "The loss of water vapour from the aerial parts of a plant, mainly through the stomata of leaves, by evaporation and diffusion.",
  ["Loss of <b>water vapour</b>", "Mainly through <b>stomata</b>", "By <b>evaporation</b> (and diffusion)"],
  "", "Spec 3.3.4.2", 2)
C(S, "explain", "Give evidence that supports the cohesion-tension theory.",
  "Tree trunk diameter decreases during the day when transpiration is fastest (tension pulls xylem walls inward). When a xylem vessel is cut, air is drawn in rather than water leaking out. If the water column is broken by an air bubble, water can no longer be pulled up that vessel.",
  ["<b>Trunk diameter</b> smaller at midday (high tension)", "Cut xylem <b>draws air in</b>", "<b>Broken column</b> stops water movement"],
  "", "Spec 3.3.4.2", 2)
C(S, "explain", "Explain how light intensity, temperature, humidity and air movement affect the rate of transpiration.",
  "Light: more stomata open, so faster transpiration. Temperature: more kinetic energy, faster evaporation and diffusion, so faster. Humidity: higher humidity reduces the water potential gradient between leaf and air, so slower. Air movement: removes water vapour from around the leaf, maintaining the gradient, so faster.",
  ["Light: <b>stomata open</b>", "Temperature: <b>more kinetic energy</b>/faster evaporation", "Humidity: <b>smaller water potential gradient</b>", "Wind: <b>removes water vapour</b>, keeps gradient"],
  "", "Spec 3.3.4.2", 3)
C(S, "explain", "Suggest and explain two ways to reduce water loss from cut flowers.",
  "Reduce light intensity (e.g. keep in a dark place), so stomata close and transpiration decreases. Increase humidity or reduce air movement around them, so the water potential gradient between the plant and air is smaller and transpiration decreases.",
  ["<b>Reduce light intensity</b>", "<b>Stomata close</b>", "<b>Increase humidity</b> OR reduce air movement", "<b>Reduces water potential gradient</b>; decreased transpiration"],
  "Vague ideas like 'put the plant in water' or 'more light for photosynthesis' scored nothing (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q7.3; ER 2022", 2)
C(S, "practical", "Describe how to set up a bubble potometer to give valid results.",
  "Cut the shoot under water at a slant to stop air entering the xylem. Assemble the potometer under water and check it is airtight (seal joints with petroleum jelly). Dry the leaves. Let the shoot acclimatise. Introduce an air bubble and measure the distance it moves in a set time; reset with the reservoir and repeat.",
  ["<b>Cut shoot under water</b> (no air in xylem)", "Assemble under water, <b>airtight</b> seals", "<b>Dry leaves</b>, <b>acclimatise</b>", "Record <b>distance bubble moves</b> in a set time; repeat"],
  "", "Spec 3.3.4.2 (AT b)", 2)
C(S, "practical", "Why does a potometer measure water uptake rather than exactly the rate of transpiration?",
  "Some of the water taken up is used in photosynthesis and to keep cells turgid, so not all water taken up is lost by transpiration.",
  ["Some water <b>used in photosynthesis</b>/support (turgor)", "So uptake is <b>not equal</b> to water lost"],
  "", "Spec 3.3.4.2", 2)
C(S, "calculation", "In a potometer the capillary tube has a radius of 0.5 mm. The bubble moves 18 mm in 5 minutes. Calculate the rate of water uptake in mm<sup>3</sup> min<sup>−1</sup>.",
  "Volume = πr<sup>2</sup> × distance = π × 0.5<sup>2</sup> × 18 = 14.1 mm<sup>3</sup><br>Rate = 14.1 ÷ 5 = <b>2.8 mm<sup>3</sup> min<sup>−1</sup></b>",
  ["Volume = <b>πr<sup>2</sup>l</b> = 14.1 mm<sup>3</sup>", "Rate = <b>2.8 mm<sup>3</sup> min<sup>−1</sup></b>"],
  "Use the radius, not the diameter.", "Spec 3.3.4.2 (AT b)", 2)
C(S, "practical", "A celery stalk stands in a beaker of water with a layer of oil on top, on a balance. What should be measured to find the rate of water movement per xylem vessel, and why is the oil used?",
  "Measure the initial and final mass of the beaker and all its contents (over a set time), and count the number of xylem vessels (groups) in the stalk. The oil prevents evaporation from the water surface, so water is only lost by transpiration from the celery.",
  ["<b>Initial and final mass</b> of beaker and <b>all contents</b>", "<b>Number of xylem vessels</b>", "Oil <b>prevents evaporation</b> (loss only from celery)"],
  "Only 2% got both marks; 'change in mass of the celery/water alone' was rejected; the oil is not a bubble-potometer seal (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q5.1, Q5.2; ER 2019", 1)
C(S, "recall", "Describe the structure of phloem tissue.",
  "Sieve tube elements: living cells joined end to end, with sieve plates (perforated end walls), no nucleus and little cytoplasm. Companion cells: next to each sieve tube element, with a nucleus and many mitochondria to provide ATP for active loading of sucrose.",
  ["<b>Sieve tube elements</b> with <b>sieve plates</b>", "<b>Companion cells</b> with <b>many mitochondria</b> (ATP)"],
  "", "Spec 3.3.4.2", 2)
C(S, "definition", "Define 'source' and 'sink' in translocation.",
  "Source: where organic substances (e.g. sucrose) are made or released and loaded into phloem, e.g. photosynthesising leaves, storage organs being used.<br>Sink: where they are used or stored, e.g. roots, growing tips, fruits, storage organs.",
  ["<b>Source</b>: where sucrose is <b>produced/loaded</b> (e.g. leaf)", "<b>Sink</b>: where sucrose is <b>used/stored</b> (e.g. root, meristem)"],
  "", "Spec 3.3.4.2", 2)
C(S, "explain", "Explain how the mass flow hypothesis accounts for translocation in the phloem.",
  "At the source, sucrose is actively transported (co-transported with H<sup>+</sup>) by companion cells into the sieve tubes. This lowers the water potential in the sieve tube, so water enters from the xylem by osmosis, raising the hydrostatic pressure. At the sink, sucrose is removed (actively) and used in respiration or stored as starch, so water potential rises, water leaves and pressure is lower. The pressure gradient causes mass flow from source to sink.",
  ["Sucrose <b>actively transported/co-transported</b> into phloem (companion cells)", "<b>Lowers water potential</b>; water enters <b>by osmosis</b> (from xylem)", "<b>Increases hydrostatic pressure</b>", "Sucrose <b>removed/used at sink</b> (lower pressure)", "<b>Pressure gradient</b>: <b>mass flow</b> from source to sink"],
  "Weak answers said 'sucrose affects water potential' (direction needed) or that adding solute RAISES water potential; many mixed in cohesion-tension terms. Only 25% scored in Nov 2020 (ER 7401/2 Nov 2020, 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q9.1; MS 7401/2 Jun 2020 Q8.2; MS 7402/1 Jun 2022 Q9.1; ER 2020, 2023", 3)
C(S, "explain", "Explain how a pressure increase is generated at the source in the phloem.",
  "Sucrose is co-transported (actively transported) into the phloem sieve tubes. This decreases the water potential inside the phloem. Water enters by osmosis from the xylem, increasing the hydrostatic pressure.",
  ["Sucrose <b>co-transported</b>/<b>actively transported</b> into phloem", "<b>Decrease in water potential</b> (inside phloem)", "<b>Water enters by osmosis</b>"],
  "Facilitated diffusion is ignored; just 'water enters' is not enough (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q9.1; ER 2023", 3)
C(S, "practical", "Describe a ringing experiment and explain what it shows about translocation.",
  "A ring of bark (containing the phloem) is removed from a woody stem, leaving the xylem. After some time the stem swells above the ring, and the liquid there contains sugars; tissue below the ring may die. This shows sugars are transported downward in the phloem, not the xylem.",
  ["<b>Ring of bark/phloem removed</b> (xylem left)", "<b>Swelling above ring</b>; sugars accumulate there", "Shows organic substances move in the <b>phloem</b>"],
  "", "Spec 3.3.4.2 (ringing)", 3)
C(S, "practical", "Describe how a radioactive tracer can be used to show translocation in the phloem.",
  "Supply a leaf with carbon dioxide containing radioactive <sup>14</sup>C. It is incorporated into sugars by photosynthesis. Later, cut sections of the stem and place on X-ray film (autoradiography). Dark areas line up with the phloem, showing sugars are transported there, and appear in sinks over time.",
  ["Supply <b><sup>14</sup>CO<sub>2</sub></b> (radioactive)", "Incorporated into <b>sugars by photosynthesis</b>", "<b>Autoradiograph</b> shows radioactivity in <b>phloem</b>"],
  "", "Spec 3.3.4.2 (tracers)", 3)
C(S, "data", "Give evidence for and against the mass flow hypothesis.",
  "For: sap is released under pressure when phloem is cut (aphid stylets), faster nearer the leaves; sucrose concentration is higher in source leaves than sinks; metabolic poisons/lack of ATP stop translocation, showing active loading.<br>Against: sugars travel to many different sinks at once and in both directions; sieve plates would slow mass flow; different solutes move at different speeds.",
  ["For: <b>sap under pressure</b>; <b>concentration gradient</b> source to sink; <b>ATP needed</b>", "Against: <b>movement in both directions</b> at once; <b>sieve plates</b> resist flow; solutes at <b>different rates</b>"],
  "", "Spec 3.3.4.2 (evaluate mass flow)", 2)
C(S, "data", "When a stem section is heat-treated (killing living cells), sugars no longer pass the treated region but water still reaches the leaves. Explain.",
  "Movement in the phloem requires living cells (respiration/ATP for active transport), which heat kills, so mass flow stops beyond the treated region. Movement in the xylem is passive (cohesion-tension, dead cells), so it is unaffected.",
  ["Phloem transport needs <b>living cells/ATP/active transport</b>", "<b>Xylem movement passive</b>, so unaffected"],
  "", "MS 7402/1 Jun 2018 Q8.1, Q8.2", 2)
C(S, "data", "A graph shows that pressure in the phloem falls as the rate of water movement in the xylem increases. Suggest an explanation.",
  "The relationship is inverse. At high transpiration, tension in the xylem is high, so less water moves from the xylem into the phloem by osmosis, so phloem hydrostatic pressure falls.",
  ["Phloem pressure falls as xylem flow increases (<b>inverse</b>)", "High <b>transpiration</b>/<b>tension in xylem</b>", "<b>Less water moves from xylem to phloem</b>"],
  "Few linked xylem water movement to phloem pressure (ER 7401/2 Nov 2020).", "MS 7401/2 Jun 2020 Q8.3, Q8.4; ER 2020", 1)
C(S, "explain", "A plant has fewer sucrose transporter proteins in its leaf companion cells. Suggest how this affects growth of its storage organs.",
  "Carbohydrates are made by photosynthesis in the leaf, but less sucrose is loaded into the phloem at the source, so less is transported to the sink (e.g. potato tuber) and less is stored as starch, so storage organs grow less.",
  ["Sugars made by <b>photosynthesis</b> in the leaf", "<b>Less sucrose loaded</b> at source / transported to sink / stored as starch"],
  "Precise locations (source/sink) were needed (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q9.2; ER 2023", 1)
C(S, "calculation", "A radioactive tracer moves 0.36 m along a stem in 30 minutes. Calculate the rate of translocation in mm min<sup>−1</sup>.",
  "0.36 m = 360 mm<br>360 ÷ 30 = <b>12 mm min<sup>−1</sup></b>",
  ["Converts to <b>360 mm</b>", "<b>12 mm min<sup>−1</sup></b>"],
  "Convert units before dividing.", "Spec 3.3.4.2 (tracers)", 1)
C(S, "recall", "Compare transport in xylem and phloem.",
  "Xylem: water and mineral ions; upwards only; dead cells; passive (cohesion-tension).<br>Phloem: organic substances (sucrose, amino acids); up and down (source to sink); living cells; needs ATP for loading (mass flow).",
  ["Xylem: <b>water/ions</b>, <b>upward</b>, <b>dead</b>, <b>passive</b>", "Phloem: <b>sucrose/amino acids</b>, <b>both directions</b>, <b>living</b>, <b>active loading</b>"],
  "", "Spec 3.3.4.2", 2)
C(S, "data", "Stomata open at sunrise and some close at midday, and transpiration rate changes over the day. Explain the pattern.",
  "Transpiration rises after sunrise because stomata open (allowing CO<sub>2</sub> in) and temperature/light increase, increasing evaporation. Some stomata close around midday to reduce water loss, so transpiration falls.",
  ["<b>Stomata open</b> at sunrise (CO<sub>2</sub> enters)", "Higher temperature: more evaporation/larger <b>diffusion gradient</b>", "<b>Stomata close</b> at midday, reducing transpiration"],
  "", "MS 7402/1 Jun 2022 Q6.1", 1)
C(S, "explain", "Explain why water movement through the xylem is described as passive.",
  "It requires no energy (ATP) from the plant: it is driven by evaporation of water from leaves (powered by heat from the sun), with cohesion holding the column together.",
  ["<b>No ATP/energy</b> from plant cells", "Driven by <b>evaporation/transpiration</b>"],
  "", "MS 7402/1 Jun 2018 Q8.2", 1)

# ---------------- extra cards ----------------
C("3.3.1", "calculation", "A block measures 2 cm × 2 cm × 8 cm. Calculate its surface area, volume and SA:V.",
  "SA = 2 × (2×2 + 2×8 + 2×8) = <b>72 cm<sup>2</sup></b><br>V = 2 × 2 × 8 = <b>32 cm<sup>3</sup></b><br>SA:V = 72 ÷ 32 = <b>2.25:1</b>",
  ["SA = <b>72 cm<sup>2</sup></b>", "V = <b>32 cm<sup>3</sup></b>", "SA:V = <b>2.25:1</b>"],
  "Count all six faces: two ends plus four long sides.", "MS 7401/1 Jun 2023 Q5.1 (skill)", 2)
C("3.3.1", "explain", "Explain why a flattened or elongated body shape helps an organism such as a flatworm exchange substances.",
  "A flat or long thin shape has a larger SA:V than a compact shape of the same volume, and no cell is far from the surface, so diffusion distances are short and diffusion alone is enough.",
  ["<b>Larger SA:V</b>", "<b>Short diffusion distance</b> to all cells"],
  "", "Spec 3.3.1 (body shape)", 2)
C("3.3.2", "data", "In a micrograph of lung tissue, a tube with a folded lining and no blood cells, and a vessel with a thick wall containing red blood cells, are seen. Identify them.",
  "The airway is a bronchiole. The thick-walled vessel containing blood is an artery/arteriole (or vein), not a capillary, because a capillary wall is only one cell thick and its lumen fits one red blood cell.",
  ["<b>Bronchiole</b>", "<b>Artery/arteriole/vein</b> (reject capillary)"],
  "Many called the blood vessel a capillary (ER 7401/1 Nov 2020).", "MS 7401/1 Jun 2020 Q5.2; ER 2020", 1)
C("3.3.2", "explain", "Explain why the tracheal system limits the maximum size of insects.",
  "Oxygen moves along the tracheae mainly by diffusion, which is only fast enough over short distances. In a large insect the diffusion pathway to the tissues would be too long to supply enough oxygen.",
  ["Gas movement mainly by <b>diffusion</b>", "<b>Diffusion pathway</b> too long in a large insect"],
  "", "Spec 3.3.2", 1)
C("3.3.2", "practical", "How is tidal volume read from a spirometer trace, and why is soda lime used in the spirometer?",
  "Tidal volume is the height of one normal breath on the trace (peak to trough) read off the volume axis. Breathing rate is the number of peaks per minute. Soda lime absorbs the carbon dioxide breathed out, so the fall in total volume over time shows oxygen use.",
  ["Tidal volume = <b>peak to trough</b> of a normal breath", "Breathing rate = <b>peaks per minute</b>", "<b>Soda lime absorbs CO<sub>2</sub></b>"],
  "", "Spec 3.3.2 (AT b, respirometers)", 1)
C("3.3.3", "recall", "Where are amylase, lipase, endopeptidases and disaccharidases produced in humans?",
  "Amylase: salivary glands and pancreas. Lipase: pancreas. Endopeptidases: stomach (e.g. pepsin) and pancreas. Exopeptidases: pancreas. Disaccharidases and dipeptidases: bound to the membranes of ileum epithelial cells. Bile: made in the liver, stored in the gall bladder.",
  ["<b>Pancreas</b>: amylase, lipase, peptidases", "<b>Salivary glands</b>: amylase", "<b>Ileum epithelium</b>: membrane-bound disaccharidases/dipeptidases"],
  "Questions on the HOW of digestion ignore where enzymes come from; only add this if asked (MS 7401/2 Jun 2019).", "Spec 3.3.3; MS 7401/2 Jun 2019 Q1.1 comments", 1)
C("3.3.3", "practical", "Describe how to investigate the effect of bile salts on the rate of lipid digestion by lipase.",
  "Mix milk (lipid), sodium carbonate solution and phenolphthalein (pink in alkali) in tubes, with and without bile salts, at the same temperature. Add the same volume of lipase and time how long it takes for the pink colour to disappear (fatty acids lower the pH). Faster colour change with bile salts shows faster hydrolysis.",
  ["Lipid + <b>lipase</b> with and <b>without bile salts</b>", "Indicator shows <b>pH fall</b> from fatty acids; record <b>time</b>", "Control temperature, volumes, concentrations"],
  "", "Spec 3.3.3 (practical idea)", 1)
C("3.3.4.1", "explain", "Explain why the walls of the atria are thinner than the walls of the ventricles.",
  "The atria only pump blood a short distance into the ventricles, so only a low pressure is needed; ventricles must pump blood out of the heart into arteries at high pressure.",
  ["Atria pump a <b>short distance</b> (to ventricles)", "<b>Lower pressure</b> needed"],
  "", "Spec 3.3.4.1", 2)
C("3.3.4.1", "definition", "What is meant by the partial pressure of oxygen (pO<sub>2</sub>) and by percentage saturation of haemoglobin?",
  "pO<sub>2</sub> is a measure of oxygen concentration (the pressure oxygen contributes in a gas mixture or solution), in kPa. Percentage saturation is the percentage of haemoglobin's oxygen-binding sites that are occupied.",
  ["pO<sub>2</sub> = measure of <b>oxygen concentration</b> (kPa)", "% saturation = proportion of Hb <b>bound to oxygen</b>"],
  "", "Spec 3.3.4.1", 1)
C("3.3.4.1", "practical", "Describe how to investigate the effect of exercise on pulse rate.",
  "Measure resting pulse at the wrist or neck by counting beats for 15 s and multiplying by 4 (or 30 s × 2). Do a set exercise for a set time, then measure pulse again at intervals until it returns to resting. Repeat with several people, keeping exercise type and duration the same.",
  ["Count <b>beats in a set time</b>, convert to per minute", "<b>Resting</b> then <b>after standardised exercise</b>", "Repeats / several people; control variables"],
  "", "Spec 3.3.4.1 (AT h)", 1)
C("3.3.4.2", "explain", "Explain why companion cells have many mitochondria.",
  "They respire aerobically to produce ATP for the active transport (co-transport) of sucrose into the sieve tube elements at the source.",
  ["<b>ATP</b> from respiration", "For <b>active transport/loading of sucrose</b> into sieve tubes"],
  "", "Spec 3.3.4.2", 2)
C("3.3.4.2", "explain", "Explain the roles of cohesion and adhesion in water transport in xylem.",
  "Cohesion: hydrogen bonds between water molecules hold them together, so when water is pulled up by tension the whole column moves as one unbroken column. Adhesion: water molecules are attracted to the xylem walls, helping the column resist gravity and rise.",
  ["<b>Cohesion</b>: <b>hydrogen bonds</b> between water molecules; <b>continuous column</b>", "<b>Adhesion</b>: attraction to xylem <b>walls</b>"],
  "Neither cohesion nor adhesion creates the tension; evaporation does (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q5.3; MS 7401/2 Jun 2021 Q9.1", 2)

def validate(cs, prefix, area):
    out = []
    order = list(TOPIC)
    cs = sorted(cs, key=lambda c: order.index(c["spec"]))
    bad = "—"
    for i, c in enumerate(cs, 1):
        digits = c["spec"].replace(".", "")
        cid = f"{prefix}-{digits}-{i:03d}"
        d = {"id": cid, "subject": "Biology", "area": area, "spec": c["spec"], "topic": TOPIC[c["spec"]],
             "type": c["type"], "front": c["front"], "back": c["back"], "marks": c["marks"],
             "trap": c["trap"], "source": c["source"], "freq": c["freq"], "img": c["img"]}
        s = json.dumps(d, ensure_ascii=False)
        assert bad not in s, cid
        assert c["type"] in "definition recall explain calculation mechanism practical test shape data equation".split()
        assert c["freq"] in (1, 2, 3)
        out.append(d)
    return out

if __name__ == "__main__":
    data = validate(cards, "b-e", "Exchange and transport")
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(len(data))
