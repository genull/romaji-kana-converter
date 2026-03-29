import argparse
import romkan2
import pyperclip

def main():
    parser = argparse.ArgumentParser(description="Convert Romaji to Hiragana or Katakana.")
    parser.add_argument("romaji", type=str, help="The Romaji string to convert (e.g., 'haruto')")
    parser.add_argument("-k", "--katakana", action="store_true", help="Convert to Katakana instead of Hiragana")
    parser.add_argument("-c", "--copy", action="store_true", help="Copy the result to the clipboard")

    args = parser.parse_args()

    romaji_text = args.romaji

    if args.katakana:
        result = romkan2.to_katakana(romaji_text)
    else:
        result = romkan2.to_hiragana(romaji_text)

    print(result)

    if args.copy:
        pyperclip.copy(result)
        print("(Copied to clipboard!)")

if __name__ == "__main__":
    main()
