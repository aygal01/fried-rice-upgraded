"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only.
"""

import os

ENTRY = """SMOKY CHILLI-CRUNCH FRIED RICE - Serves 2.
SAUCE: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp dark soy, 1 tsp sesame oil, 1/2 tsp sugar, pinch white pepper.
PROTEIN: 150g chicken thigh (or prawns).
VEG: 100g charred corn kernels, 80g peas, 2 spring onions.
EGG: 2, beaten. AROMATICS: 3 garlic cloves, 1 tbsp ginger, 1 chilli.
1. Heat wok on HIGH 2 min; add 1 tbsp smoked chilli oil.
2. Fry chicken 3 min till golden; set aside.
3. Scramble eggs 30 sec, remove.
4. Fry garlic, ginger, chilli 30 sec; add corn, char 2 min.
5. Add 400g cold day-old rice; press, fry 3 min for wok hei.
6. Pour sauce round the wok edge; toss 2 min.
7. Fold in chicken, egg, peas; top with spring onions and garlic-chilli crunch.
VARIATIONS: (1) Prawn + lime zest, fish sauce not soy. (2) Veggie: smoked tofu and mushrooms.
TIPS: (1) Use cold day-old rice - fresh rice steams and clumps. (2) Sear in batches on max heat; crowding kills the smoke. (3) Sauce round the hot edge, not on rice, so grains stay dry.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
