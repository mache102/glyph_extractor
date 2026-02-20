# glyph_extractor

Minimal font subsetting utility for reducing large TTF/OTF files to only the glyphs you need.

Perfect for shrinking CJK fonts (e.g. Korean, Japanese, Chinese) when you only use Latin characters.

---

## 🚀 Setup

```bash
pip install fonttools brotli
```

## Usage

Default output is woff2, but you can specify ttf with `--format ttf`.

Extract Latin characters (ASCII):

```bash
python3 subset_font.py input.ttf latin
```
(Output will be written to a separate file)

Emoji range:

```bash
python3 subset_font.py input.ttf emoji
```

Custom unicode range:

```bash
python3 subset_font.py input.ttf custom --unicodes U+0020-007E,U+2013,U+2014
```