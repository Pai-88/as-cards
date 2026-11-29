import json, sys

TOPIC = {
    "3.4.1": "DNA, genes and chromosomes",
    "3.4.2": "DNA and protein synthesis",
    "3.4.3": "Mutation and meiosis",
    "3.4.4": "Genetic diversity and adaptation",
    "3.4.5": "Species and taxonomy",
    "3.4.6": "Biodiversity within a community",
    "3.4.7": "Investigating diversity",
}
cards = []
def C(spec, typ, front, back, marks, trap, source, freq, img=""):
    cards.append(dict(spec=spec, type=typ, front=front, back=back, marks=marks,
                      trap=trap, source=source, freq=freq, img=img))

# ---------------- 3.4.1 DNA, genes and chromosomes ----------------
S = "3.4.1"
C(S, "recall", "Describe the DNA in a prokaryotic cell.",
  "Short, circular DNA molecules that are not associated with proteins (no histones). Many prokaryotes also have small circular plasmids.",
  ["<b>Short</b>", "<b>Circular</b>", "<b>Not associated with proteins/histones</b>"],
  "Prokaryotic DNA is double-stranded, not single-stranded (ER 7401/1 Jun 2023).", "Spec 3.4.1; MS 7401/1 Jun 2023 Q2.2; ER 2023", 3)
C(S, "recall", "Describe the DNA in the nucleus of a eukaryotic cell.",
  "Very long, linear DNA molecules associated with (wound around) histone proteins. Together the DNA and histones form chromosomes.",
  ["<b>Long</b>", "<b>Linear</b>", "<b>Associated with histones</b>", "Forms <b>chromosomes</b>"],
  "", "Spec 3.4.1", 3, "packing")
C(S, "recall", "Give three differences between DNA in a prokaryote and DNA in the nucleus of a eukaryote.",
  "Prokaryote: circular, short, not associated with histones, no introns.<br>Eukaryote: linear, long, associated with histones, contains introns (and non-coding repeats).",
  ["<b>Circular v linear</b>", "<b>Not associated with histones v associated</b>", "<b>No introns v introns</b>", "Short v long"],
  "Give paired, comparative statements. 'Loop' and 'plasmid' alone are ignored (MS 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q2.2", 3)
C(S, "recall", "Describe the DNA found in mitochondria and chloroplasts.",
  "Like prokaryotic DNA: short, circular and not associated with protein (histones).",
  ["<b>Short, circular</b>", "<b>Not associated with protein</b>"],
  "", "Spec 3.4.1", 2)
C(S, "recall", "Name the protein that DNA is wound around in a eukaryotic chromosome.",
  "Histone.",
  ["<b>Histone</b>"],
  "Centromere, DNA polymerase and ligase were common wrong answers (ER 7401/2 Nov 2020).", "MS 7401/2 Jun 2020 Q2.3; ER 2020", 2, "packing")
C(S, "definition", "What is a gene?",
  "A sequence of DNA bases (at a particular locus) that codes for the amino acid sequence of a polypeptide or for a functional RNA (such as rRNA or tRNA).",
  ["<b>Sequence of DNA bases</b>", "Codes for a <b>polypeptide</b> (amino acid sequence) OR a <b>functional RNA</b>"],
  "Only 2% scored this in 2022: 'a section of DNA that codes for a protein' is ignored; say polypeptide or functional RNA (MS and ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q1.1; ER 2022", 3)
C(S, "definition", "What is a locus?",
  "The fixed position of a gene on a particular DNA molecule (chromosome).",
  ["<b>Locus</b>: <b>fixed position</b> of a gene on a chromosome/DNA"],
  "", "MS 7401/1 Jun 2021 Q4.3; Spec 3.4 intro", 2)
C(S, "definition", "What is a triplet?",
  "A sequence of three DNA bases that codes for one amino acid.",
  ["<b>Three bases</b>", "Code for <b>one amino acid</b>"],
  "", "Spec 3.4.1", 2)
C(S, "definition", "Explain what is meant by the genetic code being universal, non-overlapping and degenerate.",
  "Universal: the same triplet (codon) codes for the same amino acid in all organisms.<br>Non-overlapping: each base is part of only one triplet (each triplet is read separately).<br>Degenerate: more than one triplet codes for each (most) amino acid.",
  ["<b>Universal</b>: <b>same triplet/codon always codes for the same amino acid</b>", "<b>Non-overlapping</b>: <b>each base is only part of one triplet</b>", "<b>Degenerate</b>: <b>more than one triplet/codon codes for each amino acid</b>"],
  "Talk about triplets/codons, not single bases. 'The code is the same in all organisms' is not enough for universal (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q1.2; ER 2023", 3)
C(S, "explain", "Why is the universal nature of the genetic code evidence for evolution?",
  "All organisms use the same triplets for the same amino acids, which is indirect evidence that they share a common ancestor.",
  ["Same code in all organisms", "Indirect evidence of a <b>common ancestor</b>"],
  "", "Spec 3.4 intro", 1)
C(S, "explain", "Explain how a gene determines the structure of a polypeptide.",
  "The sequence of bases in the gene, read in triplets, determines the order (sequence) of amino acids in the polypeptide, i.e. its primary structure, which determines how it folds.",
  ["<b>Base/nucleotide sequence</b>", "In <b>triplets</b>", "Determines <b>order of amino acids</b> / primary structure"],
  "", "MS 7401/1 Jun 2021 Q4.4", 3)
C(S, "definition", "What are exons and introns?",
  "Exons: sequences of bases within a gene that code for amino acid sequences. Introns: non-coding sequences of bases within a gene, separating the exons; they are removed by splicing.",
  ["<b>Exon</b>: base sequence coding for <b>amino acid sequence</b>/polypeptide", "<b>Intron</b>: <b>non-coding</b> sequence within a gene"],
  "Saying 'an exon codes for a protein' was too simple: it is the BASE SEQUENCE that codes for the AMINO ACID SEQUENCE (ER 7401/1 Nov 2020).", "MS 7401/1 Jun 2020 Q6.2; ER 2020", 3)
C(S, "recall", "What is non-coding DNA between genes in eukaryotes?",
  "Much eukaryotic DNA does not code for polypeptides. Between genes there are non-coding multiple repeats: the same short base sequence repeated many times.",
  ["<b>Non-coding</b>", "<b>Multiple repeats</b> of base sequences between genes"],
  "", "Spec 3.4.1", 1)
C(S, "definition", "What is a chromosome?",
  "A long, linear DNA molecule and its associated histone proteins, coiled and condensed (visible during division). After replication it consists of two identical sister chromatids joined at the centromere.",
  ["<b>DNA molecule + histones</b>", "Two <b>chromatids</b> after replication"],
  "", "Spec 3.4.1", 2, "chromosome")
C(S, "calculation", "In a double-stranded DNA molecule, 22% of the bases are adenine. Calculate the percentage of guanine.",
  "A = T, so thymine = 22%.<br>A + T = 44%, so G + C = 56%.<br>G = C, so guanine = <b>28%</b>.",
  ["<b>T = 22%</b> (A pairs with T)", "<b>G = 28%</b>"],
  "", "Spec 3.4.1 (3.1.5 base pairing)", 2)
C(S, "calculation", "A section of double-stranded DNA (exons only) contains 900 bases in total. What is the maximum number of amino acids it can code for?",
  "One strand is the template: 900 ÷ 2 = 450 bases.<br>3 bases per amino acid: 450 ÷ 3 = <b>150 amino acids</b>.",
  ["Halves for <b>one strand</b> (450)", "Divides by <b>3</b> (triplet code) = <b>150</b>"],
  "Many forgot that only one strand codes, or forgot to divide by 3 (ER 7401/2 Nov 2020).", "MS 7401/2 Jun 2020 Q2.2; ER 2020", 3)
C(S, "recall", "Give two features of a eukaryotic cell, not seen in a prokaryote, that relate to where its DNA is found.",
  "DNA is enclosed in a membrane-bound nucleus with a nuclear envelope and nucleolus; DNA is also found in mitochondria (and chloroplasts in plants).",
  ["<b>Nucleus</b> / nuclear envelope", "<b>Nucleolus</b>", "DNA in <b>mitochondria/chloroplasts</b>"],
  "", "MS 7401/1 Jun 2023 Q2.1; ER 2023", 1)

# ---------------- 3.4.2 DNA and protein synthesis ----------------
S = "3.4.2"
C(S, "definition", "Define genome and proteome.",
  "Genome: the complete set of genes in a cell.<br>Proteome: the full range of proteins that a cell is able to produce.",
  ["<b>Genome</b>: <b>complete set of genes</b> in a cell", "<b>Proteome</b>: <b>full range of proteins</b> a cell can produce"],
  "", "Spec 3.4.2", 3)
C(S, "explain", "A gene from another species is inserted into a plant. Explain how this changes the plant's proteome.",
  "The new gene is expressed (transcribed and translated), so a new protein is produced that was not made before; the range of proteins (proteome) increases by one.",
  ["<b>Expression</b> of a gene from another species", "<b>A new protein</b> added to the range"],
  "Few realised one extra protein would be expressed (ER 7401/1 Nov 2020).", "MS 7401/1 Jun 2020 Q9.1; ER 2020", 1)
C(S, "recall", "Describe the structure of mRNA.",
  "A single, linear (straight) polynucleotide strand of RNA nucleotides (ribose, phosphate, bases A, U, G, C). Bases are read in groups of three called codons. No hydrogen bonds between bases.",
  ["<b>Single-stranded</b>, linear", "<b>Ribose</b>; <b>uracil</b> instead of thymine", "<b>Codons</b>"],
  "", "Spec 3.4.2", 2)
C(S, "recall", "Describe the structure of tRNA.",
  "A single strand of RNA folded into a clover-leaf shape, held by hydrogen bonds between some paired bases. It has an anticodon (three bases) at one end and an amino acid binding site at the other.",
  ["<b>Clover-leaf</b> shape (folded)", "<b>Hydrogen bonds</b> between paired bases", "<b>Anticodon</b>", "<b>Amino acid binding site</b>"],
  "", "Spec 3.4.2", 3, "trna")
