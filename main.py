# SPDX-License-Identifier: MIT
import os

# Golden Carpet Powder: carpet class. One 200g shaker bottle:
# 190g baking soda + 10g fragrance (5%, 200 drops).
RECIPE = (
    "Golden Carpet Powder, a J'adore-inspired carpet deodorizing "
    "powder for one 200g shaker bottle: put 190g baking soda in a "
    "big bowl, then count over it 10g fragrance oils (5%, 200 "
    "drops) base first: musk 20, vanilla 20, cedar 10, blackberry "
    "10; then heart: jasmine 20, lily-of-the-valley 10, tuberose "
    "10, freesia 10, rose 20, orchid 10, plum 10, violet 10; then "
    "top last: pear 20, melon 10, magnolia 10, peach 10, mandarin "
    "10, bergamot 10. Whisk until evenly damp, shaker-bottle it. "
    "Rest cool and dark 7 days, shaking daily; sniff-test day 3, "
    "jasmine should bloom first. Shake over carpet, wait 30 "
    "minutes, vacuum; dab wrists too: pear sparkles, jasmine-rose "
    "blooms, musk-vanilla-cedar trails 6-8 hours. Patch test a "
    "pinch rubbed on your inner forearm, wait 24 hours, skip "
    "broken skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
