import json, math
cards = []
def C(spec, topic, typ, front, back, marks, trap, source, freq, img=""):
    cards.append(dict(spec=spec, topic=topic, type=typ, front=front, back=back, marks=marks,
                      trap=trap, source=source, freq=freq, img=img))

# ---------------- verified numbers ----------------
assert 25*1000/5 == 5000                 # x5000
assert 40*1000/8000 == 5                 # 5 um
assert 2*12000/1000 == 24                # 24 mm
assert 64/20*5 == 16                     # scale bar 16 um
assert 100/40 == 2.5 and 18*2.5 == 45    # graticule
assert 18/120 == 0.15                    # mitotic index
assert 12/200*20 == 1.2 and 1.2*60 == 72 # stage duration
assert round((2.20-2.50)/2.50*100, 1) == -12.0
assert 0.25*30/1.0 == 7.5 and 30-7.5 == 22.5
assert 180/20 == 9 and 100*2**9 == 51200
assert round(4/3*math.pi*3**3) == 113
assert 0.45*1000 == 450 and 450*1000 == 450000

S11 = "3.2.1.1"; T11 = "Eukaryotic cell structure"
C(S11,T11,"recall","Describe the structure and function of the nucleus.",
  "Nuclear envelope (double membrane) with nuclear pores; nucleoplasm containing chromosomes of protein-bound (histone), linear DNA; one or more nucleoli. It holds the genetic information that controls the cell's activities and is the site of DNA replication and transcription.",
  ["<b>nuclear envelope</b> (double membrane) with <b>pores</b>","<b>chromosomes</b>: <b>linear DNA bound to histones</b>","<b>nucleolus</b>","contains <b>genetic information</b> / controls cell"],"","Spec 3.2.1.1",3)
C(S11,T11,"recall","What is the function of the nucleolus?",
  "It makes ribosomal RNA and assembles ribosomes.",["makes <b>rRNA / ribosomes</b>"],"","Spec 3.2.1.1",2)
C(S11,T11,"recall","Describe the structure and function of a mitochondrion.",
  "Double membrane; the inner membrane is folded into cristae; the fluid matrix contains enzymes, 70S ribosomes and circular DNA. Site of aerobic respiration, producing ATP.",
  ["<b>double membrane</b>, inner folded into <b>cristae</b>","<b>matrix</b> (with DNA, ribosomes, enzymes)","site of <b>aerobic respiration</b> / ATP made"],
  "'Energy is produced' is rejected: ATP is made, energy is released.","Spec 3.2.1.1; MS 7401/1 Jun 2017 Q07.3",3)
C(S11,T11,"explain","Explain why cells of the ileum epithelium and muscle cells contain many mitochondria.",
  "They need a lot of ATP: muscle cells for contraction, ileum epithelial cells for active transport (and co-transport) of absorbed substances. Mitochondria carry out aerobic respiration, releasing energy to make ATP.",
  ["<b>aerobic respiration</b> in mitochondria","<b>more ATP</b>","for <b>active transport</b> / <b>muscle contraction</b>"],"","MS 7401/2 Jun 2022 Q03.1",3)
C(S11,T11,"recall","Describe the structure and function of a chloroplast.",
  "Double membrane (envelope); thylakoid membranes stacked into grana, linked by lamellae; fluid stroma containing starch grains, 70S ribosomes and circular DNA. Site of photosynthesis.",
  ["<b>double membrane</b>","<b>thylakoids / grana</b>","<b>stroma</b> (starch grains, DNA, ribosomes)","site of <b>photosynthesis</b>"],"Confusing grana with cristae.","Spec 3.2.1.1; MS 7401/1 Jun 2019 Q05.2",3)
C(S11,T11,"recall","Describe the structure and functions of the Golgi apparatus.",
  "A stack of flattened membrane-bound sacs (cisternae) with vesicles. It modifies proteins (e.g. adds carbohydrate to make glycoproteins) and lipids, packages them into Golgi vesicles, and forms lysosomes.",
  ["stack of <b>flattened sacs</b> / cisternae","<b>modifies</b> proteins (adds carbohydrate / glycoproteins)","<b>packages</b> into <b>vesicles</b>","<b>forms lysosomes</b>"],
  "Writing 'processes and packages' unqualified: ignored (MS 2017 Q03.3).","Spec 3.2.1.1; MS 7401/1 Jun 2017 Q03.3",3)
C(S11,T11,"recall","What is the function of Golgi vesicles?",
  "They store and transport modified proteins and lipids from the Golgi apparatus to the cell-surface membrane, where they fuse with it and release their contents (exocytosis).",
  ["<b>transport</b> proteins / lipids","<b>fuse with cell-surface membrane</b> / exocytosis"],"","Spec 3.2.1.1",2)
C(S11,T11,"recall","Describe the structure and functions of lysosomes.",
  "A type of Golgi vesicle containing hydrolytic enzymes (lysozymes). They release enzymes to digest pathogens engulfed by phagocytes, break down worn-out organelles, and can release enzymes outside the cell or digest the whole cell (autolysis).",
  ["Golgi <b>vesicle</b> with <b>hydrolytic enzymes / lysozymes</b>","digest <b>pathogens</b> / worn-out organelles","release enzymes (exocytosis) / autolysis"],"Confusing lysosome (organelle) with lysozyme (enzyme).","Spec 3.2.1.1; MS 7401/1 Jun 2021 Q03.2",3)
C(S11,T11,"recall","Describe the structure and function of ribosomes.",
  "Made of rRNA and protein, with a large and a small subunit; not membrane-bound. 80S in the eukaryotic cytoplasm (free or on rough ER); 70S in prokaryotes, mitochondria and chloroplasts. Site of protein synthesis (translation).",
  ["<b>rRNA and protein</b>, two subunits","<b>80S</b> (eukaryote) / <b>70S</b> (prokaryote)","site of <b>protein synthesis / translation</b>"],"Saying ribosomes are made of tRNA or mRNA.","Spec 3.2.1.1; MS 7401/2 Jun 2023 Q01.1",3)
C(S11,T11,"explain","Compare the structure and function of rough and smooth endoplasmic reticulum.",
  "Both are systems of membranes enclosing flattened sacs (cisternae). Rough ER has ribosomes on its surface and synthesises and transports proteins. Smooth ER has no ribosomes and synthesises, stores and transports lipids (and carbohydrates).",
  ["<b>rough ER has ribosomes</b>, smooth does not","rough: <b>production / transport of proteins</b>","smooth: <b>production / transport of lipids</b>"],"","MS 7401/2 Jun 2023 Q01.3",3)
C(S11,T11,"data","Rough ER membranes contain a lower percentage of phospholipid and more protein than smooth ER. Suggest why.",
  "Rough ER has ribosomes attached (made of protein and rRNA) and its role is making and transporting proteins, whereas smooth ER makes lipids.",
  ["<b>ribosomes</b> present on rough ER","rough: <b>proteins</b>; smooth: <b>lipids</b>"],"","MS 7401/2 Jun 2023 Q01.3; ER 2023",2)
C(S11,T11,"recall","Which organisms have cell walls, and what are they made of?",
  "Plants and algae: cellulose. Fungi: chitin. (Prokaryotes: murein.) Walls give strength and support and prevent the cell bursting.",
  ["plants / algae: <b>cellulose</b>","fungi: <b>chitin</b>","prevents <b>bursting</b> / support"],"","Spec 3.2.1.1",2)
C(S11,T11,"recall","Describe the structure and function of the cell vacuole in plants.",
  "A fluid-filled sac surrounded by a single membrane (tonoplast), containing cell sap. It keeps the cell turgid (support) and stores substances such as sugars, ions and pigments.",
  ["<b>tonoplast</b> membrane, <b>cell sap</b>","maintains <b>turgor</b> / support","<b>storage</b>"],"","Spec 3.2.1.1",2)
C(S11,T11,"explain","Describe the role of organelles in producing and secreting an extracellular protein (e.g. an enzyme).",
  "DNA in the nucleus carries the code for the protein. Ribosomes on rough ER make the protein, which is transported through the rough ER in vesicles to the Golgi apparatus. The Golgi modifies it (e.g. adds carbohydrate) and packages it into vesicles. Vesicles move to and fuse with the cell-surface membrane (exocytosis). Mitochondria provide ATP.",
  ["<b>nucleus / DNA</b> codes for protein","<b>ribosomes / rough ER</b> make protein","<b>Golgi</b> modifies / packages","<b>vesicles</b> transport","vesicles <b>fuse with cell-surface membrane</b> / exocytosis","<b>mitochondria</b> provide ATP"],"","MS 7401/1 Jun 2020 Q04.1",3)
C(S11,T11,"recall","What is the function of the cell-surface membrane?",
  "Controls the movement of substances into and out of the cell (partially permeable); has receptors and glycoproteins for cell recognition and signalling.",
  ["<b>controls entry and exit</b> / partially permeable","<b>recognition</b> / receptors"],"","Spec 3.2.1.1",2)
C(S11,T11,"definition","Define tissue, organ and organ system.",
  "Tissue: a group of similar cells working together to perform a specific function. Organ: a group of different tissues working together to perform a particular function. Organ system: organs working together for a major function.",
  ["tissue: <b>similar cells</b>, specific function","organ: <b>several tissues</b>","system: <b>organs</b> working together"],"","Spec 3.2.1.1",2)
C(S11,T11,"explain","Give the similarities and differences between the structure of a mitochondrion and a chloroplast.",
  "Similarities: both have a double membrane, circular DNA and 70S ribosomes. Differences: chloroplast has thylakoids / grana, mitochondrion has cristae; chloroplast has stroma, mitochondrion has matrix; chloroplast has chlorophyll (pigments) and starch grains, mitochondrion does not.",
  ["both: <b>double membrane</b>, <b>DNA</b>, <b>ribosomes</b>","<b>thylakoids / grana v cristae</b>","<b>stroma v matrix</b>","<b>pigments / starch grains v none</b>"],
  "Writing about function, location or size (mitochondria are usually smaller) when structure was asked (ER 7401/2 2023 Q10.2).","MS 7401/2 Jun 2023 Q10.2; MS 7401/1 Jun 2017 Q07.2",2)
C(S11,T11,"recall","Name an organelle from this description: double membrane, inner membrane highly folded, fluid matrix.",
  "Mitochondrion.",["<b>mitochondrion</b>"],"","Spec 3.2.1.1",2)
C(S11,T11,"recall","Name an organelle from this description: stack of flattened sacs with small vesicles budding from the edges.",
  "Golgi apparatus.",["<b>Golgi apparatus</b> (Golgi body accepted)"],"","Spec 3.2.1.1",2)