C(S, "recall", "Give two differences between the structure of tRNA and mRNA.",
  "tRNA is clover-leaf shaped, mRNA is linear; tRNA has hydrogen bonds between paired bases, mRNA does not; tRNA has an amino acid binding site, mRNA does not; tRNA has an anticodon, mRNA has codons. (mRNA is also longer.)",
  ["<b>Clover-leaf v linear</b>", "<b>Hydrogen bonds v none</b>", "<b>Amino acid binding site v none</b>", "<b>Anticodon v codon</b>"],
  "tRNA is NOT double-stranded (reject). Each difference must be a comparison (MS 7401/1 Jun 2021).", "MS 7401/1 Jun 2021 Q1.3; MS 7402/1 Jun 2022 Q7.1", 3, "trna")
C(S, "recall", "Give four differences between a DNA molecule and an mRNA molecule.",
  "DNA has deoxyribose, mRNA has ribose. DNA has thymine, mRNA has uracil. DNA is long, mRNA is short. DNA is double-stranded, mRNA is single-stranded. DNA has hydrogen bonds between base pairs, mRNA has none.",
  ["<b>Deoxyribose v ribose</b>", "<b>Thymine v uracil</b>", "<b>Long v short</b>", "<b>Double v single stranded</b>", "<b>Hydrogen bonds/base pairing v none</b>"],
  "Write base names in full (thymine, uracil), not T and U, and give paired statements (ER 7401/1 Jun 2022, 7401/2 Jun 2023).", "MS 7401/1 Jun 2022 Q2.2; MS 7401/2 Jun 2023 Q10.1; ER 2022, 2023", 3)
C(S, "recall", "Give the similarities between the structures of DNA and RNA.",
  "Both are polymers of nucleotides; each nucleotide has a pentose sugar, a nitrogen-containing base and a phosphate group; both contain adenine, cytosine and guanine; both have phosphodiester bonds.",
  ["<b>Polymers of nucleotides</b>", "<b>Pentose, base, phosphate</b>", "<b>Adenine, cytosine, guanine</b>", "<b>Phosphodiester bonds</b>"],
  "", "MS 7401/2 Jun 2023 Q10.1", 2)
C(S, "explain", "Describe transcription.",
  "DNA helicase breaks hydrogen bonds between bases, so the DNA unwinds and the strands separate. One strand acts as a template. Free RNA nucleotides line up by complementary base pairing (uracil pairs with adenine). RNA polymerase joins adjacent RNA nucleotides, forming phosphodiester bonds. Pre-mRNA is produced (in eukaryotes) and is then spliced.",
  ["<b>Hydrogen bonds broken</b>, DNA unwinds (helicase)", "<b>One strand</b> is the <b>template</b>", "<b>Free RNA nucleotides</b> form <b>complementary base pairs</b> (A-U, G-C)", "<b>RNA polymerase</b> joins nucleotides", "<b>Phosphodiester bonds</b> form", "<b>Pre-mRNA</b> spliced to mRNA"],
  "Do not say DNA polymerase; RNA polymerase joins RNA nucleotides (it does not form hydrogen bonds).", "MS 7401/1 Jun 2020 Q6.1; Spec 3.4.2", 3, "helix")
C(S, "explain", "Explain the role of RNA polymerase in transcription.",
  "RNA polymerase joins adjacent free RNA nucleotides (aligned by complementary base pairing on the template strand) by condensation reactions, forming phosphodiester bonds and so building the (pre-)mRNA strand.",
  ["<b>Joins (RNA) nucleotides</b>", "<b>Phosphodiester bonds</b> (condensation)"],
  "", "MS 7401/1 Jun 2020 Q6.1", 2)
C(S, "explain", "Explain how mRNA formed in a eukaryotic cell differs from pre-mRNA, and why.",
  "mRNA is shorter (fewer nucleotides) than pre-mRNA. Pre-mRNA contains introns and exons; during splicing the introns are removed and the exons joined, so mRNA contains only exons.",
  ["mRNA has <b>fewer nucleotides</b> OR <b>no introns</b>/only exons", "Because of <b>splicing</b>"],
  "'Introns present in mRNA' loses the mark (MS 7402/1 Jun 2017).", "MS 7401/1 Jun 2021 Q1.4; MS 7402/1 Jun 2017 Q1.4", 3)
C(S, "explain", "Give two differences between transcription in a prokaryote and in a eukaryote.",
  "Only eukaryotes produce pre-mRNA; only eukaryotes splice; prokaryotic genes have no introns, so prokaryotic mRNA is produced directly without splicing.",
  ["<b>Pre-mRNA only in eukaryotes</b>", "<b>Splicing only in eukaryotes</b>", "<b>Introns removed</b> in eukaryotes / no introns in prokaryotes"],
  "58% scored zero; saying prokaryotic DNA is single-stranded is wrong (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q1.2; ER 2022", 2)
C(S, "explain", "Describe how a polypeptide is produced during translation.",
  "mRNA attaches to a ribosome. A tRNA with a complementary anticodon binds to the first codon (AUG), carrying a specific amino acid. A second tRNA binds to the next codon. A peptide bond forms between the two amino acids (condensation), using energy from ATP. The ribosome moves along to the next codon and the first tRNA is released. This continues until a stop codon, producing a polypeptide with the amino acid sequence coded by the mRNA.",
  ["mRNA attaches to <b>ribosome</b>", "<b>Anticodon on tRNA binds to complementary codon on mRNA</b>", "tRNA brings a <b>specific amino acid</b>", "<b>Peptide bond</b> forms between amino acids (condensation)", "<b>ATP</b> provides energy", "Ribosome <b>moves along</b> to the next codon; to a stop codon"],
  "Most missed the anticodon-codon BINDING and that each tRNA carries a SPECIFIC amino acid, not just 'an amino acid' (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q4.4; ER 2023; Spec 3.4.2", 3, "trna")
C(S, "explain", "Describe the role of tRNA in translation.",
  "Each tRNA carries a specific amino acid to the ribosome. Its anticodon binds to the complementary codon on the mRNA, so the amino acids are placed in the order coded by the mRNA.",
  ["<b>Anticodon binds to (complementary) codon</b>", "<b>Brings/carries a specific amino acid</b> to the ribosome"],
  "", "MS 7401/1 Jun 2023 Q4.4; ER 2023", 3, "trna")
C(S, "explain", "Describe the role of ATP in translation.",
  "Hydrolysis of ATP releases energy, used to join amino acids to their tRNA molecules and to form peptide bonds between amino acids.",
  ["<b>Releases energy</b>", "So <b>peptide bonds form</b> OR <b>amino acid joins to tRNA</b>"],
  "ATP 'produces' or 'makes' energy is rejected: energy is RELEASED (MS and ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q1.4; ER 2022", 3)
C(S, "explain", "Describe the roles of a ribosome in translation.",
  "It is the site of translation: it binds mRNA and holds two codons (two tRNAs) at a time, allows tRNA anticodons to bind, catalyses the condensation reaction forming peptide bonds between amino acids, and moves along the mRNA one codon at a time.",
  ["<b>Site of translation</b>; holds mRNA and <b>two codons</b>", "Allows <b>tRNA anticodons to bind</b>", "<b>Catalyses</b> formation of <b>peptide bonds</b> (condensation)", "<b>Moves along</b> mRNA"],
  "", "MS 7401/2 Jun 2023 Q1.1; MS 7402/1 Jun 2017 Q1.2", 2)
C(S, "recall", "What are ribosomes made of?",
  "Ribosomal RNA (rRNA) and protein.",
  ["<b>rRNA</b>", "<b>Protein</b>"],
  "Only 18% scored 2: tRNA or mRNA is rejected; 'amino acids' ignored (ER 7401/1 Jun 2022).", "MS 7401/1 Jun 2022 Q2.1; ER 2022", 2)
C(S, "recall", "Apart from proteins, what molecules can a gene code for?",
  "Functional RNA molecules: rRNA and tRNA (and genes are transcribed into mRNA).",
  ["<b>rRNA</b>", "<b>tRNA</b>", "(Pre-)mRNA"],
  "Few students could name molecules other than proteins (ER 7401/2 Jun 2023).", "MS 7401/2 Jun 2023 Q1.2; ER 2023", 2)
C(S, "data", "Using this codon table, give the amino acid sequence coded by the DNA template strand TAC GGA CTT.<br>Codons: AUG = Met; CCU = Pro; GAA = Glu; CUU = Leu; GGA = Gly",
  "mRNA is complementary to the template (A to U, T to A, G to C, C to G): AUG CCU GAA.<br>Amino acids: <b>Met, Pro, Glu</b>.",
  ["mRNA = <b>AUG CCU GAA</b>", "<b>Met Pro Glu</b> (in this order)"],
  "Remember mRNA uses U, not T; do not read the codon table with the DNA sequence.", "Spec 3.4.2 (relate base sequence to amino acids)", 3)
C(S, "data", "An mRNA codon is GCA. Give the tRNA anticodon and the DNA template triplet.",
  "tRNA anticodon: <b>CGU</b> (complementary to the codon).<br>DNA template triplet: <b>CGT</b> (complementary to the codon, with T instead of U).",
  ["Anticodon <b>CGU</b>", "Template triplet <b>CGT</b>"],
  "The anticodon has the same base sequence as the template DNA triplet except U replaces T.", "Spec 3.4.2", 2)
C(S, "calculation", "A pre-mRNA molecule has 3000 nucleotides, of which 1200 are in introns. How many amino acids can the mature mRNA code for (assume every codon codes for an amino acid)?",
  "mRNA = 3000 − 1200 = 1800 nucleotides.<br>1800 ÷ 3 = <b>600 amino acids</b>.",
  ["Removes introns: <b>1800</b>", "÷ 3 = <b>600</b>"],
  "", "Spec 3.4.2 (MS 0.5)", 2)
C(S, "data", "A synthetic molecule binds by complementary base pairing to a section of DNA in a gene. Suggest how this stops the protein being made.",
  "It binds to the DNA (it is complementary), which prevents RNA polymerase binding/moving along, or prevents RNA nucleotides pairing with the template, so transcription (mRNA production) is reduced or stopped.",
  ["<b>Complementary</b> to / base pairs with DNA", "<b>Prevents RNA polymerase</b> binding OR prevents RNA nucleotides binding OR <b>stops transcription</b>"],
  "Only 2% scored 2 marks; some wrongly said it blocks helicase (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q1.3; ER 2022", 1)
