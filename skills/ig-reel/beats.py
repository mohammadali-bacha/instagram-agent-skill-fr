#!/usr/bin/env python3
"""
beats.py - transforme un script de Reel en découpage minuté avant de tourner.

Version française. Estime combien de temps prend chaque ligne à l'oral, les
empile en timecodes, et signale les quatre choses qui tuent un Reel au
montage : un hook qui dépasse les trois secondes, un plan assez long pour que
le spectateur parte, une suite de lignes sans rien de concret, et une durée
totale qui ne correspond pas à ce que tu voulais faire.

Les durées sont une estimation à partir du nombre de mots et d'un débit en
mots par minute. C'est assez précis pour préparer un montage, pas pour
remplacer l'enregistrement. Règle ton propre débit avec --wpm une fois que tu
t'es chronométré en lisant un script à voix haute : en français, la plupart
des gens tombent entre 160 et 220, et la valeur par défaut ici est 180.

Utilisation
  python3 beats.py script.txt
  python3 beats.py script.txt --target 30
  python3 beats.py script.txt --wpm 185 --target 45
  pbpaste | python3 beats.py -
  python3 beats.py script.txt --json
"""

import argparse
import json
import re
import sys

LETTERS = "A-Za-zÀ-ÖØ-öø-ÿŒœÆæ"
WORD_RE = re.compile(rf"[{LETTERS}0-9$€£%'-]+")
ELISION_RE = re.compile(r"^(?:[ljmtsncd]|qu|jusqu|lorsqu|puisqu)'", re.IGNORECASE)
SENT_RE = re.compile(r"[^.!?]+[.!?]*")
CONCRETE_RE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\b|(?<![.!?]\s)(?<!^)\b[A-ZÀ-ÖØ-ÞŒÆ][a-zß-öø-ÿœæ]{2,}\b",
                         re.MULTILINE)
STOPWORDS = {
    "le", "la", "les", "un", "une", "des", "du", "de", "d", "l", "et", "ou",
    "mais", "si", "à", "a", "au", "aux", "en", "dans", "sur", "pour", "par",
    "avec", "que", "qu", "qui", "ce", "c", "ça", "cette", "ces", "est", "sont",
    "était", "été", "être", "tu", "te", "t", "toi", "ton", "ta", "tes", "vous",
    "votre", "vos", "je", "j", "moi", "mon", "ma", "mes", "me", "m", "on",
    "nous", "notre", "nos", "ils", "elles", "il", "elle", "leur", "leurs",
    "donc", "juste", "pas", "ne", "n", "y", "fait", "faire", "ai", "as", "avez",
    "avons", "ont", "va", "vais", "peut", "plus", "tout", "tous", "se", "s",
    # anglais
    "the", "an", "and", "or", "but", "if", "of", "to", "in", "on", "for",
    "with", "that", "this", "it", "is", "are", "you", "your", "i", "my", "we",
}

HOOK_WINDOW = 3.0        # secondes. Au-delà, le pouce a déjà décidé.
MAX_BEAT = 4.0           # secondes sur une idée sans changement à l'écran.
ABSTRACT_RUN = 3         # plans d'affilée sans rien de vérifiable.


def words(text):
    # « 18 000 € » se dit comme un seul nombre, donc c'est un seul mot ici.
    text = text.replace("’", "'")
    return WORD_RE.findall(re.sub(r"(?<=\d)[\s\u00a0\u202f.,](?=\d{3}\b)", "", text))


def bare(word):
    """Minuscule, sans élision : « l'argent » -> « argent »."""
    return ELISION_RE.sub("", word.lower().strip("'"))


def pretty(token):
    """Remet l'espace des milliers pour l'affichage."""
    return re.sub(r"(\d)(?=(\d{3})+$)", r"\1 ", token)


def tc(seconds):
    m, s = divmod(seconds, 60)
    return f"{int(m)}:{s:04.1f}"


def split_beats(raw, wps):
    """Une ligne = un plan, sauf si la ligne est trop longue pour en être un."""
    beats = []
    for line in [l.strip() for l in raw.splitlines()]:
        if not line:
            continue
        if len(words(line)) / wps <= MAX_BEAT * 1.5:
            beats.append(line)
            continue
        # Paragraphe long : on coupe aux fins de phrase pour que les durées
        # aient un sens.
        parts = [p.strip() for p in SENT_RE.findall(line) if p.strip()]
        buf = ""
        for part in parts:
            candidate = (buf + " " + part).strip()
            if buf and len(words(candidate)) / wps > MAX_BEAT:
                beats.append(buf)
                buf = part
            else:
                buf = candidate
        if buf:
            beats.append(buf)
    return beats