C(S11,T11,"recall","Name an organelle from this description: flattened membrane sacs covered in small granules.",
  "Rough endoplasmic reticulum (the granules are ribosomes).",["<b>rough endoplasmic reticulum</b> (write it in full)"],"Writing 'rER' was rejected in MS 2021 Q09.1.","Spec 3.2.1.1; MS 7401/1 Jun 2021 Q09.1",2)
C(S11,T11,"recall","Which eukaryotic organelles are surrounded by a double membrane?",
  "Nucleus (nuclear envelope), mitochondria and chloroplasts.",["<b>nucleus</b>","<b>mitochondria</b>","<b>chloroplasts</b>"],"","Spec 3.2.1.1",2)
C(S11,T11,"recall","Name three structures found in a plant cell but not an animal cell.",
  "Cellulose cell wall, chloroplasts, large permanent vacuole (with tonoplast).",["<b>cell wall</b>","<b>chloroplasts</b>","<b>vacuole</b>"],"","Spec 3.2.1.1",3,"plant")
C(S11,T11,"recall","Apart from the nucleus, which eukaryotic organelles contain DNA?",
  "Mitochondria and chloroplasts (circular DNA, not associated with histones).",["<b>mitochondria</b>","<b>chloroplasts</b>"],"","MS 7401/1 Jun 2023 Q02.1",2)
C(S11,T11,"explain","Explain why root hair cells have no chloroplasts but palisade cells have many.",
  "Roots are underground with no light, so photosynthesis cannot occur; palisade cells receive the most light, so many chloroplasts maximise photosynthesis.",
  ["no <b>light</b> in roots, no photosynthesis","palisade: many chloroplasts for <b>more photosynthesis</b>"],"","Spec 3.2.1.1",1)
C(S11,T11,"explain","Cells absorbing lipid in the ileum have a lot of Golgi apparatus. Suggest why.",
  "The Golgi modifies the triglycerides, combining them with proteins to form lipoproteins (chylomicrons), and packages them into vesicles for release by exocytosis.",
  ["<b>modifies / processes</b> triglycerides","<b>combines with proteins</b> / lipoproteins","packaged into <b>vesicles</b> for <b>exocytosis</b>"],"'Golgi synthesises triglycerides': rejected.","MS 7401/1 Jun 2017 Q03.3",2)
C(S11,T11,"explain","Explain how a specialised cell such as a sperm cell is adapted to its function.",
  "Many mitochondria provide ATP for the flagellum to swim; acrosome (a modified lysosome) has hydrolytic enzymes to digest a path into the egg; haploid nucleus carries genetic information.",
  ["<b>many mitochondria</b> for ATP / movement","<b>lysosome-like acrosome</b> with hydrolytic enzymes"],"","Spec 3.2.1.1",1)

S12 = "3.2.1.2"; T12 = "Prokaryotes and viruses"
C(S12,T12,"recall","Describe the features of a prokaryotic cell.",
  "Much smaller than eukaryotic cells; cytoplasm without membrane-bound organelles; no nucleus; one circular DNA molecule free in the cytoplasm, not associated with proteins; smaller (70S) ribosomes; murein (peptidoglycan) cell wall. Many have plasmids, a capsule and flagella.",
  ["<b>no membrane-bound organelles / no nucleus</b>","<b>circular DNA</b> free in cytoplasm, <b>not bound to proteins</b>","<b>70S</b> (smaller) ribosomes","<b>murein</b> cell wall","<b>plasmids, capsule, flagella</b> in some"],"","Spec 3.2.1.2",3,"bacterium")
C(S12,T12,"recall","Name structures found in ALL bacteria but not in eukaryotic cells.",
  "Circular DNA free in the cytoplasm, a murein (peptidoglycan) cell wall, and small 70S ribosomes in the cytoplasm.",
  ["<b>circular DNA</b> (in cytoplasm)","<b>murein / peptidoglycan cell wall</b>","<b>70S ribosomes</b>"],
  "Writing plasmids, flagella or DNA unqualified: not in all bacteria / not unique (ER 7401/1 2022 Q03.5).","MS 7401/1 Jun 2022 Q03.5; ER 2022",3)
C(S12,T12,"explain","Give differences between the DNA of a prokaryote and the nuclear DNA of a eukaryote.",
  "Prokaryotic DNA is circular, not linear; not associated with histone proteins; has no introns; is shorter; is free in the cytoplasm, not in a nucleus.",
  ["<b>circular v linear</b>","<b>not associated with histones</b>","<b>no introns</b>","shorter / free in cytoplasm"],
  "Claiming prokaryotic DNA is single-stranded (ER 7401/1 2023 Q02.2; ER 7401/2 2022 Q01.2).","MS 7401/1 Jun 2023 Q02.2; MS 7401/1 Jun 2019 Q01.1",3)
C(S12,T12,"explain","Give differences between chloroplast DNA and nuclear DNA.",
  "Chloroplast DNA is shorter, has fewer genes, is circular not linear, is not associated with histones, and has no introns, unlike nuclear DNA.",
  ["<b>shorter / fewer genes</b>","<b>circular not linear</b>","<b>not associated with histones</b>","<b>no introns</b>"],"Writing about single v double stranded: ignored.","MS 7401/1 Jun 2019 Q01.1",2)
C(S12,T12,"recall","What is the function of a bacterial capsule?",
  "A slime layer that protects the bacterium from desiccation and from phagocytosis, and helps it stick to surfaces.",
  ["protects against <b>phagocytosis</b>","prevents <b>drying out</b> / sticking to surfaces"],"","Spec 3.2.1.2",2)
C(S12,T12,"data","Some bacteria develop a thicker capsule. Phagocytes bind to murein in the cell wall. Suggest why the thicker capsule helps the bacteria survive.",
  "Phagocytes are less likely to bind to (or be stimulated by) the murein, so phagocytosis is reduced and the bacteria keep dividing by binary fission.",
  ["phagocytes <b>less likely to bind to murein</b>","<b>reduced phagocytosis</b> so bacteria <b>divide / binary fission</b>"],"Saying the bacteria 'undergo mitosis': rejected.","MS 7401/1 Jun 2023 Q02.4; ER 2023",1)
C(S12,T12,"recall","Describe the structure of a virus.",
  "Acellular: genetic material (DNA or RNA) inside a protein coat (capsid), with attachment proteins on the surface. Some have a lipid envelope; retroviruses such as HIV also contain reverse transcriptase.",
  ["<b>genetic material</b> (DNA or RNA)","<b>capsid</b> (protein coat)","<b>attachment proteins</b>"],
  "Saying all viruses have reverse transcriptase (only retroviruses), or giving viruses a capsule or cell-surface membrane (ER 7401/1 2023 Q06.1).","Spec 3.2.1.2; MS 7401/1 Jun 2023 Q06.1",3,"virus")
C(S12,T12,"explain","Why are viruses described as acellular and non-living?",
  "They are not made of cells: no cytoplasm, ribosomes or cell membrane, and no metabolism. They can only replicate inside a host cell, using the host's ribosomes, enzymes and ATP.",
  ["<b>not cells</b> (no cytoplasm / ribosomes / membrane)","<b>no metabolism</b>","only replicate <b>inside host cells</b>"],"","Spec 3.2.1.2",2)
C(S12,T12,"recall","How do viruses replicate?",
  "They do not undergo cell division. The virus attaches to a host cell via attachment proteins and injects its nucleic acid; the host cell's machinery then makes new viral nucleic acid and proteins, which are assembled into new virus particles.",
  ["<b>no cell division</b>","nucleic acid <b>injected</b> into host","<b>host cell</b> replicates virus particles"],"","Spec 3.2.2",2)
C(S12,T12,"recall","Name the cell wall material of bacteria, plants and fungi.",
  "Bacteria: murein (peptidoglycan, a glycoprotein). Plants: cellulose. Fungi: chitin.",
  ["bacteria: <b>murein</b>","plants: <b>cellulose</b>","fungi: <b>chitin</b>"],"","Spec 3.2.1.2",2)
C(S12,T12,"recall","Give two structures found in some bacteria but not all.",
  "Plasmids, capsule, flagella.",["<b>plasmids</b>","<b>capsule</b>","<b>flagella</b>"],"","Spec 3.2.1.2",2)
C(S12,T12,"recall","What are plasmids?",
  "Small loops of DNA separate from the main circular DNA in some bacteria; they often carry genes such as antibiotic resistance and are copied a variable number of times.",
  ["small <b>circular DNA</b> separate from main DNA","e.g. <b>antibiotic resistance</b> genes"],"","Spec 3.2.1.2, 3.2.2",1)

S13 = "3.2.1.3"; T13 = "Microscopy and cell fractionation"
C(S13,T13,"definition","Define magnification and resolution.",
  "Magnification: how many times larger the image is than the real object.<br>Resolution: the minimum distance apart two points can be and still be seen as separate points.",
  ["magnification: <b>image size ÷ actual size</b> / times larger","resolution: <b>minimum distance</b> between two points seen as <b>separate</b>"],
  "Saying higher magnification means more detail: detail depends on resolution.","Spec 3.2.1.3",3)
C(S13,T13,"equation","Give the equation linking magnification, image size and actual size.",
  "Magnification = size of image ÷ size of real object (actual size = image size ÷ magnification). Use the same units for both sizes.",
  ["<b>magnification = image ÷ actual</b>","convert to <b>same units</b>"],"","Spec 3.2.1.3",3)
C(S13,T13,"calculation","A cell 5 μm long has an image length of 25 mm. Calculate the magnification.",
  "25 mm = 25 000 μm. Magnification = 25 000 ÷ 5 = × 5000.",["convert: <b>25 000 μm</b>","<b>× 5000</b>"],"Not converting mm to μm (× 1000).","Spec 3.2.1.3 (MS 1.8)",3)
C(S13,T13,"calculation","An image of a cell is 40 mm long at × 8000. Calculate its actual length in μm.",
  "40 mm = 40 000 μm. Actual = 40 000 ÷ 8000 = 5 μm.",["<b>40 000 μm</b>","÷ 8000 = <b>5 μm</b>"],"Multiplying by the magnification instead of dividing.","Spec 3.2.1.3; MS 7401/1 Jun 2021 Q03.3",3)
C(S13,T13,"calculation","A mitochondrion is 2 μm long. How long is its image at × 12 000, in mm?",
  "Image = actual × magnification = 2 × 12 000 = 24 000 μm = 24 mm.",["image = actual × magnification","<b>24 mm</b>"],"","Spec 3.2.1.3",2)
