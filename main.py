from pathlib import Path

CONCENTRATE_FORMULA = (
    "Inspired-by home blend, 10 ml concentrate: 3.0 ml ambroxan 10% in DPG, "
    "2.0 ml Iso E Super, 1.5 ml cedarwood oil, 1.0 ml fir balsam absolute 10%, "
    "0.8 ml jasmine absolute 10%, 0.7 ml saffron tincture 1%, "
    "0.5 ml oakmoss absolute 10%, 0.5 ml ethyl maltol 10% for the sugar-cane glow."
)

BLENDING_AND_CARE = (
    "Add base first, then heart, saffron last; rest 48 hours. "
    "Dilute 2 ml concentrate into 8 ml perfumer's alcohol (20%), macerate 3-4 weeks "
    "in the dark, shaking weekly. Patch-test, wear 1-2 sprays on warm skin, "
    "store cool and dark; it settles sweeter and woodier after week two."
)

ENTRY = " ".join((CONCENTRATE_FORMULA, BLENDING_AND_CARE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
