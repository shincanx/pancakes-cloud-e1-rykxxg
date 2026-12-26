"""Cloud-White Buttermilk: a one-line pancake recipe built around separated eggs.

The whole trick of this entry is keeping the pancake tall without making it
dense or rubbery. The dry side carries two leaveners on purpose: baking
powder does the steady lifting once heat hits the pan, while the half
teaspoon of soda reacts immediately with the acidity of the buttermilk,
neutralising its tang and giving the batter an early burst of tiny bubbles.
That pairing is why the crumb stays pale and tender instead of yellowing or
tasting faintly soapy, which is what too much soda alone would do.

The ratio note (5:6) is the flour-to-buttermilk backbone in rough volume
terms: 200 grams of flour against 240 millilitres of buttermilk makes a
batter that pours like thick cream rather than dropping in stiff spoonfuls.
A wetter batter spreads just enough in the pan to cook through before the
bottom colours too far, yet it is still viscous enough to trap gas instead
of letting every bubble escape at the surface.

Only the yolk goes in with the butter at the whisking stage. Yolk brings fat
and emulsifiers, so the melted butter disperses evenly instead of pooling,
and the crumb tastes rich without needing more than 30 grams. The white is
held back, whipped separately, and folded in last, after the ten minute
rest. Resting first lets the flour hydrate and the gluten relax, so the
batter stops fighting the spatula; folding the foam in afterwards means the
air you whipped in is not knocked out while the batter sits, and it is not
sheared apart by continued whisking either. That late fold is the cloud in
the title: mechanical air from the white, layered on top of chemical lift
from the powder and soda.

Medium-low heat protects all of that structure. A fierce pan would set a
dark crust before the centre expanded, sealing in a gummy middle. Gentler
heat gives the bubbles time to rise, swell, and open at the surface; the
moment they pop and leave little craters that do not refill is the honest
signal to flip, far more reliable than any timer, because it means the
underside has set and the interior is mostly steamed through. One final
minute is then enough to finish the second side while keeping the middle
moist, so the pancake lands soft, white, and lofty rather than browned
hard and flat. The unmeasured salt is deliberate shorthand for a generous
pinch: enough to sharpen the butter and buttermilk flavours, never enough
to make a breakfast pancake taste seasoned like a savoury fritter.
"""

import os
from pathlib import Path

ENTRY = (
    "Whisk 200g flour, 2tsp baking powder, 1/2tsp soda, salt, "
    "240ml buttermilk, yolk, 30g butter (5:6); rest 10min, fold in "
    "whipped white last, medium-low pan, flip as bubbles pop open, "
    "1min more\u2014clouds."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