C(S13,T13,"recall","Give the conversions between mm, μm and nm.",
  "1 mm = 1000 μm; 1 μm = 1000 nm; so 1 mm = 1 000 000 nm. Example: 0.45 mm = 450 μm = 450 000 nm.",
  ["<b>× 1000</b> mm to μm","<b>× 1000</b> μm to nm"],"Unit conversion errors were the main loss of marks in ER 7401/1 2023 Q04.1 and Q08.4.","ER 7401/1 2023",3)
C(S13,T13,"practical","You have a photograph with a scale bar, a ruler and a calculator. Describe how to find the actual length of a structure.",
  "Measure the structure's length and the scale bar's length on the photo (same units). Divide the structure length by the scale bar length, then multiply by the actual length the scale bar represents. (Or: measure, divide by the magnification and convert units.)",
  ["measure structure and <b>divide by image length of scale bar</b>","<b>multiply by actual length of scale bar</b>","OR measure, <b>divide by magnification</b>, convert (× 1000 from mm to μm)"],
  "The scale-bar method was rarely seen; only 13% scored full marks (ER 7401/1 2022 Q03.4).","MS 7401/1 Jun 2022 Q03.4; ER 2022",3)
C(S13,T13,"calculation","A 5 μm scale bar measures 20 mm on a micrograph. A cell measures 64 mm. Calculate its actual length.",
  "64 ÷ 20 = 3.2 scale bars; 3.2 × 5 μm = 16 μm.",["64 ÷ 20 × 5","<b>16 μm</b>"],"","MS 7401/1 Jun 2022 Q03.4 (style)",2)
C(S13,T13,"practical","How is an eyepiece graticule calibrated?",
  "Place a stage micrometer (scale of known length) on the stage. Line up the graticule with it and count how many eyepiece units match a known stage length; calculate the length of one eyepiece unit. Recalibrate at each objective lens (magnification).",
  ["use a <b>stage micrometer</b>","line up and find <b>length of one eyepiece unit</b>","<b>recalibrate</b> for each objective"],"","Spec 3.2.1.3",2)
C(S13,T13,"calculation","40 eyepiece units line up with 100 μm on a stage micrometer. A cell is 18 eyepiece units wide. How wide is it?",
  "1 eyepiece unit = 100 ÷ 40 = 2.5 μm. Cell = 18 × 2.5 = 45 μm.",["1 epu = <b>2.5 μm</b>","<b>45 μm</b>"],"","Spec 3.2.1.3",2)
C(S13,T13,"recall","Give the principles and limitations of the optical (light) microscope.",
  "Light passes through the specimen and is focused by glass lenses. Can view living cells, in colour. Limitation: long wavelength of light gives low resolution (about 0.2 μm), so small organelles such as ribosomes cannot be seen.",
  ["uses <b>light</b> / lenses","<b>living</b> specimens, colour","<b>low resolution</b> because <b>long wavelength</b>"],"","Spec 3.2.1.3",3)
C(S13,T13,"recall","Give the principles and limitations of the transmission electron microscope (TEM).",
  "A beam of electrons, focused by electromagnets, passes through a very thin specimen; denser parts absorb more and look darker. High resolution (about 0.1 nm). Limitations: vacuum so specimens are dead; thin sections; complex staining can cause artefacts; black and white 2D image.",
  ["<b>electrons pass through</b> thin specimen","<b>very high resolution</b>","<b>vacuum</b> so <b>dead</b> specimens","<b>thin</b> sections, <b>artefacts</b>, 2D"],"","Spec 3.2.1.3",3)
C(S13,T13,"recall","Give the principles and limitations of the scanning electron microscope (SEM).",
  "Electrons are directed onto the surface of the specimen and bounce off (are deflected), giving a 3D image of the surface. Lower resolution than TEM; specimen in a vacuum so dead; cannot show internal structures.",
  ["electrons <b>scattered / bounce off surface</b>","<b>3D</b> image","<b>lower resolution than TEM</b>, vacuum"],"","Spec 3.2.1.3",3)
C(S13,T13,"explain","Describe one difference between images from an SEM and a TEM, and explain it.",
  "SEM gives a 3D image of the surface only; TEM gives a 2D image showing internal structures. Because in SEM electrons are deflected (bounce off) the surface, while in TEM electrons pass through the specimen.",
  ["<b>3D with SEM, but 2D with TEM</b> (or surface v internal)","electrons <b>bounce off (SEM)</b> / <b>pass through (TEM)</b>"],
  "Saying only 'SEM is 3D' without 'TEM is 2D': both sides needed. Only 13% got both marks (ER 2022).","MS 7401/1 Jun 2022 Q03.2; ER 2022",3)
C(S13,T13,"explain","Explain why an electron microscope has a higher resolution than an optical microscope.",
  "Electrons have a shorter wavelength than light, so points closer together can be distinguished.",
  ["<b>electrons have a shorter wavelength</b> (than light)","so <b>higher resolution</b>"],
  "Writing 'the electron microscope has a shorter wavelength': rejected; the wavelength belongs to electrons, not the microscope. Do not mention magnification.","MS 7401/1 Jun 2022 Q03.3; MS 7401/1 Jun 2019 Q05.3",3)
C(S13,T13,"explain","Explain why ribosomes cannot be seen with an optical microscope.",
  "The resolution is too low because the wavelength of light is too long.",["<b>resolution too low</b>","<b>wavelength of light too long</b>"],"Saying the magnification is too low.","MS 7401/1 Jun 2021 Q03.1",3)
C(S13,T13,"data","How can you tell a micrograph was taken with an electron microscope?",
  "Structures visible that are below the resolution of a light microscope, e.g. the nuclear envelope, ribosomes, lysosomes, or internal membranes; electron microscopes have greater resolution.",
  ["<b>nuclear membrane / ribosomes / lysosomes / vesicles</b> visible","<b>EM has greater resolution</b>"],
  "Naming a nucleus or mitochondrion (visible with light microscopes too), or 'it is black and white' (ER 7401/1 2023 Q04.2).","MS 7401/1 Jun 2023 Q04.2; ER 2023",2)
C(S13,T13,"definition","What is an artefact in microscopy, and why did it cause problems historically?",
  "A feature in an image that is not part of the specimen but results from preparation (e.g. staining, sectioning, dehydration). Early electron microscopists found it hard to tell artefacts from real organelles until methods improved and results were repeated.",
  ["<b>caused by preparation</b>, not in living cell","hard to distinguish from <b>organelles</b>"],"","Spec 3.2.1.3",1)
C(S13,T13,"practical","Describe how cell fractionation and ultracentrifugation separate organelles.",
  "Homogenise (blend) tissue in a cold, buffered, isotonic solution. Filter to remove debris. Centrifuge at low speed: the heaviest organelles (nuclei) form a pellet. Spin the supernatant at increasing speeds to separate lighter organelles in turn (mitochondria, then ER, then ribosomes).",
  ["<b>homogenise</b> / break open cells","<b>filter</b>","<b>centrifuge</b>; <b>pellet</b> of heaviest first","<b>supernatant</b> respun at <b>increasing speeds</b>"],"","Spec 3.2.1.3; MS 7401/1 Jun 2017 Q07.1",3)
C(S13,T13,"explain","In cell fractionation, explain why the solution is ice-cold, buffered and isotonic.",
  "Cold: reduces enzyme activity, so organelles are not digested. Buffered: keeps pH constant, so enzymes and proteins are not denatured. Isotonic (same water potential): prevents osmosis, so organelles do not burst or shrink.",
  ["<b>cold</b> to <b>reduce enzyme activity</b>","<b>buffer</b> to prevent <b>denaturing</b> / pH change","<b>same water potential</b> to prevent organelles <b>bursting / lysis</b>"],
  "Writing about cells rather than organelles, or using turgor, plasmolysis or crenation: rejected.","MS 7401/1 Jun 2019 Q05.6",3)
C(S13,T13,"recall","In what order do organelles separate during ultracentrifugation of liver cells?",
  "Nuclei first (heaviest), then mitochondria, then lysosomes, then endoplasmic reticulum, then ribosomes (lightest). In plant tissue, chloroplasts come out after nuclei.",
  ["<b>nuclei</b> first","then <b>mitochondria</b>","<b>ribosomes</b> last"],"","Spec 3.2.1.3",2)
C(S13,T13,"practical","Why is the homogenate filtered before centrifuging?",
  "To remove large debris such as whole (unbroken) cells and connective tissue.",["remove <b>whole cells / debris</b>"],"","Spec 3.2.1.3",1)
C(S13,T13,"practical","Describe how you would obtain a sample of chloroplasts from leaves.",
  "Homogenise the leaves in cold, buffered, isotonic solution; filter; centrifuge; spin the supernatant at increasing speeds until the chloroplast fraction is the pellet (after nuclei).",
  ["<b>homogenise / macerate</b>","<b>centrifuge</b>","<b>increasing speeds</b> until chloroplast fraction obtained"],"","MS 7401/1 Jun 2017 Q07.1",2)
C(S13,T13,"practical","Why are specimens stained for optical microscopy, and which stain shows starch grains in plant cells?",
  "Many structures are transparent, so stains add contrast and make structures such as the nucleus (DNA) visible. Iodine in potassium iodide solution stains starch grains blue-black.",
  ["stain makes <b>structures visible</b> / contrast","<b>iodine (in KI)</b> for <b>starch grains</b>"],"Using iodine to stain animal tissue: animal cells do not contain starch.","Spec 3.2.1.3; MS 7401/1 Jun 2020 Q05.3",2)
C(S13,T13,"data","In a thin section of tissue under a microscope, some cells appear to have no nucleus. Suggest why.",
  "The section is a thin slice, so in those cells the nucleus lies in a part of the cell not in the slice (or the nucleus has not taken up stain).",
  ["<b>section / slice</b>; nucleus in another plane","OR nucleus <b>not stained</b>"],"","MS 7401/1 Jun 2020 Q04.2",1)
C(S13,T13,"calculation","A spherical cell has a diameter of 6.0 μm. Calculate its volume (V = 4/3 π r<sup>3</sup>).",
  "r = 3.0 μm. V = 4/3 × π × 3.0<sup>3</sup> = 113 μm<sup>3</sup> (3 s.f.).",["<b>radius = half the diameter</b>","<b>113 μm<sup>3</sup></b>"],"Using the diameter as the radius (ER 7401/1 2023 Q04.1).","MS 7401/1 Jun 2023 Q04.1; ER 2023",2)
