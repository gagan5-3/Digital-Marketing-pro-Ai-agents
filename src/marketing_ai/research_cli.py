import argparse
import json
from pathlib import Path
from .research import research
from .research_exports import export

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--brand",required=True)
    p.add_argument("--website",required=True)
    p.add_argument("--keyword",action="append",required=True)
    p.add_argument("--country",default="IN")
    p.add_argument("--ai",action="store_true")
    p.add_argument("--export",type=Path,default=Path("research.json"))
    a=p.parse_args()
    try:
        report=research(a.brand,a.website,a.keyword,a.country,a.ai)
        a.export.write_bytes(export(report,a.export.suffix.lower().lstrip(".")))
    except (ValueError,RuntimeError,OSError,ImportError):
        p.exit(1,"Research or export failed; check configuration and dependencies.\n")
    return 0