C(S, "data", "An antibiotic binds to bacterial ribosomes. Explain how it can stop bacterial growth.",
  "It prevents translation (tRNA binding or peptide bond formation), so the bacterium cannot make proteins such as enzymes needed for growth and division.",
  ["<b>Prevents translation</b> at ribosomes", "<b>No proteins/enzymes</b> made, so no growth"],
  "", "Spec 3.4.2 (interpret data on nucleic acids)", 1)
C(S, "recall", "Where do transcription and translation occur in a eukaryotic cell?",
  "Transcription in the nucleus; mRNA leaves through nuclear pores; translation on ribosomes in the cytoplasm (free or on rough ER).",
  ["Transcription in <b>nucleus</b>", "Translation on <b>ribosomes</b> in cytoplasm/RER"],
  "", "Spec 3.4.2", 2)
C(S, "explain", "Explain why the base sequence of mRNA is the same as the coding (non-template) strand of DNA except for one difference.",
  "mRNA is complementary to the template strand, and so is the coding strand, so they have the same sequence, except that mRNA has uracil where the DNA has thymine.",
  ["Both <b>complementary to the template</b>", "<b>Uracil replaces thymine</b>"],
  "", "Spec 3.4.2", 1)
C(S, "explain", "Explain why a cell's proteome can differ from that of another cell in the same organism, although both have the same genome.",
  "Different genes are expressed (transcribed and translated) in different cell types, so they produce different ranges of proteins.",
  ["<b>Same genes</b>, but <b>different genes expressed</b>", "Different proteins produced"],
  "", "Spec 3.4.2", 1)

# ---------------- 3.4.3 Mutation and meiosis ----------------
S = "3.4.3"
C(S, "definition", "What is a gene mutation, and when do they usually arise?",
  "A change in the base sequence of DNA (of a gene). They arise spontaneously, mainly during DNA replication.",
  ["<b>Change in base sequence</b> of DNA", "Arise <b>spontaneously during DNA replication</b>"],
  "", "Spec 3.4.3", 3)
C(S, "explain", "Explain why a substitution mutation may not change the amino acid sequence of the polypeptide.",
  "The genetic code is degenerate: more than one triplet codes for the same amino acid, so the new triplet may still code for the same amino acid. (Also the change may be in an intron.)",
  ["Code is <b>degenerate</b>", "New triplet codes for the <b>same amino acid</b>", "OR mutation in an <b>intron</b>"],
  "", "Spec 3.4.3; MS 7402/1 Jun 2018 Q5.1", 3)
C(S, "explain", "Explain how a deletion of one base can have a greater effect than a substitution.",
  "A deletion causes a frame shift: every triplet after the mutation is altered, so many amino acids change. A substitution changes only one triplet, so at most one amino acid changes.",
  ["Deletion causes a <b>frame shift</b>", "<b>All following triplets/codons change</b>", "Substitution affects <b>one triplet/amino acid only</b>"],
  "", "MS 7401/1 Jun 2020 Q6.4; Spec 3.4.3", 3)
C(S, "explain", "Explain how a gene mutation can lead to a non-functional enzyme.",
  "Change in base sequence changes a triplet/codon, so the amino acid sequence (primary structure) changes. Hydrogen, ionic bonds and disulfide bridges form in different places, so the tertiary structure changes. The active site changes shape, is no longer complementary to the substrate, and fewer enzyme-substrate complexes form.",
  ["Change in <b>base sequence/triplet</b>", "Change in <b>amino acid sequence/primary structure</b>", "Bonds in different places: <b>tertiary structure changes</b>", "<b>Active site shape changes</b>; no longer <b>complementary</b>; fewer <b>E-S complexes</b>"],
  "Write 'enzyme-substrate complexes' in full; 'E-S' alone was not accepted (ER 7401/2 Jun 2023).", "Spec 3.4.3; ER 7401/2 Jun 2023", 3)
C(S, "data", "A DNA triplet CGT is changed to CCT, so glycine is replaced by proline. Is this an addition mutation? Explain.",
  "No. Only one base has changed (G to C) in one codon, so it is a substitution. An addition would cause a frame shift, changing all following triplets and more than one amino acid.",
  ["<b>G to C</b> in one triplet", "<b>Substitution</b> (not addition)", "Addition would cause <b>frame shift</b>, affecting <b>more than one amino acid</b>"],
  "", "MS 7401/1 Jun 2020 Q6.4", 2)
C(S, "definition", "What is a mutagenic agent? Give two examples.",
  "A factor that increases the rate of gene mutation, e.g. ionising radiation (X-rays, gamma), UV light, and chemicals such as benzene or tar in tobacco smoke.",
  ["<b>Increases the rate of mutation</b>", "Examples: <b>UV, X-rays, chemicals</b> (benzene, tar)"],
  "", "MS 7401/2 Jun 2021 Q3.2", 2)
C(S, "explain", "What is non-disjunction and what is its effect?",
  "A chromosome mutation in meiosis where homologous chromosomes (or sister chromatids) fail to separate, so one gamete gets an extra copy of a chromosome and another gets none. Fertilisation gives a zygote with the wrong chromosome number (e.g. three copies of chromosome 21 in Down syndrome).",
  ["<b>Non-disjunction</b>", "In <b>meiosis</b>", "<b>Chromosomes do not separate</b> (all stay in one cell)", "Gametes with <b>extra/missing</b> chromosome"],
  "'Mitosis' is ignored; must be meiosis (MS 7401/2 Jun 2021).", "MS 7401/2 Jun 2021 Q3.4", 3)
C(S, "explain", "A plant has three sets of chromosomes (triploid). Suggest why it cannot produce gametes by meiosis.",
  "With three copies of each chromosome, homologous chromosomes cannot pair up and separate evenly in meiosis I, so meiosis cannot happen normally and the plant is sterile.",
  ["<b>Three copies</b> of chromosomes", "Homologous chromosomes <b>cannot pair</b> / separate evenly", "So <b>no meiosis</b>"],
  "", "MS 7401/2 Jun 2020 Q6.5; ER 2020", 1)
C(S, "definition", "Define haploid, diploid and homologous chromosomes.",
  "Haploid (n): one set of chromosomes (one of each pair).<br>Diploid (2n): two sets (pairs) of chromosomes.<br>Homologous chromosomes: a pair, one maternal and one paternal, with the same genes at the same loci (but possibly different alleles).",
  ["<b>Haploid</b>: one set", "<b>Diploid</b>: two sets/pairs", "<b>Homologous</b>: <b>same genes at same loci</b>, one from each parent"],
  "59% failed a simple haploid/diploid question in 2017 (ER 7401/1 Jun 2017).", "Spec 3.4.3; ER 7401/1 Jun 2017 Q6.1", 3)
C(S, "explain", "Describe the process of meiosis.",
  "DNA replicates in interphase. In meiosis I, homologous chromosomes pair, crossing over may occur, and homologous chromosomes separate (independent segregation). In meiosis II, sister chromatids separate. Two nuclear divisions produce four haploid cells (genetically different).",
  ["<b>DNA replication</b> (interphase)", "<b>Two divisions</b>", "<b>Homologous chromosomes separate</b> in first division", "<b>Sister chromatids separate</b> in second division", "<b>Four haploid</b> cells"],
  "Cells after meiosis I are already haploid, not diploid; few mentioned DNA replication (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q4.1; ER 2022", 3, "anaphase")
C(S, "explain", "Explain how meiosis halves the chromosome number.",
  "In the first division homologous chromosomes pair up, and one chromosome of each pair goes to each daughter cell (to opposite poles).",
  ["<b>Homologous chromosomes pair</b>", "<b>One of each pair</b> goes to each daughter cell/pole"],
  "Most think the second division halves the number; it is the FIRST division (ER 7401/1 Jun 2017: only 11% scored 2).", "MS 7401/1 Jun 2017 Q6.2; ER 2017", 3)
C(S, "explain", "Explain how independent segregation of homologous chromosomes produces genetic variation.",
  "In meiosis I homologous pairs line up randomly at the equator. Which chromosome of each pair goes to which pole is independent of the other pairs, so each gamete gets a different combination of maternal and paternal chromosomes (and so alleles).",
  ["Homologous pairs line up <b>randomly</b>", "<b>Independent</b> of other pairs", "<b>Different combinations of maternal and paternal chromosomes/alleles</b>"],
  "Chromosomes line up in a random arrangement; 'random movement of chromosomes' was not credited (ER 7401/2 Jun 2019).", "MS 7402/1 Jun 2023 Q10.3; ER 7401/2 Jun 2019", 3, "metaphase")
C(S, "explain", "Describe how crossing over produces genetic variation.",
  "Homologous chromosomes pair to form a bivalent. Chiasmata form where non-sister chromatids cross. Equal lengths of non-sister chromatids (and so alleles) are exchanged, producing new combinations of alleles on the chromatids.",
  ["Homologous chromosomes <b>pair</b> / form a <b>bivalent</b>", "<b>Chiasmata</b> form", "<b>Equal lengths of (non-sister) chromatids exchanged</b>", "<b>New combinations of alleles</b>"],
  "'Genes exchanged' and 'new combinations of genes' are rejected (say alleles); sister chromatids do not swap; chiasmata do not 'snap under tension' (MS and ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q6.4; ER 2017", 3, "crossover")
C(S, "explain", "Explain how random fertilisation increases genetic variation.",
  "Any male gamete can fuse with any female gamete (random fusion), so offspring get new combinations of alleles (of maternal and paternal chromosomes).",
  ["<b>Random fusion of gametes</b>", "<b>New allele combinations</b> OR new maternal/paternal chromosome combinations"],
  "'Random mating' is ignored: it is random FERTILISATION; 'genes' ignored (MS 7401/2 Jun 2021, 7402/1 Jun 2023).", "MS 7401/2 Jun 2021 Q3.5; MS 7402/1 Jun 2023 Q10.3", 3)