C(S13,T13,"explain","Why must TEM specimens be very thin?",
  "So that electrons can pass through them; thick specimens absorb or scatter too many electrons.",["electrons must <b>pass through</b>"],"","Spec 3.2.1.3",1)

S2_ = "3.2.2"; T2_ = "Cell cycle and mitosis"
C(S2_,T2_,"recall","Describe the stages of the cell cycle.",
  "Interphase (G1: cell grows, organelles and proteins made; S: DNA replication; G2: further growth, check DNA), then mitosis (division of the nucleus), then cytokinesis (division of the cytoplasm).",
  ["<b>interphase</b> with <b>DNA replication</b> (S)","<b>mitosis</b>: nuclear division","<b>cytokinesis</b>: cytoplasm divides"],"","Spec 3.2.2",3)
C(S2_,T2_,"recall","What happens during interphase?",
  "DNA replicates (so each chromosome becomes two sister chromatids), organelles are replicated, protein synthesis occurs and the cell grows; ATP is made.",
  ["<b>DNA replication</b>","organelles replicate / cell grows / protein synthesis"],"","Spec 3.2.2; MS 7401/2 Jun 2022 Q04.1",3)
C(S2_,T2_,"recall","Describe what happens in prophase.",
  "Chromosomes condense (shorten and thicken) and become visible, each as two sister chromatids joined at the centromere; the nuclear envelope breaks down; spindle fibres start to form.",
  ["chromosomes <b>condense</b> / become visible","<b>nuclear envelope</b> disappears","<b>spindle</b> forms"],"","Spec 3.2.2",3)
C(S2_,T2_,"recall","Describe what happens in metaphase.",
  "Chromosomes line up on the equator of the cell, attached to spindle fibres by their centromeres.",
  ["chromosomes <b>line up on the equator</b>","<b>attached to spindle</b> by centromeres"],
  "Mentioning homologous pairs: that is meiosis (ER 7401/2 2023 Q07.3).","MS 7401/2 Jun 2023 Q07.3",3,"metaphase")
C(S2_,T2_,"recall","Describe what happens in anaphase.",
  "Centromeres divide; spindle fibres shorten and pull the sister chromatids to opposite poles of the cell (they appear V-shaped).",
  ["<b>centromeres divide</b>","<b>spindle fibres</b> shorten / contract","<b>chromatids</b> pulled to <b>opposite poles</b>"],"Saying chromosomes split.","Spec 3.2.2",3,"anaphase")
C(S2_,T2_,"recall","Describe what happens in telophase and cytokinesis.",
  "Telophase: chromatids (now chromosomes) reach the poles, uncoil and become long and thin; nuclear envelopes re-form. Cytokinesis: the cytoplasm divides to give two genetically identical daughter cells.",
  ["chromosomes at <b>poles</b>, <b>uncoil</b>","<b>nuclear envelopes re-form</b>","<b>cytokinesis</b>: cytoplasm divides"],"","Spec 3.2.2",3)
C(S2_,T2_,"recall","Name the mitosis stage: chromosomes visible and condensed but arranged at random, with no spindle attached.",
  "Prophase.",["<b>prophase</b>"],"","MS 7401/1 Jun 2021 Q04.1",2)
C(S2_,T2_,"explain","A cell is in prophase. Use the appearance of its chromosomes to explain how you know.",
  "Chromosomes are becoming visible because they are still condensing; and they are not lined up (random) because they are not yet attached to spindle fibres.",
  ["chromosomes <b>becoming visible</b> because <b>condensing</b>","<b>not lined up</b> because <b>no spindle attached</b>"],"Giving a feature without the reason: marks are in linked pairs.","MS 7401/1 Jun 2021 Q04.1",2)
C(S2_,T2_,"definition","Define chromosome, chromatid and centromere.",
  "Chromosome: a long molecule of DNA with associated proteins (histones). Chromatid: one of the two identical copies of a replicated chromosome. Centromere: the region where the two sister chromatids are joined and the spindle fibres attach.",
  ["<b>chromatid</b>: one of two <b>identical copies</b>","<b>centromere</b>: joins chromatids / spindle attachment"],"","Spec 3.2.2",2,"chromosome")
C(S2_,T2_,"recall","Why is mitosis important?",
  "It produces two genetically identical daughter cells for growth, repair and replacement of tissues, and asexual reproduction.",
  ["<b>genetically identical</b> daughter cells","<b>growth, repair</b>, asexual reproduction"],"","Spec 3.2.2",2)
C(S2_,T2_,"explain","Give differences between mitosis and meiosis.",
  "Mitosis: one division, two cells, genetically identical, chromosome number maintained (diploid to diploid). Meiosis: two divisions, usually four cells, genetically different, chromosome number halved; only meiosis has separation of homologous chromosomes, crossing over and independent segregation.",
  ["<b>one v two divisions</b>","<b>identical v genetically different</b>","<b>2 v 4 cells</b>","<b>same number v halved</b> (diploid to haploid)"],"Writing about uses (growth, sexual reproduction): ignored.","MS 7401/2 Jun 2019 Q06.2",2)
C(S2_,T2_,"recall","Can all cells in a multicellular organism divide? Give an example.",
  "No. Some specialised cells, e.g. mature nerve cells or red blood cells, cannot divide; new cells come from stem cells that can.",
  ["<b>not all cells divide</b>","e.g. <b>neurones / red blood cells</b>"],"","Spec 3.2.2",1)
C(S2_,T2_,"data","A graph shows the number of cells with each mass of DNA (relative units 1 to 2). Interpret the peaks.",
  "Mass 1: cells in G1 (early interphase), before replication. Between 1 and 2: S phase, DNA partly replicated. Mass 2: G2 or mitosis, each chromosome has two chromatids. Most cells have mass 1 because most of the cycle is interphase.",
  ["<b>1 = G1 / interphase</b>","<b>between 1 and 2 = S phase</b> (replicating)","<b>2 = G2 / mitosis</b>, two chromatids"],
  "Talking about DNA mass rising and falling, rather than numbers of cells (ER 7401/2 2023 Q07.1).","MS 7401/2 Jun 2023 Q07.1; ER 2023",2)
C(S2_,T2_,"definition","What is a tumour?",
  "A mass (lump) of abnormal cells resulting from uncontrolled mitosis (cell division).",
  ["<b>mass / lump of (abnormal) cells</b>","<b>uncontrolled mitosis / cell division</b>"],"Giving only uncontrolled division without 'mass of cells' (ER 7401/1 2022 Q07.1).","MS 7401/1 Jun 2022 Q07.1",3)
C(S2_,T2_,"explain","What is the key difference in cell division in cancer cells?",
  "Cell division (the cell cycle) is uncontrolled.",["<b>uncontrolled</b> cell cycle / division / mitosis"],
  "Writing that cancer cells divide 'faster' instead of uncontrolled; also writing 'growth' is ignored (ER 7401/1 2023 Q06.3).","MS 7401/1 Jun 2023 Q06.3; MS 7401/2 Jun 2023 Q07.2",3)
C(S2_,T2_,"explain","A drug prevents spindle fibres forming. Explain how this stops mitosis.",
  "Chromosomes cannot attach to spindle fibres or line up, so metaphase cannot occur; chromatids cannot be pulled apart, so anaphase cannot occur. Cells cannot divide, so the tumour does not grow.",
  ["chromosomes <b>cannot attach / line up</b>, so <b>no metaphase</b>","chromatids <b>cannot separate</b>, so <b>no anaphase</b>"],"","MS 7401/1 Jun 2019 Q09.1",3)
C(S2_,T2_,"explain","Explain why drugs that target cell division affect cancer cells more than healthy cells, and give a disadvantage.",
  "Cancer cells divide more often (uncontrolled), so they are more affected. Disadvantage: healthy cells that divide (e.g. hair follicles, gut lining, bone marrow) are also damaged, causing side effects.",
  ["cancer cells <b>divide more</b> / uncontrollably","<b>healthy dividing cells</b> also damaged / <b>side effects</b>"],"","MS 7401/1 Jun 2019 Q09.2, Q09.4",2)
C(S2_,T2_,"recall","Describe binary fission in bacteria.",
  "Replication of the circular DNA; replication of plasmids (a variable number of copies); division of the cytoplasm to produce two daughter cells, each with one copy of the circular DNA.",
  ["<b>replication of circular DNA</b>","<b>replication of plasmids</b>","<b>division of cytoplasm</b>"],"Calling it mitosis or mentioning chromosomes: rejected.","MS 7401/1 Jun 2020 Q07.1",3)
C(S2_,T2_,"calculation","A bacterium divides every 20 minutes. Starting with 100 bacteria, how many are there after 3 hours (unlimited resources)?",
  "3 h = 180 min = 9 generations. 100 × 2<sup>9</sup> = 51 200 = 5.12 × 10<sup>4</sup>.",["<b>9</b> divisions","100 × 2<sup>9</sup> = <b>51 200</b>"],"","Spec 3.2.2 (MS 0.5)",1)
C(S2_,T2_,"practical","Required practical 2: describe how to prepare a root tip squash to observe mitosis.",
  "Cut about 5 mm from the tip of a growing root (garlic or onion). Put it in hydrochloric acid (about 1 mol dm<sup>−3</sup>, 60 °C) for a few minutes, then rinse. Place on a slide, add stain (e.g. toluidine blue or acetic orcein), break up the tissue, add a cover slip and squash firmly. View at low then high power.",
  ["use the <b>root tip</b> (meristem)","<b>hydrochloric acid</b> (heated), then rinse","<b>stain</b> (toluidine blue / orcein)","<b>squash</b> under cover slip","observe with <b>optical microscope</b>"],"","Spec 3.2.2 (RP2)",3)
C(S2_,T2_,"practical","In RP2, why are the root tips placed in hydrochloric acid?",
  "To break down the links between cells (middle lamella), separating the cells so they can be squashed into a single layer and the stain can enter; it also stops mitosis.",
  ["<b>separate cells</b> / break down links between cell walls","lets <b>stain</b> in / cells easily <b>squashed</b>","<b>stops mitosis</b>"],
  "Writing 'to kill bacteria', 'increase mitosis' or 'neutralise': only a third scored (ER 7401/1 2023 Q08.1).","MS 7401/1 Jun 2023 Q08.1; ER 2023",3)
C(S2_,T2_,"practical","In RP2, why use the root tip and why squash it?",
  "The root tip (meristem) is where cells are actively dividing by mitosis. Squashing spreads the cells into a single layer so light passes through and individual cells and chromosomes can be seen.",
  ["root tip: <b>cells dividing</b>","squash: <b>single layer of cells</b> so light passes through"],"","Spec 3.2.2 (RP2)",2)
