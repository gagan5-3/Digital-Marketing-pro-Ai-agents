import argparse
import json
from pathlib import Path
from .seo import analyze
from .content import brief
from .competitor import compare


def main():
    parser = argparse.ArgumentParser(description="Local marketing agents")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("seo").add_argument("html", type=Path)
    content = sub.add_parser("content")
    content.add_argument("topic")
    content.add_argument("audience")
    rival = sub.add_parser("competitor")
    rival.add_argument("own", type=Path)
    rival.add_argument("rival", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "seo":
            result = analyze(args.html.read_text(encoding="utf-8"))
        elif args.command == "content":
            result = brief(args.topic, args.audience)
        else:
            result = compare(args.own.read_text(encoding="utf-8"),
                             args.rival.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