C(S, "explain", "Explain how meiosis and fertilisation together produce genetic variation in offspring.",
  "Independent segregation of homologous chromosomes and crossing over between homologous chromosomes in meiosis produce genetically different gametes. Random fertilisation of gametes then gives new combinations of alleles.",
  ["<b>Independent segregation</b> of homologous chromosomes", "<b>Crossing over</b> between homologous chromosomes", "<b>Random fertilisation</b> of gametes", "<b>New combinations of alleles</b>"],
  "", "MS 7402/1 Jun 2023 Q10.3", 3)
C(S, "calculation", "An organism has a diploid number of 10. How many different combinations of chromosomes can its gametes have (no crossing over)? How many combinations are possible in zygotes from random fertilisation?",
  "n = 5 homologous pairs.<br>Gametes: 2<sup>5</sup> = <b>32</b>.<br>Zygotes: (2<sup>n</sup>)<sup>2</sup> = 32 × 32 = <b>1024</b>.",
  ["Uses <b>2<sup>n</sup></b> with n = 5 (pairs, not 10)", "<b>32</b>", "Fertilisation: <b>(2<sup>n</sup>)<sup>2</sup> = 1024</b>"],
  "n is the number of homologous PAIRS (half the diploid number).", "Spec 3.4.3 (MS 0.5)", 3)
C(S, "calculation", "An animal has 4 pairs of homologous chromosomes. Out of 480 gametes, how many would you expect to contain only chromosomes inherited from its mother (no crossing over)?",
  "Combinations = 2<sup>4</sup> = 16, so the probability is 1/16.<br>480 ÷ 16 = <b>30</b> gametes.",
  ["<b>16</b> combinations (probability 1/16)", "<b>30</b>"],
  "Many found 16 but did not go on to apply it to the sample (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q4.2; ER 2022", 2)
C(S, "calculation", "A cell has a diploid number of 12. How many chromatids are in the cell at the start of meiosis, and how many chromosomes are in each cell after meiosis I and after meiosis II?",
  "After replication: 12 chromosomes × 2 = <b>24 chromatids</b>.<br>After meiosis I: <b>6 chromosomes</b> (each of 2 chromatids).<br>After meiosis II: <b>6 chromosomes</b> (single chromatids).",
  ["<b>24</b> chromatids", "<b>6</b> after meiosis I", "<b>6</b> after meiosis II"],
  "Read the question: it asks for chromatids, not chromosomes (ER 7401/2 Jun 2019: 37% correct).", "MS 7401/2 Jun 2019 Q6.3; ER 2019", 2)
C(S, "data", "The mass of DNA in a cell at the start of interphase is 10 units. Give the DNA mass (a) after replication, (b) in each cell after meiosis I, (c) in each cell after meiosis II, and (d) in each daughter cell after mitosis.",
  "(a) <b>20</b> (doubled in S phase).<br>(b) <b>10</b>.<br>(c) <b>5</b> (haploid, single chromatids).<br>(d) <b>10</b>.",
  ["Doubles to <b>20</b> on replication", "<b>10</b> after meiosis I, <b>5</b> after meiosis II", "<b>10</b> after mitosis"],
  "Very few understood DNA doubling then halving twice; chromosome number and DNA mass are different things (ER 7401/2 Nov 2020).", "MS 7401/2 Jun 2020 Q6.2; ER 2020", 2)
C(S, "recall", "Give four differences between mitosis and meiosis.",
  "Mitosis: one division; daughter cells genetically identical; two cells; chromosome number kept (diploid to diploid). Meiosis: two divisions; daughter cells genetically different; four cells; chromosome number halved (diploid to haploid). Only meiosis has pairing/separation of homologous chromosomes, crossing over and independent segregation.",
  ["<b>One v two divisions</b>", "<b>Genetically identical v different</b>", "<b>Two v four cells</b>", "<b>Same chromosome number v halved</b>", "<b>Homologous separation, crossing over, independent segregation</b> only in meiosis"],
  "Must be comparisons; 'mitosis for asexual, meiosis for sexual' and 'mitosis produces diploid cells' are not true of all life cycles and are ignored (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q6.2; ER 2019", 3)
C(S, "data", "In a life cycle diagram, how can you tell which stage involves meiosis and which involves mitosis?",
  "Meiosis occurs where the chromosome number halves (diploid → haploid, e.g. forming gametes or spores). Mitosis occurs where the chromosome number stays the same (diploid → diploid or haploid → haploid).",
  ["<b>Meiosis</b>: 2n → <b>n</b>", "<b>Mitosis</b>: number <b>unchanged</b>"],
  "Many missed that the cells either side of an arrow were both diploid, so it was mitosis (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q4.4; MS 7402/1 Jun 2019 Q7.2; ER 2022", 2)
C(S, "recall", "A parent cell has two pairs of homologous chromosomes. Describe the chromosome content of one cell after meiosis I and one cell after meiosis II.",
  "After meiosis I: two chromosomes, one from each homologous pair, each still made of two chromatids.<br>After meiosis II: two chromosomes, one from each pair, each a single chromatid.",
  ["Meiosis I: <b>one of each pair</b>, <b>two chromatids</b> each", "Meiosis II: <b>one of each pair</b>, <b>single chromatids</b>"],
  "Drawing double chromosomes after meiosis II, or a homologous pair in one gamete, are common errors (ER 7401/2 Jun 2022, Jun 2023).", "MS 7401/2 Jun 2023 Q5.1; MS 7401/2 Jun 2022 Q4.3; ER 2022, 2023", 2)
C(S, "data", "A fungus produces spores in a row in a tube after meiosis. Most tubes show one of two spore arrangements in roughly equal numbers; a few tubes show a different arrangement. What does this suggest?",
  "Homologous chromosomes separated (segregation) and their arrangement was random, so the two common arrangements are about equally frequent. The rare arrangement shows crossing over occurred, which is infrequent.",
  ["<b>Separation of homologous chromosomes</b>", "Arrangement <b>random</b> (about <b>equally frequent</b>)", "<b>Crossing over</b> occurred in the rare tubes", "Crossing over is <b>rare</b>"],
  "Describe chromosomes, not spores; link to meiosis rather than just quoting numbers (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q6.4; ER 2019", 1)
C(S, "explain", "Suggest why most gene mutations are harmful or neutral rather than beneficial.",
  "Most change a protein that already works well, giving a different tertiary structure that functions less well, or have no effect (degenerate code, introns, non-coding DNA). Only rarely does the change improve the protein in a given environment.",
  ["Usually alters a <b>working protein</b> (harmful)", "Often <b>no effect</b> (degenerate code/non-coding DNA)"],
  "", "Spec 3.4.4", 1)
C(S, "practical", "When examining meiosis in prepared slides of anther or testis tissue, how could you recognise prophase I and anaphase I?",
  "Prophase I: chromosomes condensed and visible in homologous pairs (bivalents). Anaphase I: homologous chromosomes (each still two chromatids) being pulled to opposite poles.",
  ["Prophase I: <b>bivalents</b> visible", "Anaphase I: <b>homologous chromosomes</b> move to <b>opposite poles</b>"],
  "", "Spec 3.4.3 (AT d)", 1, "anaphase")
C(S, "explain", "Two rice populations both vary genetically, but only one carries a mutation that prevents crossing over. Give the similarities and the difference in the sources of variation.",
  "Similarities: both have independent segregation of chromosomes, random fertilisation of gametes and new mutations. Difference: crossing over causes variation only in the non-mutant population.",
  ["Both: <b>independent segregation</b>", "Both: <b>random fertilisation</b>", "Both: <b>mutations</b>", "<b>Crossing over</b> only in non-mutant"],
  "Organise the answer into similarities then differences (ER 7401/2 Jun 2023).", "MS 7401/2 Jun 2023 Q5.2; ER 2023", 1)

# ---------------- 3.4.4 Genetic diversity and adaptation ----------------
S = "3.4.4"
C(S, "definition", "What is genetic diversity?",
  "The number of different alleles of genes in a population.",
  ["Number of <b>different alleles</b> of genes", "In a <b>population</b>"],
  "", "Spec 3.4.4", 3)
C(S, "explain", "Why is genetic diversity important for a population?",
  "It is the variation on which natural selection acts. A population with high genetic diversity is more likely to contain individuals with alleles that suit a changed environment, so the population can adapt and survive.",
  ["Enables <b>natural selection</b>", "More likely to have alleles to <b>adapt to change</b>"],
  "", "Spec 3.4.4", 2)
C(S, "explain", "Explain how natural selection increases the frequency of an advantageous allele in a population.",
  "A random mutation produces a new allele. In a particular environment the allele gives a selective advantage, so individuals with it are more likely to survive and reproduce. They pass the allele on to their offspring. Over many generations the frequency of the allele in the population increases.",
  ["<b>Mutation</b> produces a new <b>allele</b>", "Allele gives a <b>selective advantage</b>", "Individuals <b>more likely to survive and reproduce</b>", "<b>Pass on the allele</b> to offspring", "<b>Allele frequency increases</b> over many generations"],
  "Write 'allele', not 'gene' (penalised); 'number of alleles increases' is ignored (say frequency or proportion); do not just repeat the stem (ER 7401/2 Jun 2023, Jun 2022).", "MS 7401/2 Jun 2023 Q6.3; MS 7401/2 Jun 2021 Q6.3; ER 2022, 2023", 3)
C(S, "explain", "Explain how antibiotic resistance becomes common in a bacterial population.",
  "Some bacteria already have an allele for resistance (from a random mutation). Exposure to the antibiotic is the selection pressure: non-resistant bacteria die, resistant bacteria survive and reproduce (binary fission), passing on the allele. The frequency of the resistance allele increases. This is directional selection.",
  ["(Some bacteria have) <b>alleles for resistance</b> (from mutation)", "Antibiotic is the <b>selection pressure</b>: non-resistant die", "Resistant <b>survive and reproduce</b>", "<b>Frequency of resistance allele increases</b>"],
  "Antibiotics do NOT cause the resistance mutation; 'immunity' of bacteria is rejected (MS 7402/1 Jun 2022).", "MS 7402/1 Jun 2022 Q2.1; Spec 3.4.4", 3)
