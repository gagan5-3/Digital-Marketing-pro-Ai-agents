"""Command line interface for offline marketing research."""
import argparse
import json
import logging
from pathlib import Path
from .workflow import run
from .ai import interpret
from .providers import from_env, ProviderError
from .seo import analyze
from .content import brief
from .competitor import compare


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", choices=["seo", "content", "competitor", "workflow"])
    parser.add_argument("input", type=Path, help="JSON input file")
    parser.add_argument('--ai', action='store_true', help='Send evidence to configured model')
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO)
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Expected a JSON object")
        if args.agent == "workflow":
            result = run(data)
        else:
            result = {"seo": analyze, "content": brief, "competitor": compare}[args.agent](**data)
        if args.ai:
            result = {"evidence": result, "ai_recommendations": interpret(args.agent, result, from_env())}
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except ProviderError as exc:
        logging.error('%s', exc)
        return 1
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        logging.error("Invalid input or unreadable file; check the documented schema.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
