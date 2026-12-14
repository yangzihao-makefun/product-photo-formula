import os

# Product-photo prompt formula, under 120 words.
# Every photographic decision is a locked slot:
# product, angle, lens, light, background, surface,
# props, style, negatives. The filled example uses
# a ceramic mug so a seller can see the template
# working before swapping in their own product.
# Revision: negatives locked in both halves.
LINE = (
    "Template: '[PRODUCT] on [SURFACE], [ANGLE] view, [LENS]mm lens, "
    "[LIGHT] lighting from [DIRECTION], [BACKGROUND] backdrop, "
    "[PROPS: none/one], studio e-commerce photo, sharp focus, true "
    "colours, soft shadow, no hands, no text, no watermark.' "
    "Example: 'matte ceramic mug on pale oak, three-quarter view, "
    "85mm lens, diffused window light from the left, warm white "
    "backdrop, one linen napkin, studio e-commerce photo, sharp "
    "focus, true colours, soft shadow, no hands, no text.'"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