C(S, "definition", "What is directional selection? Give an example.",
  "Selection where individuals with one extreme of a characteristic are favoured (more likely to survive and reproduce), so the mean shifts in that direction over generations. Example: antibiotic resistance in bacteria.",
  ["<b>One extreme</b> favoured/selected", "<b>Mean shifts</b> towards that extreme", "e.g. <b>antibiotic resistance</b>"],
  "Name a type of selection from the spec; 'artificial', 'planned', 'continuous' etc. were not credited (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q7.1; ER 2019", 3)
C(S, "definition", "What is stabilising selection? Give an example.",
  "Selection where individuals with the average (modal) characteristic are favoured and both extremes are selected against, so the mean stays the same but the range/standard deviation decreases. Example: human birth weight.",
  ["<b>Average/mean</b> phenotype favoured", "<b>Extremes</b> selected against", "<b>Range/SD reduced</b>", "e.g. <b>human birth weight</b>"],
  "", "Spec 3.4.4", 3)
C(S, "explain", "Explain how stabilising selection acts on human birth weight.",
  "Babies of very low birth weight (e.g. less developed, lose heat quickly) and very high birth weight (difficult birth) have higher mortality. Babies of medium weight are more likely to survive and reproduce, so alleles for medium birth weight stay common and variation decreases.",
  ["Very low and very high birth weights have <b>higher mortality</b>", "<b>Medium weight</b> more likely to survive", "Mean maintained, <b>variation reduced</b>"],
  "", "Spec 3.4.4; MS 7401/1 Jun 2020 Q8.3 (data)", 2)
C(S, "data", "Fish in a tank are harvested each generation by removing all the largest fish. After several generations the mean mass falls. What type of selection is this, and why?",
  "Directional selection, because one extreme (the large fish) is removed and small fish are allowed to breed, so the mean mass shifts downward.",
  ["<b>Directional</b>", "<b>One extreme</b> removed/favoured (large removed, small breed)"],
  "Give a reason such as 'one extreme favoured', not a consequence like 'to get fish of the required size' (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q7.1; ER 2019", 2)
C(S, "data", "In that fish experiment, one tank had no fish removed. Why was this needed?",
  "It is a control (baseline) to show what happens with no selection, so the effect of removing fish in the other tanks can be compared.",
  ["<b>Control/baseline</b>", "Shows effect of <b>no selection</b> / to <b>compare</b>"],
  "", "MS 7401/2 Jun 2019 Q7.2; ER 2019", 1)
C(S, "explain", "Fish with more spots are more visible to predators in a stream with dull stones. Explain the change expected in spot number over generations.",
  "Directional selection. Fish with more spots are more likely to be eaten (predated), so alleles for more spots are less likely to be passed on, and the frequency of alleles for more spots decreases.",
  ["<b>Directional</b>", "More spotted fish <b>more likely to be predated</b>", "Alleles for more spots <b>not passed on</b>", "<b>Frequency</b> of these alleles <b>decreases</b>"],
  "Vague 'favourable alleles passed on' without saying which allele scored little; bottlenecks and founder effect are off-spec (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q8.3; ER 2022", 2)
C(S, "data", "A mutation allows a species to digest a new food source. Explain how it could spread through the population.",
  "The mutation produces a new allele. Individuals with the allele can digest the food, so they are more likely to survive and reproduce. This is directional selection; the allele frequency increases in the population over generations.",
  ["Mutation gives a <b>new allele</b>", "Those with it can <b>digest the food</b>", "<b>More likely to survive and reproduce</b>", "<b>Directional selection</b>", "<b>Allele frequency increases</b>"],
  "", "MS 7401/2 Jun 2023 Q6.3; ER 2023", 2)
C(S, "recall", "Name the three types of adaptation, with an example of each.",
  "Anatomical (structural), e.g. thick fur or a streamlined shape. Physiological (biochemical processes), e.g. enzymes that work at low temperature, or haemoglobin with high oxygen affinity. Behavioural, e.g. courtship displays or migration.",
  ["<b>Anatomical</b>", "<b>Physiological</b>", "<b>Behavioural</b>"],
  "", "Spec 3.4.4", 2)
C(S, "explain", "Explain why selection leads to species that are better adapted to their environment.",
  "Individuals with advantageous anatomical, physiological or behavioural characteristics survive and reproduce more, so over many generations the alleles for these characteristics become more frequent, and the population as a whole becomes better adapted.",
  ["Advantageous characteristics: <b>more survive and reproduce</b>", "<b>Allele frequency</b> increases over generations"],
  "", "Spec 3.4.4", 1)
C(S, "data", "Bacterial numbers are plotted on a log<sub>10</sub> scale. The count rises from 3 to 6 on the axis. By how many times has the population increased?",
  "Each unit on a log<sub>10</sub> scale is a 10-fold increase. 10<sup>6</sup> ÷ 10<sup>3</sup> = <b>1000 times</b>.",
  ["Log scale: each unit = <b>× 10</b>", "<b>1000</b> times"],
  "", "Spec 3.4.4 (MS 2.5)", 1)
C(S, "practical", "RP6: outline a method to investigate the effect of an antimicrobial substance on bacterial growth.",
  "Using aseptic technique, spread a known volume of bacterial culture evenly over an agar plate. Place paper discs soaked in different concentrations of the antimicrobial (and a control disc in sterile water) on the agar. Tape the lid (not fully sealed) and incubate at about 25 °C for 24 to 48 hours. Measure the diameter of each clear zone (inhibition zone) and calculate its area.",
  ["<b>Aseptic</b> spreading of bacteria on agar", "<b>Discs</b> with different antimicrobial concentrations + <b>control disc</b>", "<b>Incubate</b> (about 25 °C)", "Measure <b>clear zone</b> diameter/area"],
  "", "Spec 3.4.4 RP6 (AT i)", 3)
C(S, "practical", "RP6: describe aseptic techniques used when transferring bacteria to an agar plate, and explain each.",
  "Wash hands and disinfect the bench to kill microbes; work next to a lit Bunsen burner so the upward air current carries microbes away; flame the inoculating loop/spreader until red hot (or dip spreader in alcohol and flame) to sterilise it; lift the Petri dish lid only slightly to stop microbes entering.",
  ["<b>Wash hands</b>/gloves to remove/kill microbes", "Bunsen: <b>upward current of air</b>", "<b>Disinfect bench</b> to kill microbes", "<b>Flame instrument</b> to sterilise", "<b>Lift lid slightly</b> to prevent entry of microbes"],
  "Each technique must have its explanation; 'upward air current kills bacteria' is wrong; say HOW the loop or spreader is sterilised (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q6.1; ER 2019", 3)
C(S, "practical", "RP6: why are plates incubated at about 25 °C rather than 37 °C, and why is the lid taped but not fully sealed?",
  "25 °C reduces the chance of growing human pathogens (which grow best at body temperature). Fully sealing would create anaerobic conditions that favour harmful anaerobic bacteria; taping stops the lid coming off.",
  ["25 °C: <b>reduces growth of human pathogens</b>", "Not sealed: <b>avoids anaerobic conditions</b>/anaerobic pathogens"],
  "", "Spec 3.4.4 RP6", 2)
C(S, "calculation", "RP6: a clear zone around an antimicrobial disc has a diameter of 14 mm. Calculate its area.",
  "r = 7 mm.<br>Area = πr<sup>2</sup> = π × 7<sup>2</sup> = <b>154 mm<sup>2</sup></b>",
  ["Uses <b>radius 7 mm</b>", "<b>154 mm<sup>2</sup></b>"],
  "Halve the diameter first.", "Spec 3.4.4 RP6", 2)
C(S, "practical", "RP6: suggest how contamination of a plate could affect the results.",
  "Other (unknown) microorganisms would be introduced. They could compete with the test bacteria for nutrients or space, or produce toxins, changing growth and the size of clear zones.",
  ["<b>Unknown microorganisms</b> introduced", "<b>Compete for nutrients/space</b> OR produce <b>toxins</b>"],
  "Say what is competed for; 'chemical contamination' is ignored (ER 7401/1 Jun 2022).", "MS 7401/1 Jun 2022 Q8.1; ER 2022", 2)
C(S, "practical", "RP6: why should the same volume of bacterial culture be spread on each plate?",
  "So that the same number of bacteria is transferred to every plate, allowing a fair comparison of the effect of each antimicrobial.",
  ["<b>Same number of bacteria</b>", "To allow <b>comparison</b>"],
  "Generic 'fair test' or 'control variables' was not credited (ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q2.1; ER 2017", 2)
C(S, "practical", "RP6: why must there be a control disc, and what should it contain?",
  "A disc soaked in sterile water (or the solvent used) only. It shows that any clear zone is caused by the antimicrobial substance, not by the disc or solvent.",
  ["Disc with <b>sterile water/solvent only</b>", "Shows effect is due to the <b>antimicrobial</b>"],
  "", "Spec 3.4.4 RP6", 2)
C(S, "practical", "RP6: a larger clear zone does not always mean a more effective antimicrobial. Why?",
  "Zone size also depends on how fast the substance diffuses through the agar (e.g. molecule size, solubility) and on its concentration on the disc, not only on how well it kills or inhibits bacteria.",
  ["Depends on <b>diffusion rate</b> through agar", "And <b>concentration</b> on disc"],
  "", "Spec 3.4.4 RP6", 1)
C(S, "explain", "Explain why genetic diversity is often low in small or endangered populations.",
  "Few individuals carry few different alleles, and some alleles are lost by chance when few individuals breed, so the number of different alleles in the population is low and its ability to adapt is reduced.",
  ["<b>Fewer different alleles</b>", "Less able to <b>adapt</b> by natural selection"],
  "", "Spec 3.4.4", 1)

# ---------------- 3.4.5 Species and taxonomy ----------------
S = "3.4.5"
C(S, "definition", "What is a species?",
  "A group of similar organisms that can interbreed to produce fertile offspring.",
  ["Organisms that can <b>produce fertile offspring</b>"],
  "'Can produce offspring' without 'fertile' was a common error (ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q9.1; ER 2017", 3)