C(S2_,T2_,"calculation","In a field of view, 18 of 120 cells are in mitosis. Calculate the mitotic index.",
  "Mitotic index = number of cells in mitosis ÷ total number of cells = 18 ÷ 120 = 0.15.",["MI = cells in mitosis ÷ total cells","<b>0.15</b>"],"","Spec 3.2.2 (RP2, MS 0.3)",3)
C(S2_,T2_,"practical","Describe how you would determine a reliable mitotic index for a tissue.",
  "Count the cells in mitosis in a field of view and divide by the total number of cells in that field of view. Repeat for many (at least 5) fields of view selected at random, and calculate a mean.",
  ["count <b>cells in mitosis</b> in a <b>field of view</b>","<b>divide by total</b> cells in field of view","<b>repeat many / at least 5</b> fields, <b>at random</b>"],
  "Not using the term 'field of view' (max 1), and saying 'repeat' without how many.","MS 7401/1 Jun 2022 Q07.2; ER 2022",3)
C(S2_,T2_,"calculation","12 of 200 cells are in metaphase. The cell cycle lasts 20 hours. Estimate how long metaphase lasts, in minutes.",
  "Proportion = 12 ÷ 200 = 0.06. 0.06 × 20 h = 1.2 h = 72 minutes.",["proportion × cycle length","<b>72 minutes</b>"],"","Spec 3.2.2 (MS 0.3)",2)
C(S2_,T2_,"practical","Give safety precautions for the root tip squash practical.",
  "Wear eye protection (goggles) and gloves when handling hydrochloric acid; add water to (dilute) acid spills immediately; do not pour acid down the sink; take care with the hot water bath and with the scalpel.",
  ["<b>eye protection</b>","<b>gloves</b>","<b>add water to spills</b> immediately","do not pour down sink"],
  "Writing 'clear up the spill' or 'use more dilute acid' (ER 7401/1 2023 Q08.2).","MS 7401/1 Jun 2023 Q08.2; ER 2023",2)
C(S2_,T2_,"practical","Mean mitotic index is compared at two distances from the root tip. Give a null hypothesis and a suitable statistical test.",
  "Null hypothesis: there is no difference between the mean mitotic index at the two distances. Test: Student's t-test (comparing two means).",
  ["<b>no difference</b> between the means","<b>t-test</b>"],"Choosing chi-squared or correlation, or calling standard deviation a test.","MS 7401/1 Jun 2023 Q08.3; ER 2023",2)
C(S2_,T2_,"practical","Name control variables when comparing mitotic index in root tips of two species.",
  "Roots of the same age; same growing conditions; same distance from the root tip; same time in, temperature and concentration of acid; same squash pressure; several fields of view for each.",
  ["same <b>age</b> / growing conditions","same <b>distance from tip</b>","same <b>acid time / temperature / concentration</b>"],"","MS 7401/1 Jun 2023 Q08.5",1)
C(S2_,T2_,"recall","During which stage of the cell cycle is DNA replicated, and why must it happen before mitosis?",
  "In interphase (S phase). So each chromosome consists of two identical sister chromatids, and each daughter cell receives a full, identical copy of the DNA.",
  ["<b>interphase</b> (S phase)","each daughter cell gets <b>identical copy</b>"],"","Spec 3.2.2",2)

S3_ = "3.2.3"; T3_ = "Transport across membranes"
C(S3_,T3_,"recall","Describe the fluid-mosaic model of membrane structure.",
  "A phospholipid bilayer with proteins scattered through it (intrinsic proteins spanning the bilayer, extrinsic on the surface), plus glycoproteins, glycolipids and cholesterol. 'Fluid' because phospholipids and proteins can move; 'mosaic' because proteins are scattered like tiles.",
  ["<b>phospholipid bilayer</b>","<b>proteins</b> (channel / carrier), <b>glycoproteins</b>, <b>glycolipids</b>","<b>cholesterol</b>","<b>fluid</b>: molecules move; <b>mosaic</b>: proteins scattered"],"","Spec 3.2.3",3)
C(S3_,T3_,"recall","What is the role of cholesterol in membranes?",
  "It binds to the fatty acid tails of phospholipids, restricting their movement; this makes the membrane less fluid and more rigid, and reduces permeability to water and ions.",
  ["<b>restricts movement</b> of other molecules","affects <b>fluidity / rigidity / permeability</b>"],"","Spec 3.2.3; MS 7401/2 Jun 2019 Q09.2",2)
C(S3_,T3_,"recall","What are the roles of glycoproteins and glycolipids in the membrane?",
  "They act as receptors and antigens, allowing cell recognition and cell signalling (e.g. hormone binding); they help cells attach to each other.",
  ["<b>cell recognition</b> / antigens","<b>receptors</b> for signalling"],"","Spec 3.2.3",2)
C(S3_,T3_,"definition","Define simple diffusion.",
  "The net movement of molecules or ions from a region of higher concentration to a region of lower concentration (down a concentration gradient). Passive: no ATP needed.",
  ["<b>net movement</b>","<b>high to low concentration</b> / down a gradient","<b>passive</b>"],"Writing 'along' a gradient: rejected; write 'down'.","Spec 3.2.3; MS 7401/1 Jun 2022 Q04.1",3)
C(S3_,T3_,"explain","Which substances can diffuse directly across the phospholipid bilayer, and which cannot? Explain.",
  "Small, non-polar or lipid-soluble molecules (O<sub>2</sub>, CO<sub>2</sub>, steroids) pass through the hydrophobic core. Polar, charged or large molecules (ions, glucose) cannot; they need channel or carrier proteins.",
  ["bilayer allows <b>non-polar / lipid-soluble</b> (O<sub>2</sub>, CO<sub>2</sub>)","bilayer prevents <b>polar / charged</b> substances","<b>proteins</b> let polar / charged substances cross"],"","MS 7401/2 Jun 2019 Q09.2",3)
C(S3_,T3_,"definition","Define facilitated diffusion.",
  "Passive movement of molecules or ions down a concentration gradient through channel or carrier proteins in the membrane. No ATP used.",
  ["<b>down a concentration gradient</b>","through <b>channel or carrier proteins</b>","<b>passive</b> / no ATP"],"","Spec 3.2.3",3)
C(S3_,T3_,"explain","Compare channel proteins and carrier proteins.",
  "Channel proteins form water-filled pores that let specific ions or polar molecules through; their shape and charge determine which. Carrier proteins bind a specific molecule and change shape to move it across; carriers are used in facilitated diffusion and active transport.",
  ["channel: <b>pore</b>, specific by <b>shape / charge</b>","carrier: <b>binds</b> molecule and <b>changes shape</b>","carriers also for <b>active transport</b>"],"","Spec 3.2.3; MS 7401/2 Jun 2019 Q09.2",3)
C(S3_,T3_,"definition","Define osmosis.",
  "The net movement of water molecules from a region of higher water potential to a region of lower water potential across a partially permeable membrane.",
  ["<b>water</b> molecules","<b>higher to lower water potential</b>","across a <b>partially permeable membrane</b>"],
  "Writing 'semi-permeable' or describing it in terms of concentration of water only.","Spec 3.2.3",3)
C(S3_,T3_,"definition","What is water potential and what is the water potential of pure water?",
  "Water potential (Ψ) is the tendency of water to move out of a solution (pressure of water molecules), measured in kPa. Pure water has the highest value, 0 kPa; adding solute makes it more negative.",
  ["<b>pure water = 0 kPa</b> (highest)","solutes make Ψ <b>more negative</b>"],"","Spec 3.2.3",3)
C(S3_,T3_,"data","A cell has Ψ = −400 kPa and is placed in a solution with Ψ = −700 kPa. In which direction does water move?",
  "Out of the cell into the solution by osmosis, from higher (less negative) to lower (more negative) water potential.",
  ["water moves <b>out of the cell</b>","<b>from higher to lower</b> (less to more negative) Ψ"],"Treating −700 as higher than −400.","Spec 3.2.3",3)
C(S3_,T3_,"explain","Describe and explain what happens to animal and plant cells in a solution with a higher water potential than the cell.",
  "Water enters by osmosis. Animal cells (no cell wall) swell and may burst (lyse). Plant cells swell and become turgid; the cellulose cell wall stops them bursting.",
  ["water enters by <b>osmosis</b>","animal cell <b>bursts / lysis</b>","plant cell <b>turgid</b>, wall prevents bursting"],"","Spec 3.2.3",2)
C(S3_,T3_,"explain","Potato tissue loses mass in 0.8 mol dm<sup>−3</sup> sucrose. Explain why.",
  "The sucrose solution has a lower (more negative) water potential than the potato cytoplasm, so water moves out of the potato cells into the solution by osmosis.",
  ["solution has <b>lower / more negative water potential</b> than potato","water <b>moves out</b> by <b>osmosis</b>"],"Saying sucrose moves into the potato.","MS 7401/1 Jun 2017 Q08.4",3)
C(S3_,T3_,"definition","Define active transport.",
  "Movement of molecules or ions into or out of a cell from a region of lower concentration to a region of higher concentration (against a gradient), using ATP and carrier proteins.",
  ["<b>against a concentration gradient</b> (low to high)","uses <b>ATP</b> (hydrolysis)","<b>carrier proteins</b>"],"","Spec 3.2.3",3)
C(S3_,T3_,"explain","Give differences between active transport and facilitated diffusion.",
  "Active transport moves substances against a concentration gradient; facilitated diffusion moves them down it. Active transport needs ATP (hydrolysis); facilitated diffusion is passive. Active transport uses only carrier proteins; facilitated diffusion uses channel or carrier proteins.",
  ["<b>against v down</b> a gradient","<b>ATP v no ATP</b>","<b>carriers only v channels or carriers</b>"],"","Spec 3.2.3",3)
C(S3_,T3_,"explain","Describe the co-transport of glucose (or amino acids) into the blood from the ileum.",
  "Sodium ions are actively transported out of the epithelial cell into the blood, creating a sodium ion concentration gradient. Na<sup>+</sup> moves into the cell from the lumen down this gradient through a co-transporter protein, carrying glucose with it (against its gradient). Glucose then moves into the blood by facilitated diffusion.",
  ["Na<sup>+</sup> <b>actively transported</b> out of cell into <b>blood</b>","creates <b>Na<sup>+</sup> concentration / diffusion gradient</b>","<b>co-transport</b> of Na<sup>+</sup> with glucose","glucose into blood by <b>facilitated diffusion</b>"],
  "Describing digestion, or saying the amino acids or glucose are actively transported without explaining the role of sodium ions (ER 7401/1 2022 Q01.2).","MS 7401/1 Jun 2022 Q01.2; ER 2022",3)
