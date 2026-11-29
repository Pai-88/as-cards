# Card schema

Each file in `data/cards/` is a JSON array of cards:

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Unique id, `c-` Chemistry or `b-` Biology, then area letter, spec digits and a number |
| `subject` | `Chemistry` or `Biology` | |
| `area` | string | Chemistry: Physical, Inorganic, Organic. Biology: AS topic name |
| `spec` | string | AQA specification reference, e.g. `3.1.3.5` (or `RP4` for a required practical) |
| `topic` | string | Short topic name within the spec section |
| `type` | enum | definition, recall, explain, calculation, mechanism, practical, test, shape, data, equation |
| `front` | HTML | The question, as an exam would ask it |
| `back` | HTML | Model answer |
| `marks` | HTML[] | One entry per mark point; the scoring words in `<b>` |
| `trap` | HTML | The mistake named by examiners' reports or mark-scheme rejects ("" if none) |
| `source` | string | Mark scheme, examiners' report and/or spec reference the card is grounded in |
| `freq` | 1 to 3 | How often the point is examined (3 = most years) |
| `img` | string | Optional image in `assets/card_images/` shown on the back |

Allowed HTML: `<b> <i> <sub> <sup> <br>`. No em dashes. Validated by `tools/build.py --check` and `tests/test_cards.py`.
