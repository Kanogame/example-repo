import argparse
import hashlib
import sys


def main():
    parser = argparse.ArgumentParser(description="Calculate an MD5 hash.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("-t", "--text", help="Text to hash")
    source.add_argument("-f", "--file", help="Path to a file to hash")
    args = parser.parse_args()

    md5 = hashlib.md5()

    if args.text is not None:
        md5.update(args.text.encode("utf-8"))
    else:
        try:
            with open(args.file, "rb") as file:
                for chunk in iter(lambda: file.read(65536), b""):
                    md5.update(chunk)
        except OSError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1

    print(md5.hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