C(S3_,T3_,"explain","Explain how microvilli and mitochondria help epithelial cells of the ileum absorb substances.",
  "Microvilli (folds of the cell-surface membrane) increase the surface area for more channel and carrier proteins, so faster diffusion, facilitated diffusion and co-transport. Many mitochondria release ATP for active transport.",
  ["microvilli <b>increase surface area</b> for diffusion / <b>more carrier / channel proteins</b>","<b>mitochondria</b> release <b>ATP</b> for <b>active transport</b>"],
  "Confusing microvilli with villi: microvilli are not 'thin-walled' or 'one cell thick' (ER 7401/2 2022 Q03.1).","MS 7401/2 Jun 2022 Q03.1; ER 2022",3)
C(S3_,T3_,"explain","Explain how surface area, number of proteins and gradient affect the rate of movement across membranes.",
  "Larger surface area: more space for diffusion and more proteins. More channel / carrier proteins: more facilitated diffusion or active transport. Steeper concentration (or water potential) gradient: faster diffusion (or osmosis).",
  ["<b>larger surface area</b>, faster","<b>more channel / carrier proteins</b>, faster","<b>steeper gradient</b>, faster"],"","Spec 3.2.3",3)
C(S3_,T3_,"data","Rate of facilitated diffusion rises with concentration gradient, then levels off. Explain the plateau.",
  "All the channel / carrier proteins are in use (saturated), so the number of proteins is the limiting factor.",
  ["<b>all carrier / channel proteins in use</b>","number of proteins <b>limiting</b>"],"","Spec 3.2.3",2)
C(S3_,T3_,"practical","Required practical 3: describe how to find the water potential of potato tissue.",
  "Make a dilution series of sucrose solutions. Cut equal-sized potato cylinders, blot and weigh each. Place in each solution at the same temperature for the same time (e.g. 24 h). Blot dry and reweigh. Calculate percentage change in mass and plot against concentration. Where the line crosses zero change, the solution has the same water potential as the tissue; convert this concentration to water potential.",
  ["<b>dilution series</b> of sucrose","<b>blot and weigh</b> before and after","calculate <b>% change in mass</b>","plot and read <b>concentration at zero change</b> (intercept)","convert to <b>water potential</b>"],"","Spec 3.2.3 (RP3)",3)
C(S3_,T3_,"practical","In RP3, why are the potato cylinders blotted before weighing?",
  "To remove surface solution, so only the mass of the tissue (water inside cells) is measured consistently.",["remove <b>surface water / solution</b>"],"","Spec 3.2.3 (RP3)",2)
C(S3_,T3_,"practical","Why is percentage change in mass used rather than change in mass?",
  "The cylinders may have different starting masses, so percentage change allows a fair comparison.",["<b>different initial masses</b>","allows <b>comparison</b>"],"","Spec 3.2.3 (RP3)",3)
C(S3_,T3_,"calculation","A potato cylinder had a mass of 2.50 g before and 2.20 g after. Calculate the percentage change in mass.",
  "(2.20 − 2.50) ÷ 2.50 × 100 = −12.0%.",["(final − initial) ÷ initial × 100","<b>−12.0%</b> (negative sign)"],"Dividing by the final mass, or dropping the negative sign.","Spec 3.2.3 (RP3)",3)
C(S3_,T3_,"practical","Describe how to use your RP3 graph to find the water potential of the tissue.",
  "Read off (interpolate) the sucrose concentration where the line crosses 0% change in mass (or a mass ratio of 1). At this concentration there is no net osmosis, so the water potential of the tissue equals that of the solution. Convert the concentration to water potential using a table or graph.",
  ["<b>interpolate</b> at <b>zero change</b> / ratio of 1","<b>convert concentration to water potential</b>"],"Writing 'plot a graph' unqualified.","MS 7401/1 Jun 2021 Q08.4",3)
C(S3_,T3_,"calculation","Describe how to make 30 cm<sup>3</sup> of 0.25 mol dm<sup>−3</sup> sucrose from 1.0 mol dm<sup>−3</sup> stock.",
  "Volume of stock = 0.25 ÷ 1.0 × 30 = 7.5 cm<sup>3</sup>; add 22.5 cm<sup>3</sup> distilled water.",["<b>7.5 cm<sup>3</sup></b> stock","<b>22.5 cm<sup>3</sup></b> water"],"Dilution calculations were poorly answered (ER 7401/2 2023 Q08.1).","Spec 3.2.3 (RP3); ER 7401/2 2023",2)
C(S3_,T3_,"practical","Required practical 4: describe how to investigate the effect of temperature on membrane permeability using beetroot.",
  "Cut beetroot into equal-sized cubes and wash to remove pigment from damaged cells. Place one cube in the same volume of water at each temperature (water baths) for the same time. Remove the cube and measure the absorbance of the solution with a colorimeter (blue/green filter). Higher absorbance means more pigment leaked, so a more permeable membrane.",
  ["<b>equal-sized</b> beetroot pieces, <b>washed</b>","<b>range of temperatures</b>, same volume and time","measure <b>absorbance</b> with a <b>colorimeter</b>","more pigment = <b>more permeable</b>"],"","Spec 3.2.3 (RP4)",3)
C(S3_,T3_,"explain","Explain why beetroot membranes become more permeable at high temperature.",
  "Phospholipids gain kinetic energy and move more, so the bilayer becomes more fluid and gaps appear. Above about 40 °C, membrane proteins denature (channel and carrier proteins lose their tertiary structure), leaving holes, so pigment leaks out.",
  ["phospholipids <b>more fluid</b> / more movement","<b>proteins denature</b>","<b>pigment leaks</b> out"],"","Spec 3.2.3 (RP4)",3)
C(S3_,T3_,"explain","Explain why ethanol increases the permeability of cell membranes.",
  "Ethanol is a solvent that dissolves (disrupts) the lipids in the membrane, so the bilayer loses its structure and substances leak out.",
  ["<b>dissolves / disrupts phospholipids</b>","membrane loses structure, <b>more permeable</b>"],"","Spec 3.2.3 (RP4)",2)
C(S3_,T3_,"practical","In RP4, why are beetroot pieces washed before the experiment, and which variables are controlled?",
  "Washing removes pigment released from cells cut open during preparation, so only pigment leaking through membranes is measured. Control: size / surface area of pieces, volume of water, time, beetroot source, colorimeter filter.",
  ["wash to remove pigment from <b>cut / damaged cells</b>","control <b>size / surface area</b>, <b>volume</b>, <b>time</b>"],"","Spec 3.2.3 (RP4)",2)
C(S3_,T3_,"explain","Explain why osmosis is faster at 30 °C than at 15 °C.",
  "Water molecules have more kinetic energy at higher temperature, so they move faster and more osmosis occurs in the time available.",["more <b>kinetic energy</b>","<b>faster / more osmosis</b>"],"","MS 7401/1 Jun 2021 Q08.2",2)
C(S3_,T3_,"data","A de-shelled egg increased in mass in vinegar. What does this show about water potential?",
  "Water moved into the egg by osmosis, so the egg's water potential was lower than that of the vinegar (vinegar's was higher).",
  ["water moved <b>in by osmosis</b>","egg <b>Ψ lower</b> than vinegar"],"","MS 7401/1 Jun 2021 Q08.3",2)
C(S3_,T3_,"recall","Do the membranes around organelles have a different structure from the cell-surface membrane?",
  "No: all membranes (cell-surface and organelle membranes) have the same basic structure, a phospholipid bilayer with proteins (fluid mosaic).",
  ["<b>same basic structure</b>"],"","Spec 3.2.3",1)
C(S3_,T3_,"explain","Explain why the increased surface area of a cell's membrane would speed up transport.",
  "More surface area provides more room for diffusion and for more channel and carrier proteins, so more molecules cross per unit time.",
  ["<b>more surface area</b> for diffusion","<b>more channel / carrier proteins</b>"],"Writing about the 'thin membrane' without linking to diffusion distance.","Spec 3.2.3; MS 7401/2 Jun 2019 Q09.2",2)
C(S3_,T3_,"explain","Why does a protein spanning a membrane need a specific tertiary structure?",
  "Its tertiary structure positions hydrophobic R groups within the bilayer and hydrophilic ones facing the water, and gives the channel or binding site a specific shape so only certain substances pass.",
  ["<b>tertiary structure</b> lets it <b>span the bilayer</b>","specific <b>shape / charge</b> of channel"],"","MS 7401/1 Jun 2023 Q09.4; MS 7401/2 Jun 2023 Q02.2",1)
C(S3_,T3_,"explain","In muscle cells during exercise, more glucose enters cells. Explain how this happens.",
  "Increased respiration uses glucose, keeping its concentration low inside the cell and maintaining a concentration gradient; more glucose transporter (channel / carrier) proteins are inserted into the membrane; glucose enters by facilitated diffusion. More ATP for muscle contraction.",
  ["more <b>respiration</b>, more <b>ATP</b> for contraction","<b>concentration gradient</b> maintained","<b>more transporter proteins</b>","<b>facilitated diffusion</b>"],"Only describing transporter proteins moving, not their increased number (ER 7401/1 2023 Q09.3).","MS 7401/1 Jun 2023 Q09.3; ER 2023",2)

S4 = "3.2.4"; T4 = "Immune system"
C(S4,T4,"definition","What is an antigen?",
  "A foreign protein (or other molecule) that stimulates an immune response leading to the production of antibodies.",
  ["<b>foreign</b> protein / molecule","<b>stimulates an immune response</b> / antibody production"],"","Spec 3.2.4",3)
C(S4,T4,"recall","What do proteins on cell surfaces allow the immune system to identify?",
  "Pathogens; cells from other organisms of the same species (e.g. transplants); abnormal body cells (e.g. cancer cells); toxins.",
  ["<b>pathogens</b>","<b>cells from other individuals</b> (same species)","<b>abnormal body cells</b>","<b>toxins</b>"],"","Spec 3.2.4",3)
C(S4,T4,"recall","Give examples of non-pathogen cells that T cells respond to.",
  "Cells from other organisms (transplants), abnormal or cancer cells, and cells infected by viruses (which display viral antigens).",
  ["<b>transplanted</b> cells","<b>cancer / abnormal</b> cells","<b>virus-infected</b> cells"],"","MS 7401/1 Jun 2020 Q03.2",2)
