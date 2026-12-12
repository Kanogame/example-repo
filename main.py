import argparse
import hashlib
import sys


def main():
    # Я перевел файл на русский
    parser = argparse.ArgumentParser(description="Подсчитать md5 хеш.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("-t", "--text", help="Текст, который нужно захешировать")
    source.add_argument("-f", "--file", help="Путь к файлу который захешируется")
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
            print(f"Ой, ошибка: {exc}", file=sys.stderr)
            return 1

    print(md5.hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
