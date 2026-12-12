#!/usr/bin/env python3
"""
caption.py - vérifie une légende Instagram et montre exactement ce que le fil
affiche avant le « ... plus ».

Version française. Instagram affiche environ 125 caractères de légende dans le
fil et cache le reste derrière un tap. Presque toutes les légendes qui ratent
ratent là : le hook est dans la troisième phrase, la première ligne est une
salutation, ou tout commence par un hashtag. Le script affiche la partie
visible dans un cadre pour que tu la lises comme un inconnu qui fait défiler,
puis passe les huit vérifications qui valent le coup.

La coupure à 125 caractères est une approximation. Le vrai chiffre change
selon l'appareil, la taille de police et l'endroit où tombent tes retours à
la ligne : vise une marge plutôt qu'une légende calibrée pour finir pile à
125. Change-la avec --truncate pour tester plus serré.

Utilisation
  python3 caption.py legende.txt
  python3 caption.py legende.txt --keywords "logiciel de devis,contrat client"
  pbpaste | python3 caption.py -
  python3 caption.py caption.txt --json
"""

import argparse
import json
import re
import sys
import textwrap

LIMIT = 2200             # Limite stricte d'Instagram pour une légende.
TRUNCATE = 125           # À peu près là où le fil coupe en « ... plus ».
HASHTAG_LIMIT = 5        # Plafond d'Instagram par post ou reel depuis le
                         # 18 déc. 2025 (contre 30 avant), annoncé par le
                         # compte @Creators : moins de hashtags (5 max), plus
                         # ciblés, plutôt que beaucoup de génériques.

HASHTAG_RE = re.compile(r"(?:^|\s)(#[\wÀ-ÿœæ]+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app|fr|be|ch|ca|eu)/\S*",
                     re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
CONCRETE_RE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\b|(?<![.!?]\s)(?<!^)\b[A-ZÀ-ÖØ-ÞŒÆ][a-zß-öø-ÿœæ]{2,}\b",
                         re.MULTILINE)

ASKS = [
    (re.compile(r"(?i)\b(?:commente|commentez|écris|écrivez|tape|tapez|mets|mettez)\s+(?:le mot\s+|« ?|\")?[A-Z0-9]{2,}\b"
                r"|\bcomment (?:the word |\")?[A-Z0-9]{2,}\b"), "commenter un mot-clé"),
    (re.compile(r"(?i)\b(?:écris|écrivez|envoie|envoyez)[- ]moi (?:en |un )?(?:dm|mp|message)\b|\ben (?:dm|mp)\b|\b(?:dm|message) me\b"),
     "écrire en DM"),
    (re.compile(r"(?i)\b(?:enregistre|enregistrez|sauvegarde|sauvegardez|garde|gardez)[- ](?:ce post|ce reel|ça|le|la)\b"
                r"|\bsave (?:this|it)\b"), "enregistrer"),
    (re.compile(r"(?i)\b(?:partage|partagez|envoie|envoyez)[- ](?:ce post|ce reel|ça|le|la|à)\b|\bshare (?:this|it)\b"),
     "partager"),
    (re.compile(r"(?i)\b(?:abonne|abonnez)[- ](?:toi|vous)\b|\bsuis[- ]moi\b|\bsuivez[- ]moi\b|\bfollow (?:me|for)\b"),
     "s'abonner"),
    (re.compile(r"(?i)\blien (?:dans|en) (?:ma |la )?bio\b|\blink in (?:my )?bio\b"), "lien en bio"),
    (re.compile(r"(?i)\b(?:swipe|glisse|glissez|fais défiler|faites défiler)\b|\btap (?:through|for|to)\b"),
     "faire défiler"),
    (re.compile(r"(?i)\bdis[- ]moi\b|\bdites[- ]moi\b|\btu en penses quoi\b|\bvous en pensez quoi\b"
                r"|\btu choisis (?:laquelle|lequel)\b|\bplutôt \w+ ou \w+ ?\?|\btell me\b|\bwhich one\b"),
     "répondre à une question"),
]

FILLER_TAGS = {"#viral", "#fyp", "#explore", "#explorepage", "#foryou", "#foryoupage",
               "#trending", "#instagood", "#love", "#follow", "#like4like", "#reels",
               "#reelsinstagram", "#viralreels", "#instadaily", "#pourtoi", "#pourtoii",
               "#foryourpage", "#tendance", "#viralfrance", "#instafrance", "#reelsfrance",
               "#abonnetoi", "#likeforlike", "#photooftheday", "#explorer", "#france",
               "#paris", "#instamood", "#motivation", "#entrepreneur"}


