# One-Line Recipe for the Perfect Pancakes

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/ciqqqs-stack/makefun-dec26-pancakes/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/ciqqqs-stack/makefun-dec26-pancakes/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

One line (197 characters, limit 200): a complete, cookable fluffy-pancake recipe in a single sentence — ratio, leavening, rest, heat, and the flip cue.

> Whisk 1 cup flour, 2 tsp baking powder, 1 Tbsp sugar, ½ tsp salt; stir
> in ¾ cup milk + 1 Tbsp lemon, 1 egg, 2 Tbsp butter (lumpy = fluffy!),
> rest 10 min, fry medium-low till bubbles pop, flip once.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

`main.py` (standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## Test

```sh
python3 -m unittest test_entry -v
```

## License

MIT — see [LICENSE](LICENSE).