C(S, "explain", "Explain the importance of courtship behaviour.",
  "It allows recognition of members of the same species (and of the opposite sex), shows that a mate is sexually mature and receptive, forms a pair bond and synchronises mating, so the chance of successful mating and producing fertile offspring increases.",
  ["<b>Species recognition</b> (same species)", "Recognise <b>opposite sex</b> / <b>sexually mature</b>", "<b>Pair bonding</b> / synchronise mating", "Increases chance of <b>fertile offspring</b>"],
  "", "Spec 3.4.5", 3)
C(S, "explain", "Why is courtship behaviour species-specific, and why does this matter?",
  "Each species has its own courtship ritual, so only members of the same species respond. This prevents mating between different species, which would produce no offspring or infertile offspring, wasting energy.",
  ["<b>Only same species</b> respond", "Avoids mating with other species (<b>infertile/no</b> offspring)"],
  "", "Spec 3.4.5", 2)
C(S, "data", "Male fish are seen displaying to females over brightly coloured stones. Suggest what type of behaviour this is and how you could test whether the stones affect it.",
  "Courtship (mating) behaviour. Repeat the observation without stones (or with uniformly coloured stones) and compare; if the behaviour is unchanged, the stone colour has no effect.",
  ["<b>Courtship/mating</b> behaviour", "Repeat <b>without stones</b> / with <b>uniformly coloured</b> stones", "Compare to see if <b>behaviour changes</b>"],
  "'Breeding' or 'reproduction' alone is ignored (MS 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q8.1, Q8.2; ER 2022", 1)
C(S, "definition", "What is phylogenetic classification?",
  "Arranging species into a hierarchy of groups within larger groups, with no overlap, based on their evolutionary origins and relationships (common ancestry).",
  ["<b>Hierarchy</b>: smaller groups within larger groups, <b>no overlap</b>", "Based on <b>evolutionary relationships</b>/origins"],
  "Most forgot 'no overlap' (ER 7401/2 Jun 2022: only 5% scored 2).", "MS 7401/2 Jun 2022 Q5.1; ER 2022", 3)
C(S, "definition", "What is a taxon?",
  "Each group in a classification hierarchy (e.g. a family or genus). Plural: taxa.",
  ["A <b>group</b> in the hierarchy"],
  "", "Spec 3.4.5", 2)
C(S, "recall", "List the taxonomic hierarchy from largest to smallest.",
  "Domain, kingdom, phylum, class, order, family, genus, species.",
  ["<b>Domain, kingdom, phylum, class, order, family, genus, species</b> (in order)"],
  "", "Spec 3.4.5", 3)
C(S, "recall", "What is the binomial system of naming? Use Homo sapiens as an example.",
  "Each species has a two-part Latin name: the genus (capital letter, e.g. <i>Homo</i>) followed by the species (lower case, e.g. <i>sapiens</i>). Written in italics, or underlined when handwritten.",
  ["<b>Binomial</b>", "First word = <b>genus</b>, second = <b>species</b>"],
  "", "MS 7401/2 Jun 2021 Q3.1; MS 7401/2 Jun 2020 Q1.3", 3)
C(S, "explain", "Why do scientists use binomial names rather than common names?",
  "Binomial names are universal: the same in every language and country, and each refers to only one species, avoiding confusion caused by different or shared common names.",
  ["<b>Universal</b> / same in all languages", "<b>One name per species</b>"],
  "", "Spec 3.4.5", 1)
C(S, "data", "Two species in the same genus, and a third species in a different genus of the same family. Which two are most closely related, and why?",
  "The two in the same genus are more closely related, because they share a more recent common ancestor than either does with the species in the other genus.",
  ["Same genus: <b>more closely related</b>", "<b>More recent common ancestor</b>"],
  "Do not say the third species is 'not related' or has no common ancestor (MS 7402/1 Jun 2018).", "MS 7402/1 Jun 2018 Q3.5", 2)
C(S, "data", "Two fish are in the same kingdom, phylum and class but different orders. What does this tell you about their relationship compared with two fish in the same family?",
  "They share a common ancestor but less recently; fish in the same family are more closely related because the more taxonomic levels two species share, the more recent their common ancestor.",
  ["Shared levels show <b>common ancestry</b>", "More shared levels = <b>more closely related</b>"],
  "", "MS 7401/2 Jun 2023 Q9.4", 2)
C(S, "explain", "Explain how immunology can be used to find how closely related two species are.",
  "Antibodies are made against a protein (e.g. albumin) from species A. These antibodies are mixed with the same protein from species B. The more antibody that binds (more precipitate), the more similar the protein's structure, so the more closely related the species.",
  ["<b>Antibodies</b> against a protein from one species", "Mixed with the <b>same protein</b> from another species", "<b>More binding/precipitate</b> = more similar = <b>more closely related</b>"],
  "'Immunological differences' alone is too vague; refer to the amount of antibody bound (ER 7401/2 Jun 2019).", "Spec 3.4.5; MS 7401/2 Jun 2019 Q8.1; ER 2019", 2, "antibody")
C(S, "explain", "Explain how genome sequencing helps clarify evolutionary relationships.",
  "The DNA base sequences of species are compared. The fewer differences in base sequence, the more closely related the species are (more recent common ancestor), which can confirm or correct classifications based on observable features.",
  ["Compare <b>DNA base sequences</b>", "<b>Fewer differences</b> = <b>more closely related</b>", "Can <b>revise classification</b>"],
  "", "Spec 3.4.5", 3)
C(S, "data", "Percentage differences in a gene's base sequence between an Indian rhinoceros and other rhino species are: Javan 4%, Sumatran 9%, white 14%, black 14%, and 2% between two Indian rhinos. What can and cannot be concluded?",
  "Indian rhinos are most closely related to Javan rhinos and least to white/black rhinos. The 2% difference shows genetic variation within the Indian species. But only one Indian rhino was the reference and sample sizes are unknown, so nothing can be concluded about relationships among the other species themselves.",
  ["<b>Variation</b> exists <b>within</b> Indian rhinos (2%)", "<b>Most related to Javan</b>", "<b>Least related to white/black</b>", "Comparison with <b>one reference only</b> / unknown sample size"],
  "Many claimed white and black rhinos are closely related to each other, which these data cannot show (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q5.4; ER 2022", 1)
C(S, "data", "Why might classification based only on observable features be misleading?",
  "Unrelated species can look similar because they evolved similar features for similar environments (convergent evolution), and related species can look different; features are also affected by the environment.",
  ["Similar features from <b>similar environments</b>, not common ancestry", "<b>Environment</b> affects phenotype"],
  "", "Spec 3.4.5, 3.4.7", 1)

# ---------------- 3.4.6 Biodiversity within a community ----------------
S = "3.4.6"
C(S, "definition", "What is biodiversity, and at what scales can it be studied?",
  "The variety of living organisms (species, genetic and habitat diversity). It can be studied from a small local habitat to the whole Earth.",
  ["<b>Variety of living organisms</b>", "From <b>local habitat to the whole Earth</b>"],
  "", "Spec 3.4.6", 2)
C(S, "definition", "Define species richness.",
  "The number of different species in a community.",
  ["<b>Number of different species</b>", "In a <b>community</b> (habitat/area)"],
  "'In a population' is rejected; 'types' unqualified is ignored (MS 7401/1 Jun 2017, Jun 2023).", "MS 7401/1 Jun 2017 Q9.1; MS 7401/1 Jun 2023 Q7.1; ER 2017, 2023", 3)
C(S, "definition", "What does an index of diversity describe? Give the formula and define its terms.",
  "It describes the relationship between the number of species in a community and the number of individuals in each species.<br><b>d = N(N − 1) ÷ Σn(n − 1)</b><br>N = total number of organisms of all species; n = number of organisms of each species.",
  ["<b>Relationship between number of species and number of individuals in each species</b>", "<b>d = N(N − 1)/Σn(n − 1)</b> with N and n correctly explained"],
  "Index of diversity is less well defined than species richness; state the formula with N and n explained (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q7.1; Spec 3.4.6", 3)
C(S, "calculation", "A sample contains species A: 10, B: 6, C: 3, D: 1. Calculate the index of diversity.",
  "N = 20, so N(N − 1) = 20 × 19 = 380<br>Σn(n − 1) = 10×9 + 6×5 + 3×2 + 1×0 = 90 + 30 + 6 + 0 = 126<br>d = 380 ÷ 126 = <b>3.0</b>",
  ["<b>N(N − 1) = 380</b>", "<b>Σn(n − 1) = 126</b>", "<b>d = 3.0</b>"],
  "A species with only 1 individual adds 0 to the bottom line; do not leave it out of N.", "MS 7401/1 Jun 2021 Q7.1 (method)", 3)
C(S, "calculation", "Two fields each have 4 species and 60 individuals. Field 1: 15, 15, 15, 15. Field 2: 54, 2, 2, 2. Calculate the index of diversity for each and explain the difference.",
  "N(N − 1) = 60 × 59 = 3540 for both.<br>Field 1: Σn(n − 1) = 4 × (15 × 14) = 840; d = 3540 ÷ 840 = <b>4.2</b><br>Field 2: Σn(n − 1) = 54 × 53 + 3 × (2 × 1) = 2868; d = 3540 ÷ 2868 = <b>1.2</b><br>Same species richness, but field 2 is dominated by one species, so its diversity is lower.",
  ["Field 1 <b>d = 4.2</b>", "Field 2 <b>d = 1.2</b>", "<b>Same species richness</b> but numbers of individuals <b>less even</b> in field 2"],
  "", "MS 7401/1 Jun 2021 Q7.1, Q7.2", 3)
C(S, "explain", "Why is an index of diversity more useful than species richness for comparing communities?",
  "Species richness counts only the number of species. The index of diversity also takes into account the number of individuals of each species, so a community dominated by one species gets a lower value.",
  ["Takes into account the <b>number of individuals of each species</b>", "Species richness only counts <b>number of species</b>"],
  "", "Spec 3.4.6; MS 7401/1 Jun 2017 Q9.3", 3)
