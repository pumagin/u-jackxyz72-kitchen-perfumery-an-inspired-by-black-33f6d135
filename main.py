import os

ENTRY = """Black Opium-inspired kitchen perfume (not a copy) - 30.0g, 15% EDP
Weigh (0.1g scale, glass beaker):
Top: pear accord 0.60g, pink pepper oil 0.20g. Heart: coffee CO2 extract 0.80g, jasmine absolute 0.50g, orange blossom absolute 0.40g. Base: vanillin (vanilla) 1.00g, patchouli oil 0.40g, cedarwood oil 0.60g. Perfumer's alcohol (96% cosmetic ethanol) 25.50g. Total 30.00g (about 35ml).
Method: gloves, no flame. Stir vanillin into half the alcohol until dissolved; never heat alcohol. Add coffee, patchouli and cedar, then jasmine and orange blossom, then pear and pink pepper; add remaining alcohol, stir 1 min. Funnel into clean 50ml amber spray bottle; cap, shake.
Macerate cool and dark 2 weeks, shaking daily in week 1; then cure 1-2 more weeks before judging. Decant off any sediment.
Safety: check supplier IFRA skin limits first. Patch-test 1 spray inside elbow, wait 24-48h, stop if red/itchy. Avoid eyes, broken skin, children, flames. Personal use only.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
