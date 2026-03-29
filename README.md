# Romaji to Kana Converter

A simple command-line Python utility that translates strings from Romaji into Hiragana or Katakana. It optionally copies the output immediately into your system clipboard via the `-c` flag.

## Prerequisites

- Python 3.6+
- [`romkan2`](https://pypi.org/project/romkan2/) for Japanese character conversions.
- [`pyperclip`](https://pypi.org/project/pyperclip/) for clipboard interactions.

To install the required dependencies, run:

```bash
pip install romkan2 pyperclip
```

## Usage

You can use the script from your terminal:

```bash
python romaji_converter.py <romaji> [flags]
```

### Examples

**Default (Hiragana):**
```bash
python romaji_converter.py haruto
# Output: はると
```

**Katakana (`-k` or `--katakana`):**
```bash
python romaji_converter.py haruto -k
# Output: ハルト
```

**Copy Output to Clipboard (`-c` or `--copy`):**
```bash
python romaji_converter.py naruto -c
# Output: なると
# (Copied to clipboard!)
```

You can combine flags natively:
```bash
python romaji_converter.py gaburieru -kc
# Output: ガブリエル
# (Copied to clipboard!)
```