def visible_window(text, cut):
    """Ce que le fil montre. Instagram coupe au milieu d'un mot, ce script aussi."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  CE QUE LE FIL AFFICHE", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... plus" if truncated else "(la légende tient en entier)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add("LONGUEUR", "ÉCHEC" if chars > LIMIT else "OK",
        f"{chars} / {LIMIT} caractères" + (f", {chars - LIMIT} de trop"
                                           if chars > LIMIT else ""))

    if not first_line:
        add("1RE LIGNE", "ÉCHEC", "la légende commence par une ligne vide")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("1RE LIGNE", "ÉCHEC",
            "commence par un hashtag ou une mention, alors que c'est la seule place qui mérite une phrase")
    elif len(first_line) > cut:
        add("1RE LIGNE", "ALERTE",
            f"{len(first_line)} caractères, donc coupée à {cut} en pleine idée. "
            "Bien si la coupure crée du suspense, mauvais si elle tombe sur une subordonnée")
    else:
        add("1RE LIGNE", "OK", f"{len(first_line)} caractères, visible en entier")

    add("HOOK CONCRET", "OK" if CONCRETE_RE.search(window) else "ALERTE",
        f"{len(CONCRETE_RE.findall(window))} chiffre(s) ou nom(s) dans la partie visible"
        + ("" if CONCRETE_RE.search(window) else " - rien de vérifiable avant le tap"))

    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "ÉCHEC", f"{len(tags)} hashtags, au-dessus du plafond de {HASHTAG_LIMIT}. "
                                 "Au-delà du cinquième ils ne comptent pas et le bloc fait daté")
    elif len(tags) == HASHTAG_LIMIT and filler:
        add("HASHTAGS", "ALERTE", f"{len(tags)} hashtags, au plafond, dont "
                                  f"{len(filler)} génériques. Utilise les cinq pour des sujets")
    elif filler:
        add("HASHTAGS", "ALERTE", f"{len(tags)} hashtags, dont {len(filler)} génériques "
                                  f"({', '.join(filler[:3])}). Ils ne décrivent rien")
    else:
        add("HASHTAGS", "OK", f"{len(tags)} hashtag(s)" + (f" : {' '.join(tags)}" if tags else ""))

    if not tags:
        add("PLACE DES #", "OK", "aucun hashtag à placer")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("PLACE DES #", "ALERTE", "un hashtag est dans la partie visible : "
                                     "de la place du fil gâchée pour une étiquette")
    else:
        add("PLACE DES #", "OK", "les hashtags sont sous la coupure")

    add("LIENS", "ALERTE" if links else "OK",
        f"{len(links)} lien(s) dans la légende, et les légendes ne sont pas cliquables. "
        f"Mets-le en bio ou en DM" if links else "aucun lien mort dans le texte")

    if len(asks) == 1:
        add("UNE DEMANDE", "OK", f"un seul appel à l'action : {asks[0]}")
    elif not asks:
        add("UNE DEMANDE", "ALERTE", "aucun appel à l'action. Décide à quoi sert ce post")
    else:
        add("UNE DEMANDE", "ALERTE", f"{len(asks)} demandes ({', '.join(asks)}). "
                                     "Deux demandes, c'est comme aucune")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "ALERTE" if density > 4 else "OK",
        f"{len(emoji)} emoji, {density:.1f} pour 100 caractères"
        + (" - ça fait décoration" if density > 4 else ""))

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_window = [k for k in found if k.lower() in window.lower()]
        status = "OK" if not missing else ("ALERTE" if found else "ÉCHEC")
        add("MOTS-CLÉS", status,
            f"{len(found)}/{len(keywords)} présents"
            + (f", {len(in_window)} dans la partie visible" if found else "")
            + (f". Manquants : {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "ÉCHEC")
    warns = sum(1 for c in checks if c["status"] == "ALERTE")
    verdict = "À CORRIGER" if fails else ("À RELIRE" if warns else "PRÊTE")

    return {
        "characters": chars, "limit": LIMIT, "truncate_at": cut,
        "visible": window, "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags, "mentions": mentions, "links": links,
        "emoji": len(emoji), "asks": asks,
        "checks": checks, "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = (f"VÉRIF LÉGENDE  ·  {a['characters']} / {a['limit']} car.  ·  "
            f"{len(a['hashtags'])} hashtags  ·  {len(a['asks'])} demande(s)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<6} {c['check']:<13} {c['detail']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  VERDICT  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Vérifie une légende Instagram.")
    ap.add_argument("input", nargs="?", default="-", help="fichier de la légende, ou - pour stdin")
    ap.add_argument("--truncate", type=int, default=TRUNCATE,
                    help=f"caractères affichés avant « ... plus » ({TRUNCATE} par défaut)")
    ap.add_argument("--keywords", default="", help="termes, séparés par des virgules, sur lesquels tu veux être trouvé")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","))
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "PRÊTE" else 1)


if __name__ == "__main__":
    main()