C(S, "data", "Two plots have the same species richness but different indices of diversity. What does this tell you?",
  "Both have the same number of different species, but the number of individuals in each species differs (one plot is more even).",
  ["<b>Same number of species</b> in both", "<b>Different numbers of individuals</b> per species"],
  "", "MS 7401/1 Jun 2021 Q7.2", 2)
C(S, "data", "Sample A contains 68% of all the fish caught but has a low species richness. Why can't you conclude it has the highest diversity?",
  "The number of individuals of each species is not known; almost all of sample A could be one species. Other samples have more species and may have more even numbers of each species.",
  ["<b>Number of individuals of each species not known</b>", "Most could be <b>one species</b>", "Other samples have <b>higher species richness</b>"],
  "Only 0.2% scored full marks; generic 'not a fair test' or 'no repeats' answers scored nothing (ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q9.3; ER 2017", 1)
C(S, "explain", "Explain why a community with a high index of diversity is often more stable.",
  "It has many species with more even numbers, so there are more food webs and interactions; if one species declines, others can take its place, so the community is less affected by change.",
  ["<b>More species/interactions</b> (complex food webs)", "<b>Less affected</b> by loss of one species"],
  "", "Spec 3.4.6", 1)
C(S, "recall", "Give ways in which farming reduces biodiversity.",
  "Removing hedgerows; growing monocultures; using pesticides and herbicides; filling in ponds and draining wetlands; overgrazing; adding fertilisers that let a few species outcompete others.",
  ["<b>Hedgerow removal</b>", "<b>Monoculture</b>", "<b>Pesticides/herbicides</b>", "Draining <b>wetlands/ponds</b>", "<b>Overgrazing</b>/fertilisers"],
  "", "Spec 3.4.6; MS 7402/1 Jun 2022 Q1.5", 3)
C(S, "recall", "Give ways farmers can conserve biodiversity while still farming.",
  "Keep or plant hedgerows and field margins; leave set-aside land; rotate crops instead of monoculture; reduce pesticide and herbicide use (e.g. biological control); keep ponds and wetlands; join agri-environment schemes.",
  ["<b>Hedgerows/field margins</b>", "<b>Crop rotation</b>", "<b>Reduce pesticides</b>", "Keep <b>ponds/wetlands</b>"],
  "", "Spec 3.4.6", 2)
C(S, "explain", "Give an advantage and a disadvantage to a farmer of increasing biodiversity on the farm.",
  "Advantage: more predators of pests (less pesticide needed, higher yield) or more pollinators (higher yield); possible subsidies or tourism income.<br>Disadvantage: less land for crops (less income); more pest species or competition (less yield); harder to farm with large machinery.",
  ["Advantage: <b>more pest predators/pollinators</b>, so more yield/income", "Disadvantage: <b>less land</b> for crops OR <b>more pests</b>, so less yield/income"],
  "", "MS 7402/1 Jun 2019 Q3.4", 2)
C(S, "data", "Farming method 2 has a higher species richness, more soil microbial biomass and more stored carbon than method 1, but a lower wheat yield. Evaluate which balances conservation and farming better.",
  "Method 2 is better for conservation: higher species richness and microbial biomass give more organisms for food webs, and more stored carbon means less CO<sub>2</sub> in the atmosphere. But its lower yield means less food and less profit, so a balance is needed.",
  ["Method 2: <b>better conservation</b> (species richness, biomass, carbon)", "More carbon stored: <b>less CO<sub>2</sub></b> in atmosphere", "<b>Lower yield</b>: <b>less food/profit</b>"],
  "Students failed to link lower yield to less food or profit, and did not use all three conservation measures (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q7.3; ER 2023", 2)
C(S, "calculation", "In an index of diversity calculation, a student gets d = 0.38. Why should this make them check their working?",
  "The index of diversity is always 1 or more (d = 1 when every individual is the same species). A value below 1 means the numerator and denominator have been mixed up or the wrong values were used.",
  ["<b>d ≥ 1</b> always", "Value below 1 shows an <b>error</b> (e.g. wrong values from the chart)"],
  "Using cumulative bar heights instead of individual species counts gave 0.37 to 0.38, which earned only a method mark (MS 7401/1 Jun 2021).", "MS 7401/1 Jun 2021 Q7.1", 1)

# ---------------- 3.4.7 Investigating diversity ----------------
S = "3.4.7"
C(S, "recall", "Give four ways of comparing genetic diversity within or between species.",
  "Comparing the frequency of measurable or observable characteristics; comparing DNA base sequences; comparing mRNA base sequences; comparing the amino acid sequences of the proteins they code for.",
  ["Comparing <b>observable/measurable characteristics</b>", "Comparing <b>DNA base sequences</b>", "Comparing <b>mRNA base sequences</b>", "Comparing <b>amino acid sequences</b> (primary structure)"],
  "Each answer must state a comparison; 'amino acids' without 'sequence' scored nothing; courtship and species richness are ignored (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q8.1; ER 2019", 3)
C(S, "explain", "Why has DNA sequencing largely replaced comparing observable characteristics to study genetic diversity?",
  "Observable characteristics can be affected by the environment and may be coded by many genes, so they are indirect. DNA (genome) sequencing compares base sequences directly, is more precise, and can identify and analyse many more species (e.g. prokaryotes that look alike).",
  ["<b>DNA/genome sequencing</b> now used", "Can analyse <b>more species</b> (e.g. prokaryotes)", "Rather than <b>observable characteristics</b> (affected by environment)"],
  "'Better technology' or 'better microscopes' scored nothing; name sequencing (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q7.2; ER 2023", 3)
C(S, "calculation", "Two DNA sequences, each 40 bases long, differ at 6 positions. Calculate the percentage difference.",
  "6 ÷ 40 × 100 = <b>15%</b>",
  ["<b>15%</b>"],
  "Many calculated percentage similarity instead of difference, or miscounted (ER 7401/2 Jun 2019).", "MS 7401/2 Jun 2019 Q8.2; ER 2019", 3)
C(S, "explain", "Why might two species show fewer differences in the amino acid sequence of a protein than in the base sequence of its gene?",
  "The genetic code is degenerate, so some base changes do not change the amino acid; also introns are not translated.",
  ["Code is <b>degenerate</b>", "<b>Introns</b> not translated"],
  "", "Spec 3.4.7", 2)
C(S, "data", "How do you interpret differences in DNA base sequences or amino acid sequences between species?",
  "The fewer the differences, the more closely related the species, because they share a more recent common ancestor.",
  ["<b>Fewer differences</b> = <b>more closely related</b>", "<b>More recent common ancestor</b>"],
  "", "Spec 3.4.7", 3)
C(S, "data", "Histograms show base-sequence differences in a gene for pairs of organisms in the same species, same genus and same family. Which has the highest mean and widest spread, and why?",
  "The family comparison has the highest mean and widest spread of differences, then genus, then species (lowest), because organisms in larger taxa share a common ancestor less recently and so have accumulated more mutations.",
  ["<b>Family</b> highest mean and spread", "<b>Species</b> lowest", "Less recent common ancestor: more differences"],
  "", "MS 7401/2 Jun 2019 Q8.3; ER 2019", 1)
C(S, "practical", "How should a sample be collected so that it is representative of a population?",
  "Collect a large sample (e.g. more than 10, ideally many more) and select individuals at random (e.g. using a random number generator with grid coordinates), to avoid bias.",
  ["<b>Random</b> sampling (method described)", "<b>Large sample</b> (10 or more)"],
  "Only 10% scored both marks; selecting sites at random is not the same as selecting individuals at random; 'several' is ignored (ER 7401/2 Jun 2023, Nov 2020).", "MS 7401/2 Jun 2023 Q9.1; MS 7401/2 Jun 2020 Q1.1; ER 2020, 2023", 3)
C(S, "practical", "Describe how to take random samples of leaves from different positions on a tree (e.g. sunny side v shaded side).",
  "Divide each side into a grid (or number the branches), use a random number generator to choose leaves, collect a large number (e.g. 30) from each position, and measure the same feature (e.g. leaf area or length) in the same way. Calculate the mean and standard deviation for each.",
  ["<b>Random number generator</b>/coordinates", "<b>Large sample</b> from each position", "Calculate <b>mean and SD</b>"],
  "", "Spec 3.4.7 (AT k)", 2)
C(S, "explain", "Why does random sampling give results that are more reliable?",
  "It avoids bias in choosing individuals, so the sample is more likely to be representative of the population and results are repeatable.",
  ["<b>Avoids bias</b>", "<b>Representative</b>/repeatable"],
  "", "MS 7401/2 Jun 2021 Q6.2", 2)
C(S, "definition", "What does the standard deviation (SD) of a mean show?",
  "How spread out the data are around the mean. A large SD means a wide spread (more variation); a small SD means values are close to the mean.",
  ["<b>Spread of data around the mean</b>", "Larger SD = <b>more variation</b>"],
  "SD is not a statistical test (ER 7401/1 Jun 2023). You will not be asked to calculate an SD in the written papers.", "Spec 3.4.7 (MS 1.10)", 3)
C(S, "data", "Two means are shown with error bars of ± 2 SD. How do you decide whether the difference between them is significant?",
  "If the ± 2 SD bars overlap, the difference is probably not significant (likely due to chance). If they do not overlap, the difference is probably significant (not due to chance).",
  ["<b>Overlap</b>: <b>no significant difference</b> / due to chance", "<b>No overlap</b>: <b>significant difference</b> / not due to chance"],
  "Say the DIFFERENCE is (not) significant, not 'the results are significant'; students still confuse which way round overlap works (ER 7401/1 Jun 2023).", "MS 7401/1 Jun 2023 Q7.1; MS 7401/2 Jun 2019 Q1.2; ER 2019, 2023", 3)
C(S, "recall", "Which statistical test is used for each: (a) comparing two means, (b) comparing observed and expected frequencies, (c) testing a relationship between two variables?",
  "(a) Student's t-test.<br>(b) Chi-squared test.<br>(c) Correlation coefficient (e.g. Spearman's rank).",
  ["(a) <b>Student's t-test</b> (comparing two means)", "(b) <b>Chi-squared</b>", "(c) <b>Correlation coefficient</b>"],
  "The sign test is not in the AQA specification; SD is not a test (ER 7401/1 Jun 2017, Jun 2023).", "MS 7401/1 Jun 2017 Q5.4; MS 7401/2 Jun 2019 Q8.4; ER 2017, 2023", 3)