C(S4,T4,"explain","Explain how antigen variability affects disease and its prevention.",
  "Mutations change the antigen (e.g. in flu virus). Memory cells and antibodies from earlier infection or vaccination are no longer complementary, so there is no secondary response, people can be reinfected, and new vaccines are needed.",
  ["<b>mutation</b> changes antigen shape","existing <b>memory cells / antibodies not complementary</b>","reinfection; <b>new vaccines</b> needed"],
  "Writing 'the disease mutated': it is the virus or pathogen that mutates (ER 7401/1 2022 Q09.4).","Spec 3.2.4; ER 7401/1 2022 Q09.4",3)
C(S4,T4,"explain","Describe phagocytosis of a pathogen.",
  "The phagocyte recognises the pathogen's antigens and engulfs it, forming a phagosome (vesicle). A lysosome fuses with the phagosome and releases lysozymes (hydrolytic enzymes), which hydrolyse the pathogen. The antigens are then presented on the phagocyte's surface.",
  ["<b>engulfs</b> pathogen","forms <b>phagosome / vesicle</b> which <b>fuses with lysosome</b>","<b>lysozymes / hydrolytic enzymes</b> digest / hydrolyse"],
  "Writing 'taken in' instead of engulfed: ignored.","MS 7401/1 Jun 2020 Q03.1",3)
C(S4,T4,"explain","Describe the role of lysosomes in destroying a pathogen inside a phagocyte.",
  "Lysosomes fuse with the vesicle (phagosome) containing the pathogen and release hydrolytic enzymes (lysozymes) that digest it. Lysosomes are formed by the Golgi apparatus.",
  ["<b>lysosomes</b>","<b>fuse with vesicle / phagosome</b>","release <b>hydrolytic enzymes</b>"],"","MS 7401/1 Jun 2021 Q03.2",3)
C(S4,T4,"definition","What is an antigen-presenting cell?",
  "A cell that displays foreign antigens on its surface, e.g. a phagocyte after engulfing a pathogen, a virus-infected cell, or a B cell, so that T cells with complementary receptors can bind.",
  ["<b>displays foreign antigens</b> on its surface","e.g. <b>phagocyte</b>, infected cell, B cell"],"","Spec 3.2.4",3)
C(S4,T4,"explain","Describe the cellular response involving T lymphocytes.",
  "Phagocytes (antigen-presenting cells) display the antigen. A helper T cell with a complementary receptor binds to it and is activated; it divides by mitosis to form a clone. Helper T cells stimulate cytotoxic T cells (to kill infected cells), B cells (to divide and secrete antibodies) and phagocytes (to engulf pathogens).",
  ["<b>antigen-presenting cell</b>","<b>helper T cell</b> with <b>complementary receptor</b> binds","<b>clones by mitosis</b>","stimulates <b>cytotoxic T cells, B cells, phagocytes</b>"],"","Spec 3.2.4",3)
C(S4,T4,"recall","Give one role of a helper T cell.",
  "Stimulating cytotoxic T cells; or stimulating B cells to divide (clonal selection) and become plasma cells; or stimulating phagocytes.",
  ["stimulates <b>cytotoxic T cells</b> / <b>B cells</b> / <b>phagocytes</b>"],"","MS 7401/1 Jun 2023 Q04.3",3)
C(S4,T4,"recall","What is the role of cytotoxic T cells?",
  "They kill abnormal or virus-infected body cells that display foreign antigens (e.g. by releasing perforin, which makes holes in the cell-surface membrane).",
  ["<b>kill infected / abnormal cells</b>"],"","Spec 3.2.4",2)
C(S4,T4,"explain","Describe the humoral response.",
  "A B cell with a complementary antibody on its surface binds the antigen, takes it in and presents it. A helper T cell binds and stimulates the B cell to divide by mitosis (clonal selection). The clones become plasma cells, which secrete monoclonal antibodies specific to the antigen, and memory cells.",
  ["B cell with <b>complementary</b> antibody binds antigen","<b>helper T cell</b> stimulates B cell","<b>clonal selection</b>, divides by <b>mitosis</b>","<b>plasma cells</b> secrete antibodies; <b>memory cells</b> formed"],"","Spec 3.2.4; MS 7401/1 Jun 2021 Q09.3",3)
C(S4,T4,"definition","What is clonal selection?",
  "The selection of the specific B (or T) lymphocyte whose receptor is complementary to the antigen, which then divides by mitosis to produce many identical cells (a clone).",
  ["B cell with <b>complementary</b> receptor <b>selected</b>","divides by <b>mitosis</b> into a <b>clone</b>"],"","Spec 3.2.4",2)
C(S4,T4,"recall","Compare the roles of plasma cells and memory cells.",
  "Plasma cells secrete large amounts of antibody quickly (primary response) and are short-lived. Memory cells stay in the blood for a long time and divide rapidly into plasma cells on re-exposure (secondary response).",
  ["plasma cells: <b>secrete antibodies</b>","memory cells: <b>remain</b>, divide rapidly on <b>re-infection</b>"],"","Spec 3.2.4",3)
C(S4,T4,"explain","Explain the differences between the primary and secondary immune responses.",
  "Primary response is slow, with a lag while the few specific B and T cells undergo clonal selection; symptoms may occur. Secondary response is faster and produces more antibody, because many memory cells are already present and divide rapidly into plasma cells; the pathogen is destroyed before symptoms.",
  ["primary: <b>slower</b>, fewer antibodies","secondary: <b>faster</b>, <b>higher concentration of antibodies</b>","due to <b>memory cells</b>","no <b>symptoms</b> in secondary"],"","Spec 3.2.4; MS 7401/2 Jun 2019 Q04.3",3)
C(S4,T4,"definition","What is an antibody?",
  "A protein (immunoglobulin) produced by plasma cells that binds specifically to a complementary antigen to form an antigen-antibody complex.",
  ["<b>protein</b>","<b>binds specifically</b> to <b>complementary antigen</b>","forms <b>antigen-antibody complex</b>"],"","Spec 3.2.4",3)
C(S4,T4,"recall","Describe the structure of an antibody.",
  "Quaternary protein of four polypeptide chains (two heavy, two light) held by disulfide bridges, Y-shaped. Each tip has a variable region forming an antigen-binding site; the rest is the constant region; there is a hinge region.",
  ["<b>four polypeptides</b> (2 heavy, 2 light)","<b>disulfide bridges</b>","<b>variable region</b> / <b>antigen-binding site</b>","<b>constant region</b>"],"","Spec 3.2.4",3,"antibody")
C(S4,T4,"recall","Where are the antigen-binding sites on an antibody?",
  "At the tips of the two arms of the Y (the variable regions).",["at the <b>ends of the Y</b> arms (variable regions)"],"","MS 7401/1 Jun 2020 Q03.3",2)
C(S4,T4,"explain","Explain why each antibody binds only one antigen.",
  "The variable region has a specific amino acid sequence (primary structure), giving a specific tertiary structure, so the antigen-binding site is complementary to only one antigen.",
  ["<b>variable region</b> has specific <b>amino acid sequence</b>","specific <b>tertiary structure</b> / binding site","<b>complementary</b> to one antigen"],"Writing 'active site' for antibodies: rejected (ER 7401/2 2022 Q03.3).","Spec 3.2.4; ER 7401/2 2022",3)
C(S4,T4,"recall","What is the function of the disulfide bridges in an antibody?",
  "They join (hold together) the polypeptide chains, preventing them separating.",["<b>join polypeptides</b> together"],"","MS 7401/1 Jun 2020 Q03.4",2)
C(S4,T4,"explain","Describe how antibodies lead to the destruction of bacteria.",
  "Antibodies bind to antigens, forming antigen-antibody complexes. Each antibody has two binding sites, so it binds several bacteria, causing agglutination (clumping). Antibodies act as markers attracting phagocytes, which engulf the clumped bacteria.",
  ["<b>bind to antigens</b> / act as <b>markers</b>","<b>agglutination / clumping</b>","<b>attract phagocytes</b> / phagocytosis"],"Writing 'clotting' instead of agglutination: rejected.","MS 7401/2 Jun 2019 Q04.1",3,"agglut")
C(S4,T4,"definition","What is a vaccine and how does it give protection?",
  "A preparation containing antigens (dead, attenuated or inactive pathogens, or isolated antigens). It stimulates a primary immune response, producing memory cells. On later infection, memory cells give a rapid secondary response, so antibodies destroy the pathogen before symptoms develop.",
  ["contains <b>antigens</b> (dead / weakened pathogen)","produces <b>memory cells</b>","<b>secondary response</b>: faster, more antibodies, <b>no symptoms</b>"],"","Spec 3.2.4",3)
C(S4,T4,"definition","What is herd immunity?",
  "When a large enough proportion of the population is vaccinated, the pathogen cannot spread easily, so non-vaccinated individuals are also protected (spread of disease is reduced).",
  ["<b>large proportion vaccinated</b>","<b>reduces spread</b>, protects <b>unvaccinated</b>"],"Mentioning herd immunity without saying it reduces spread (ER 7401/1 2022 Q09.3).","MS 7401/1 Jun 2022 Q09.3; ER 2022",3)
C(S4,T4,"explain","Why does a tetanus vaccine protect individuals but give no herd immunity?",
  "Tetanus is not passed from person to person (it enters through wounds from the soil), so vaccination protects only the vaccinated individual; it cannot reduce spread in the population.",
  ["<b>not transmitted between people</b>","<b>only protects the individual</b>"],"Claiming herd immunity for tetanus.","MS 7401/1 Jun 2022 Q09.3",1)
C(S4,T4,"explain","Explain why several doses of a vaccine are given.",
  "Each dose produces more memory cells, so on infection there is a higher concentration of antibodies and more rapid antibody production.",
  ["<b>more memory cells</b>","<b>higher concentration</b> / <b>more rapid production</b> of antibodies"],
  "Writing 'stronger' or 'faster immune response' without memory cells and antibodies.","MS 7401/1 Jun 2022 Q09.5; ER 2022",3)
C(S4,T4,"explain","Compare active and passive immunity.",
  "Active: the body's own lymphocytes make antibodies after exposure to an antigen (natural infection or vaccination); memory cells form, so long-term, but slow to develop. Passive: antibodies come from another source (placenta, breast milk, injection); no memory cells, so immediate but short-term.",
  ["active: <b>own antibodies</b>, <b>memory cells</b>, <b>long-term</b>, slow","passive: antibodies <b>introduced</b>, <b>no memory cells</b>, <b>short-term</b>, immediate"],"","Spec 3.2.4",3)
