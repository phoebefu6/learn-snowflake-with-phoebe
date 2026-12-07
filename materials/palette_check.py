"""Palette check for learn-snowflake-with-phoebe (2026-12-07).
Prints WCAG contrast for every text-on-fill pair the stylesheet and figures use, and CIEDE2000
Delta E of --indigo and of the brand sky #29B5E8 against every sibling course's --indigo.
Run: python3 materials/palette_check.py   (exit 1 if any required pair is under its floor)"""
import glob, os, re, sys
import numpy as np
from skimage.color import rgb2lab, deltaE_ciede2000

P = {
    "sky": "#29B5E8",        # Snowflake brand sky blue (Phoebe's pick): wash, fill, border, band. Never white text on it.
    "indigo": "#11567F",     # --indigo: fills that carry white text (masthead, buttons, verdict pills)
    "deep": "#0A3A57",       # --indigo-deep: accent TEXT on white and on tints
    "mid": "#1A8CBF",        # --indigo-mid: borders and figure strokes only
    "soft": "#8AD3F1",       # --indigo-soft: hover borders, soft fills with ink text
    "t50": "#EAF7FD",        # --indigo-50 tint
    "sky50": "#DDF3FC",      # --cyan-50: sky wash
    "ink": "#10222E",
    "muted": "#4B5E6B",
    "faint": "#B9C9D3",
    "hair": "#E2EBF0",
    "warm": "#FF9F36",       # Snowflake orange as the warm contrast: FILL with ink text only
    "warmink": "#8A4500",    # warm TEXT
    "warm50": "#FFF2E3",
    "white": "#FFFFFF",
}

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

PAIRS = [  # (text, fill, floor, where)
    ("white", "indigo", 4.5, "masthead, buttons, verdict pill, prompt-box label"),
    ("white", "deep", 4.5, "agenda a1, deep fills in figures"),
    ("ink", "sky", 4.5, "agenda a4, sky fills in figures, chips"),
    ("ink", "warm", 4.5, "agenda a3, the one highlighted thing in a figure"),
    ("ink", "soft", 4.5, "soft fills"),
    ("ink", "t50", 4.5, "agenda a2, tints"),
    ("ink", "white", 4.5, "body"),
    ("muted", "white", 4.5, "muted text"),
    ("muted", "t50", 4.5, "muted on tint"),
    ("muted", "sky50", 4.5, "muted on sky wash"),
    ("deep", "white", 4.5, "accent text"),
    ("deep", "t50", 4.5, "accent text on tint"),
    ("deep", "sky50", 4.5, "accent text on sky wash"),
    ("deep", "warm50", 4.5, "accent text on warm tint"),
    ("indigo", "white", 4.5, "links / --indigo text on white"),
    ("indigo", "t50", 4.5, "--indigo text on tint"),
    ("warmink", "white", 4.5, "warm text"),
    ("warmink", "warm50", 4.5, "warm text on warm tint"),
    ("ink", "warm50", 4.5, "ink on warm tint"),
    ("ink", "sky50", 4.5, "ink on sky wash"),
    ("white", "sky", 4.5, "FORBIDDEN pair, printed for the record"),
    ("white", "mid", 4.5, "FORBIDDEN pair, printed for the record"),
    ("sky", "white", 3.0, "FORBIDDEN as text or lone stroke on white: sky is a fill, wash or band beside ink"),
]

def lab(h):
    a = np.array([[[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]]])
    return rgb2lab(a)[0, 0]

def siblings():
    out = {}
    for f in glob.glob(os.path.expanduser("~/Documents/Claude_Work/github_repo/learn-*/assets/style.css")):
        name = f.split("/")[-3]
        if name == "learn-snowflake-with-phoebe":
            continue
        m = re.search(r"--indigo:\s*(#[0-9A-Fa-f]{6})", open(f, encoding="utf-8", errors="ignore").read())
        if m:
            out[name] = m.group(1).upper()
    return out

def main():
    bad = 0
    print("CONTRAST (text on fill)")
    for t, f, floor, where in PAIRS:
        v = cr(P[t], P[f])
        forbidden = where.startswith("FORBIDDEN")
        ok = v >= floor
        flag = "forbidden" if forbidden else ("ok" if ok else "FAIL")
        if not ok and not forbidden:
            bad += 1
        print(f"  {t:8s} on {f:7s} {P[t]} / {P[f]}  {v:5.2f}  {flag:9s} {where}")
    sib = siblings()
    print(f"\nCIEDE2000 vs {len(sib)} sibling --indigo values")
    for key in ("indigo", "sky", "deep"):
        L = lab(P[key])
        d = sorted((float(deltaE_ciede2000(L, lab(h))), n, h) for n, h in sib.items())
        print(f"  {key} {P[key]}: nearest " + "; ".join(f"{n} {h} {de:.1f}" for de, n, h in d[:4]))
    for n in ("learn-azure-with-phoebe", "learn-gcp-with-phoebe", "learn-sql-with-phoebe"):
        if n in sib:
            print(f"  named sibling {n} {sib[n]}: indigo {float(deltaE_ciede2000(lab(P['indigo']), lab(sib[n]))):.1f}, "
                  f"sky {float(deltaE_ciede2000(lab(P['sky']), lab(sib[n]))):.1f}, deep {float(deltaE_ciede2000(lab(P['deep']), lab(sib[n]))):.1f}")
    print("\nREQUIRED PAIRS FAILING:", bad)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
