import re

TOPICS = {
    "3.3.1.1": "Nomenclature",
    "3.3.1.2": "Reaction mechanisms",
    "3.3.1.3": "Isomerism",
    "3.3.2.1": "Fractional distillation of crude oil",
    "3.3.2.2": "Cracking",
    "3.3.2.3": "Combustion of alkanes",
    "3.3.2.4": "Chlorination of alkanes",
    "3.3.3.1": "Nucleophilic substitution",
    "3.3.3.2": "Elimination from halogenoalkanes",
    "3.3.3.3": "Ozone depletion",
    "3.3.4.1": "Structure of alkenes",
    "3.3.4.2": "Addition reactions of alkenes",
    "3.3.4.3": "Addition polymers",
    "3.3.5.1": "Alcohol production",
    "3.3.5.2": "Oxidation of alcohols",
    "3.3.5.3": "Dehydration of alcohols and RP5",
    "3.3.6.1": "Functional group tests (RP6)",
    "3.3.6.2": "Mass spectrometry",
    "3.3.6.3": "Infrared spectroscopy",
}

CARDS = []


def fmt(s):
    s = s.replace("<=>", "⇌").replace("->", "→")
    s = re.sub(r"\^\{([^}]*)\}", lambda m: "<sup>" + m.group(1).replace("-", "−") + "</sup>", s)
    s = re.sub(r"\^([0-9]?[+-])", lambda m: "<sup>" + m.group(1).replace("-", "−") + "</sup>", s)
    s = re.sub(r"_\{([^}]*)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"_(\d+|n)", r"<sub>\1</sub>", s)
    return s


def C(spec, typ, front, back, marks, trap="", source="", freq=2, img=""):
    CARDS.append({
        "subject": "Chemistry",
        "area": "Organic",
        "spec": spec,
        "topic": TOPICS[spec],
        "type": typ,
        "front": fmt(front),
        "back": fmt(back),
        "marks": [fmt(m) for m in marks],
        "trap": fmt(trap),
        "source": source if source else "Spec " + spec,
        "freq": freq,
        "img": img,
    })
