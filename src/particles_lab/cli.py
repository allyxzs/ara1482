"""CLI for ARA 1482."""
import argparse, json, sys
from .core import analyze, demo, chart_svg, DEMO_INPUT
from .server import serve, PORT

VERSION = "1.0.0"

def main(argv=None):
    p = argparse.ArgumentParser(prog="ara1482", description="Particles in Space Lab")
    p.add_argument("--version", action="store_true")
    p.add_argument("--lang", choices=["en", "pt", "es"], default="en")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("demo")
    a = sub.add_parser("analyze"); a.add_argument("file")
    g = sub.add_parser("grafico"); g.add_argument("--out", default="assets/grafico.svg")
    s = sub.add_parser("serve"); s.add_argument("--port", type=int, default=PORT)
    args = p.parse_args(argv)
    if args.version:
        print(f"ara1482 {VERSION}"); return 0
    if args.cmd == "demo" or args.cmd is None:
        r = demo()
        print(f"ARA 1482 Particles in Space Lab — demo (GPS-like orbit, {DEMO_INPUT['altitude_km']} km)")
        print(f"region={r['region']} L={r['l_shell']} flux={r['flux_index']}/10 dose={r['dose_mrad_day']} mrad/day TID={r['tid_krad']} krad SEE={r['see_risk']}")
        print(r["verdict"][args.lang])
        return 0
    if args.cmd == "analyze":
        with open(args.file, encoding="utf-8") as f:
            payload = json.load(f)
        print(json.dumps(analyze(**payload), ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "grafico":
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(chart_svg())
        print(f"wrote {args.out}"); return 0
    if args.cmd == "serve":
        serve(args.port); return 0
    return 0

if __name__ == "__main__":
    sys.exit(main())