C(S4,T4,"explain","Explain how antibodies crossing the placenta protect a fetus.",
  "Antibodies from the mother are complementary to and bind specifically to pathogens or antigens that cross the placenta, giving the fetus passive immunity: immediate protection without the fetus's own response.",
  ["antibodies <b>bind specifically / complementary</b>","to <b>antigens crossing the placenta</b>","<b>passive immunity</b> / immediate protection"],"Not realising the antigens must also cross the placenta (ER 2022).","MS 7401/1 Jun 2022 Q09.2; ER 2022",2)
C(S4,T4,"explain","Why is passive immunity short-lived?",
  "The antibodies are not replaced: they are broken down, and no memory cells or plasma cells are made because the person's immune system was not stimulated.",
  ["antibodies <b>broken down</b>, not replaced","<b>no memory cells</b>"],"","Spec 3.2.4",2)
C(S4,T4,"explain","Discuss ethical issues in the use of vaccines.",
  "Testing on animals; trials on humans (who, informed consent, side effects); whether vaccination should be compulsory; risk of side effects for individuals versus benefit to the population; fair access in poorer countries.",
  ["<b>animal testing</b>","<b>side effects</b> / human trials","<b>compulsory</b> or not / access"],"","Spec 3.2.4",2)
C(S4,T4,"data","An HPV vaccine is offered to girls at 10 to 12. Give arguments for also vaccinating boys at this age.",
  "For: boys can be infected and transmit HPV, so vaccinating them reduces transmission to girls and gives herd immunity (above about 50% vaccinated); boys can also get HPV-related cancers; it must be given before exposure (before sexual activity). Against: boys are at lower risk of cancer from HPV (cervical cancer only affects females); possible side effects.",
  ["given <b>before exposure</b>","<b>reduces transmission</b> / <b>herd immunity</b>","boys <b>can be infected</b> / get cancer","against: <b>lower risk</b> in boys / <b>side effects</b>"],"Giving only one side: an evaluation needs both (ER 7401/1 2023 Q06.4).","MS 7401/1 Jun 2023 Q06.4; ER 2023",1)
C(S4,T4,"recall","Describe the structure of HIV.",
  "RNA genome and the enzyme reverse transcriptase inside a protein capsid, surrounded by a lipid envelope (from host cell membrane) with attachment proteins (e.g. gp120) embedded.",
  ["<b>RNA</b> genome","<b>reverse transcriptase</b>","<b>capsid</b>","<b>lipid envelope</b> with <b>attachment proteins</b>"],"","Spec 3.2.4; MS 7401/1 Jun 2022 Q03.6",3,"hiv")
C(S4,T4,"explain","Describe how HIV replicates.",
  "Attachment proteins bind to receptors (CD4) on helper T cells. The RNA (and enzymes) enter the cell. Reverse transcriptase converts the viral RNA to DNA, which is inserted into the host DNA. The host cell makes viral proteins (capsid, enzymes) and RNA; new virus particles are assembled and released from the cell.",
  ["attachment proteins bind <b>receptors on helper T cells</b>","<b>RNA enters</b> cell","<b>reverse transcriptase</b> converts <b>RNA to DNA</b>","<b>viral proteins</b> made","virus particles <b>assembled and released</b>"],"","MS 7401/1 Jun 2021 Q02.2",3)
C(S4,T4,"explain","Explain how HIV causes the symptoms of AIDS.",
  "HIV infects and destroys helper T cells. With few helper T cells, B cells and cytotoxic T cells are not stimulated, so few antibodies are made and the immune system fails. The person develops opportunistic infections (e.g. pneumonia, TB) and cancers, which cause the symptoms and death.",
  ["<b>kills helper T cells</b>","<b>B cells / cytotoxic T cells not stimulated</b>","<b>opportunistic infections</b>"],"Saying HIV itself causes the symptoms directly.","Spec 3.2.4",3)
C(S4,T4,"explain","Explain why antibiotics are ineffective against viruses.",
  "Many antibiotics work by inhibiting enzymes that make the murein cell wall (causing osmotic lysis) or by targeting bacterial ribosomes and metabolism. Viruses have no cell wall, no ribosomes and no metabolism of their own, and they replicate inside host cells.",
  ["antibiotics target <b>murein cell wall</b> / bacterial enzymes / ribosomes","viruses have <b>no cell wall / no metabolism</b>","viruses are <b>inside host cells</b>"],"","Spec 3.2.4",3)
C(S4,T4,"explain","AZT inhibits reverse transcriptase. Explain how it slows the progression of HIV infection to AIDS.",
  "Without reverse transcriptase, viral RNA cannot be converted to DNA, so new HIV particles cannot form new HIV DNA in newly infected cells. Replication slows, fewer helper T cells are destroyed, and the immune system keeps working, delaying AIDS.",
  ["<b>inhibits reverse transcriptase</b>","stops <b>RNA to DNA</b> / slows <b>replication</b>","fewer <b>helper T cells destroyed</b>"],"Saying AZT prevents DNA replication: rejected.","MS 7401/1 Jun 2017 Q10.1",2)
C(S4,T4,"definition","What is a monoclonal antibody?",
  "Antibodies with the same tertiary structure, produced by a clone of identical plasma cells (from a single B cell), so they bind only one specific antigen.",
  ["produced by a <b>single clone of plasma / B cells</b>","<b>same tertiary structure</b> / identical"],"Writing 'genetically identical antibodies': rejected.","MS 7401/1 Jun 2019 Q02.1",3)
C(S4,T4,"explain","Explain how monoclonal antibodies can target drugs to specific cells.",
  "A drug is attached to monoclonal antibodies complementary to an antigen found only on the target cells (e.g. cancer cells). The antibodies bind to these cells, delivering the drug only there, so fewer healthy cells are harmed.",
  ["drug <b>attached</b> to antibody","antibody <b>complementary to antigen / receptor on target cell</b>","<b>binds</b> only to target cells"],"","MS 7401/1 Jun 2019 Q02.2; Spec 3.2.4",3)
C(S4,T4,"recall","Give an example of monoclonal antibodies in medical diagnosis.",
  "Pregnancy tests (antibodies bind hCG in urine), tests for prostate cancer (PSA), ELISA to detect HIV antibodies or other antigens.",
  ["<b>pregnancy test</b> (hCG)","<b>ELISA</b> / cancer markers"],"","Spec 3.2.4",2)
C(S4,T4,"practical","Describe the indirect ELISA test to detect antibodies in a patient's blood.",
  "Antigen is attached to the bottom of a well. Patient's serum is added; if specific antibodies are present they bind (complementary) to the antigen. Wash. A second antibody with an enzyme attached is added; it binds to the first antibody. Wash. Add substrate: the enzyme converts it to a coloured product, so a colour change is a positive result.",
  ["<b>antigen</b> fixed to well; <b>(first) antibody binds / complementary</b>","<b>second antibody with enzyme attached</b> added, binds to first","<b>washing</b> between steps","<b>substrate</b> added, <b>colour change</b> (only if enzyme present)"],"","MS 7401/1 Jun 2019 Q02.3; MS 7401/1 Jun 2021 Q09.4",3)
C(S4,T4,"practical","Why is the well washed between steps in ELISA?",
  "To remove unbound antibodies (especially enzyme-linked ones); otherwise the enzyme could cause a colour change even with no antigen, giving a false positive.",
  ["remove <b>unbound antibodies</b>","prevent <b>false positive</b>"],"","Spec 3.2.4",3)
C(S4,T4,"practical","Suggest a control for an ELISA test and explain its purpose.",
  "A well with no antigen (or no patient sample) treated in the same way. It shows the enzyme-linked antibody does not bind non-specifically, so any colour is due to the antigen-antibody binding.",
  ["well <b>without antigen / sample</b>","shows colour change only due to <b>specific binding</b>"],"","Spec 3.2.4",2)
C(S4,T4,"explain","Discuss ethical issues in the use of monoclonal antibodies.",
  "Mice are used to produce them (animal welfare); trials of new monoclonal antibody drugs have caused serious side effects in volunteers; cost and fair access to treatment.",
  ["use of <b>animals / mice</b> (welfare)","<b>trials</b> / side effects","cost / access"],"Writing 'use of animals' unqualified: must be about ethics or welfare.","MS 7401/1 Jun 2021 Q09.5",2)
C(S4,T4,"recall","What is the difference between a lysosome and a lysozyme?",
  "A lysosome is an organelle (a vesicle). A lysozyme is a hydrolytic enzyme contained in it that breaks down bacterial cell walls.",
  ["lysosome: <b>organelle / vesicle</b>","lysozyme: <b>hydrolytic enzyme</b>"],"","Spec 3.2.4",2)
C(S4,T4,"practical","A fluorescent dye is attached to an antibody against a membrane protein. Explain how this shows where the protein is.",
  "The antibody is complementary to the protein and binds to it, forming an antigen-antibody complex. The dye attached to the antibody shows the location of the protein under a microscope.",
  ["antibody <b>complementary</b> to protein","<b>binds</b> / antigen-antibody complex","<b>dye / fluorescent marker attached</b> to antibody"],"Saying 'active site' on the antibody, or 'marker' alone.","MS 7401/2 Jun 2022 Q03.3",1)
C(S4,T4,"data","In a vaccination trial, mice received three injections. How would you show that memory cells had been produced?",
  "Inject the antigen again (booster or challenge) and show a faster, higher antibody response than after the first injection, or that symptoms do not develop.",
  ["<b>inject antigen</b> again","<b>faster / higher antibody concentration</b> than first response"],"Saying 'inject the disease': must refer to antigen or pathogen.","MS 7401/2 Jun 2019 Q04.4",1)
C(S4,T4,"recall","Why is phagocytosis described as non-specific?",
  "Phagocytes engulf any pathogen or foreign particle they recognise as non-self; the response is the same for all and does not depend on a particular antigen, unlike lymphocytes.",
  ["<b>same response</b> to all pathogens","not a <b>specific antigen</b>"],"","Spec 3.2.4",2)

# ---------- output ----------
out = []
for i, c in enumerate(cards, 1):
    d = {"id": f"b-c-{c['spec'].replace('.','')}-{i:03d}", "subject": "Biology", "area": "Cells"}
    d.update({k: c[k] for k in ["spec","topic","type","front","back","marks","trap","source","freq","img"]})
    out.append(d)
json.dump(out, open("/Users/paing/Documents/aqa_chem_cards/data/cards_bio_cells.json","w"), ensure_ascii=False, indent=1)
print(len(out))