def analyse(raw, wpm=180, target=None):
    wps = wpm / 60.0
    beats = split_beats(raw, wps)
    if not beats:
        return None

    rows, clock = [], 0.0
    for i, text in enumerate(beats):
        n = len(words(text))
        dur = n / wps
        rows.append({
            "n": i + 1,
            "start": round(clock, 2),
            "dur": round(dur, 2),
            "words": n,
            "text": text,
            "concrete": len(CONCRETE_RE.findall(text)),
            "label": "",
            "flags": [],
        })
        clock += dur
    total = clock

    # Label the structural positions a Reel is actually built around.
    for r in rows:
        if r["n"] == 1 or r["start"] + r["dur"] <= HOOK_WINDOW:
            r["label"] = "HOOK"
    rows[-1]["label"] = "CTA" if rows[-1]["label"] != "HOOK" else "HOOK/CTA"
    half = total / 2
    for r in rows:
        if not r["label"] and r["start"] <= half < r["start"] + r["dur"]:
            r["label"] = "MILIEU"

    notes = []
    if rows[0]["dur"] > HOOK_WINDOW:
        rows[0]["flags"].append(f"le hook dure {rows[0]['dur']:.1f}s, au-delà des {HOOK_WINDOW:.0f}s")
        notes.append(f"Le plan 1 prend {rows[0]['dur']:.1f}s à dire. Descends à "
                     f"{int(HOOK_WINDOW * wps)} mots maximum, sinon le hook arrive après "
                     "que le spectateur a déjà décidé.")
    if rows[0]["concrete"] == 0:
        notes.append("Le plan 1 ne contient ni chiffre ni nom. Les hooks sans rien de "
                     "vérifiable sont ceux qu'on fait défiler.")

    for r in rows:
        if r["dur"] > MAX_BEAT:
            r["flags"].append(f"{r['dur']:.1f}s sur un seul plan")
    long_beats = [r["n"] for r in rows if r["dur"] > MAX_BEAT]
    if long_beats:
        notes.append(f"Plan(s) {', '.join(map(str, long_beats))} au-delà de {MAX_BEAT:.0f}s. "
                     "Coupe la ligne en deux ou change ce qui est à l'écran pendant. "
                     "Un plan fixe, c'est là que les gens partent.")

    run, start = 0, None
    for r in rows:
        if r["concrete"] == 0:
            run += 1
            start = start if start is not None else r["n"]
            if run == ABSTRACT_RUN:
                notes.append(f"Les plans {start} à {r['n']} n'ont rien de concret. "
                             "Mets un chiffre, un nom ou un prix dans l'un d'eux.")
        else:
            run, start = 0, None

    # La dernière ligne renvoie-t-elle à la première ?
    first = {bare(w) for w in words(rows[0]["text"]) if bare(w) not in STOPWORDS}
    last = {bare(w) for w in words(rows[-1]["text"]) if bare(w) not in STOPWORDS}
    loop = sorted(pretty(w) for w in first & last if w)
    if loop:
        notes.append(f"Boucle : le dernier plan reprend « {', '.join(loop[:3])} » du hook. "
                     "Les revisionnages, c'est de la portée gratuite.")
    else:
        notes.append("Pas de boucle. Le dernier plan ne partage aucun mot avec le hook, la "
                     "vidéo finit à plat. Reprendre un mot du plan 1 est le revisionnage le "
                     "moins cher qui existe.")

    if target:
        delta = total - target
        if abs(delta) <= target * 0.1:
            notes.append(f"Durée dans la cible ({total:.1f}s pour {target:g}s visées).")
        elif delta > 0:
            notes.append(f"{delta:.1f}s de trop. Coupe environ {int(delta * wps)} mots.")
        else:
            notes.append(f"{-delta:.1f}s sous la cible. Ajoute {int(-delta * wps)} mots "
                         "ou garde-la courte. Court, c'est souvent mieux.")

    return {
        "wpm": wpm, "target": target,
        "total_seconds": round(total, 2),
        "total_words": sum(r["words"] for r in rows),
        "beats": rows,
        "notes": notes,
    }


def render(a, out=sys.stdout):
    head = (f"DÉCOUPAGE  ·  {a['total_words']} mots  ·  ~{a['total_seconds']:.1f}s "
            f"à {a['wpm']:g} mots/min" + (f"  ·  cible {a['target']:g}s" if a["target"] else ""))
    print("\n" + head, file=out)
    print("=" * max(len(head), 72), file=out)
    for r in a["beats"]:
        label = f"{r['label']:<8}" if r["label"] else " " * 8
        print(f"  {tc(r['start'])}  {r['dur']:4.1f}s  {label}{r['text']}", file=out)
        for f in r["flags"]:
            print(f"  {'':>6}  {'':>5}  {'':<8}^ {f}", file=out)
    print("-" * max(len(head), 72), file=out)
    for n in a["notes"]:
        print(f"  - {n}", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Minute un script de Reel en découpage.")
    ap.add_argument("input", nargs="?", default="-", help="fichier du script, ou - pour stdin")
    ap.add_argument("--wpm", type=float, default=180, help="débit en mots/minute (180 par défaut)")
    ap.add_argument("--target", type=float, help="durée visée en secondes")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, wpm=args.wpm, target=args.target)
    if not a:
        print("script vide", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0)


if __name__ == "__main__":
    main()