C(S, "definition", "Write a suitable null hypothesis for comparing the mean shell height of snails from two beaches.",
  "There is no (significant) difference between the mean shell height of snails on beach A and beach B.",
  ["<b>No (significant) difference</b> between the <b>means</b>"],
  "Students need to practise this format, using the context of the question (ER 7401/1 Jun 2023).", "MS 7401/2 Jun 2020 Q1.4; MS 7401/1 Jun 2023 Q8.3; ER 2020, 2023", 3)
C(S, "data", "A t-test comparing two means gives P = 0.04. What does this mean?",
  "P < 0.05, so the probability that the difference is due to chance is less than 5%. Reject the null hypothesis: the difference between the means is significant.",
  ["P is <b>less than 0.05</b>", "Difference is <b>significant</b> / <b>not due to chance</b>"],
  "P = 0.04 is a probability, not the size of the difference; 'P is less than 0.04' and 'the result is significant' are rejected (MS and ER 7401/1 Jun 2017).", "MS 7401/1 Jun 2017 Q5.4; ER 2017", 3)
C(S, "explain", "Why should both the mean and the standard deviation be calculated when comparing samples?",
  "The mean summarises the typical value; the SD shows the spread, and is needed to judge whether a difference between means is likely to be real (significant) or due to chance.",
  ["<b>Mean</b> = average", "<b>SD</b> shows <b>spread</b> / whether difference is significant"],
  "", "MS 7401/2 Jun 2020 Q1.2; Spec 3.4.7", 2)
C(S, "data", "Mean number of stomata did not differ significantly between two varieties of flower (SDs overlap), but mean transpiration rate and shelf life did (SDs do not overlap). What can you conclude?",
  "Shelf life is significantly different between varieties. Number of stomata is not significantly different, so it is unlikely to explain the difference in shelf life. Transpiration rate is significantly different, so it is likely to be linked with shelf life.",
  ["Use <b>SD overlap/no overlap</b>", "<b>Shelf life significantly different</b>", "<b>Stomata number not significant</b>, so not linked", "<b>Transpiration significantly different</b>, so likely linked"],
  "Use the data given; vague references to temperature or daylight scored nothing (ER 7401/2 Jun 2022).", "MS 7401/2 Jun 2022 Q7.2; ER 2022", 2)
C(S, "practical", "A scientist samples 41 beetles in a 1 m<sup>2</sup> quadrat in a 40 m × 25 m meadow. How could the total beetle population be estimated, and what is the estimate?",
  "Find the area of the meadow (40 × 25 = 1000 m<sup>2</sup>), divide by the area of the quadrat (1000 ÷ 1 = 1000), and multiply by the number in the quadrat: 1000 × 41 = <b>41 000 beetles</b>. (Better: use the mean of many random quadrats.)",
  ["Area of plot and of <b>whole meadow</b>", "<b>Meadow area ÷ plot area</b>", "<b>× number per plot</b> = 41 000"],
  "", "MS 7401/1 Jun 2021 Q7.3", 1)

# ---------------- extra cards ----------------
C("3.4.1", "explain", "Suggest an advantage of DNA being wound around histones in eukaryotic cells.",
  "It packs the very long DNA molecules compactly (coiled into chromosomes) so they fit in the nucleus and can be condensed for cell division without tangling.",
  ["DNA packed <b>compactly</b>", "Fits in the <b>nucleus</b> / condenses for division"],
  "", "Spec 3.4.1", 1, "packing")
C("3.4.2", "recall", "Compare transcription and translation.",
  "Transcription: DNA → mRNA; in the nucleus; RNA polymerase; RNA nucleotides joined by phosphodiester bonds.<br>Translation: mRNA → polypeptide; on ribosomes in cytoplasm; tRNA and ATP; amino acids joined by peptide bonds.",
  ["Transcription: <b>DNA to mRNA</b>, <b>nucleus</b>, <b>RNA polymerase</b>", "Translation: <b>mRNA to polypeptide</b>, <b>ribosome</b>, <b>tRNA</b>, <b>peptide bonds</b>"],
  "", "Spec 3.4.2", 2)
C("3.4.2", "recall", "What are start and stop codons?",
  "A start codon (AUG) is where translation begins, coding for the first amino acid (methionine). A stop codon does not code for an amino acid; it ends translation, so the polypeptide is released.",
  ["<b>Start codon</b>: translation begins", "<b>Stop codon</b>: no amino acid, <b>translation ends</b>"],
  "You do not need to recall which codons code for which amino acids (spec 3.4.2).", "Spec 3.4.2; MS 7402/1 Jun 2018 Q5.3", 1)
C("3.4.2", "explain", "Why are there many different types of tRNA in a cell?",
  "Each type has a different anticodon and carries a specific amino acid, so there must be tRNAs to match the codons for all 20 amino acids.",
  ["Different <b>anticodons</b>", "Each carries a <b>specific amino acid</b>"],
  "", "Spec 3.4.2", 1, "trna")
C("3.4.3", "explain", "A substitution changes one amino acid with a negatively charged R group to one with a positively charged R group. Explain why this may stop an enzyme working.",
  "The different R group forms different ionic (and hydrogen) bonds, so the tertiary structure changes. If this is in or near the active site, its shape (and charge) changes, so the substrate no longer binds and fewer enzyme-substrate complexes form.",
  ["Different <b>R group</b>/charge: <b>different bonds</b>", "<b>Tertiary structure</b> changes", "<b>Active site</b> shape changes; substrate <b>no longer complementary</b>"],
  "A change far from the active site may not change its shape (MS 7402/1 Jun 2018).", "MS 7402/1 Jun 2018 Q5.5", 2)
C("3.4.3", "explain", "Explain why crossing over does not produce new combinations of alleles if the homologous chromosomes carry identical alleles.",
  "The chromatid sections exchanged carry the same alleles, so the chromatids after exchange have the same allele combinations as before.",
  ["Exchanged sections carry <b>the same alleles</b>", "<b>No new combinations</b>"],
  "", "Spec 3.4.3", 1)
C("3.4.3", "explain", "Why are the two sister chromatids of a chromosome no longer genetically identical after meiosis I?",
  "Crossing over exchanged sections between non-sister chromatids of homologous chromosomes, so each chromatid may now carry a different combination of alleles.",
  ["<b>Crossing over</b> in meiosis I", "Chromatids carry <b>different allele combinations</b>"],
  "", "Spec 3.4.3", 1, "crossover")
C("3.4.4", "data", "Describe how a frequency distribution of a characteristic changes under directional selection and under stabilising selection.",
  "Directional: the whole curve shifts towards the favoured extreme; the mean changes. Stabilising: the curve becomes narrower and taller around the same mean; the standard deviation decreases.",
  ["Directional: <b>mean shifts</b>", "Stabilising: <b>same mean</b>, <b>narrower</b> (smaller SD)"],
  "", "Spec 3.4.4 (interpret data on selection)", 2)
C("3.4.4", "data", "After a pesticide was introduced, the frequency of a resistance allele in an insect population rose from 0.02 to 0.60 over 20 generations. Explain this.",
  "The pesticide is the selection pressure. Insects with the resistance allele were more likely to survive and reproduce, passing on the allele, so its frequency increased over generations (directional selection).",
  ["Pesticide = <b>selection pressure</b>", "Resistant insects <b>survive and reproduce</b>", "<b>Pass on allele</b>; <b>frequency increases</b>"],
  "", "Spec 3.4.4 (unfamiliar context)", 2)
C("3.4.5", "explain", "A horse and a donkey can mate to produce a mule, but mules are infertile. Explain why horses and donkeys are different species.",
  "A species is defined by the ability to produce fertile offspring. Their offspring (mules) are infertile, so horses and donkeys are separate species.",
  ["Species = can produce <b>fertile offspring</b>", "Mule is <b>infertile</b>, so different species"],
  "", "Spec 3.4.5", 2)
C("3.4.5", "data", "How do you use a phylogenetic tree to decide which two species are most closely related?",
  "Find the two species whose branches join at the most recent branch point (nearest the tips): they share the most recent common ancestor and so are most closely related.",
  ["Branches joining at the <b>most recent</b> point", "<b>Most recent common ancestor</b>"],
  "", "Spec 3.4.5", 2)
C("3.4.6", "explain", "Explain why replacing a meadow with a wheat monoculture reduces the index of diversity.",
  "Almost all individuals belong to one species (wheat), and other plants are removed by herbicides, so the number of species falls and individuals are very unevenly spread between species; fewer habitats and food sources also reduce animal species.",
  ["<b>Fewer species</b>", "Most individuals are <b>one species</b>", "<b>Fewer habitats/food sources</b> for other organisms"],
  "", "Spec 3.4.6", 2)
C("3.4.7", "explain", "Why does a larger sample size make a mean more reliable?",
  "Anomalous values have less effect on the mean, and the sample is more likely to be representative of the whole population.",
  ["<b>Anomalies</b> have less effect", "More <b>representative</b>"],
  "", "Spec 3.4.7; MS 7401/2 Jun 2023 Q9.1", 2)

def validate(cs, prefix, area):
    out = []
    order = list(TOPIC)
    cs = sorted(cs, key=lambda c: order.index(c["spec"]))
    for i, c in enumerate(cs, 1):
        digits = c["spec"].replace(".", "")
        cid = f"{prefix}-{digits}-{i:03d}"
        d = {"id": cid, "subject": "Biology", "area": area, "spec": c["spec"], "topic": TOPIC[c["spec"]],
             "type": c["type"], "front": c["front"], "back": c["back"], "marks": c["marks"],
             "trap": c["trap"], "source": c["source"], "freq": c["freq"], "img": c["img"]}
        s = json.dumps(d, ensure_ascii=False)
        assert "—" not in s, cid
        assert c["type"] in "definition recall explain calculation mechanism practical test shape data equation".split()
        assert c["freq"] in (1, 2, 3)
        out.append(d)
    return out

if __name__ == "__main__":
    data = validate(cards, "b-g", "Genetic information")
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(len(data))
