#!/usr/bin/env python3
"""
hookscore.py - note la première phrase d'un Reel sur les cinq propriétés que
partagent les hooks qui retiennent, et classe un lot de hooks entre eux.

Version française. Les lexiques reconnaissent le français (accents, élisions,
montants en euros, chiffres écrits en toutes lettres) et gardent l'anglais
pour le franglais et les reels anglophones que tu analyses en veille.

Ce que c'est :  cinq heuristiques locales, calculées sur ta machine à partir
du texte seul. Elles mesurent ce que les hooks qui accrochent ont en commun :
une longueur qu'on dit en moins de trois secondes, un élément concret, un
enjeu, l'info importante devant plutôt qu'à la fin, et un spectateur à qui
on parle.

Ce que ce n'est PAS :  un prédicteur de vues. La version anglaise d'origine a
été testée sur 74 vrais hooks : elle sépare bien un vrai hook d'un hook
volontairement raté (AUC 0,83), mais départage à peine les succès et les
flops d'un même créateur (AUC 0,56, où 0,50 est un pile ou face). Les
lexiques français suivent la même logique mais n'ont pas été recalibrés sur
un corpus français : prends le score comme un filtre, pas comme un verdict.

Utilise-le pour ce qu'il fait bien : repérer les salutations, les préambules,
les hooks sans rien de concret et ceux qui prennent cinq secondes à dire. Il
ne te dira pas lequel de deux bons hooks va percer. Ça, c'est ta tête, ton
montage, ton son et à qui Instagram montre la vidéo. Fais confiance à la
courbe de rétention plutôt qu'à ce script.

Chaque critère est noté de 0 à 100. Plus c'est haut, mieux c'est.

Utilisation
  python3 hookscore.py hooks.txt              # un hook par ligne, classés
  python3 hookscore.py --hook "J'ai perdu 18 000 € à cause d'une seule clause."
  pbpaste | python3 hookscore.py -
  python3 hookscore.py hooks.txt --json
"""

import argparse
import json
import re
import statistics
import sys
import unicodedata

LETTERS = "A-Za-zÀ-ÖØ-öø-ÿŒœÆæ"
UPPER = "A-ZÀ-ÖØ-ÞŒÆ"
LOWER = "a-zß-öø-ÿœæ"

WORD_RE = re.compile(rf"[{LETTERS}0-9$€£%'-]+")
# Élisions : « j'ai », « l'argent », « qu'on » se disent comme un seul mot.
ELISION_RE = re.compile(r"^(?:[ljmtsncd]|qu|jusqu|lorsqu|puisqu|quoiqu|presqu)'", re.IGNORECASE)
NUMBER_RE = re.compile(
    r"[$€£]\s?\d[\d,.]*"                                   # montant, devise devant
    r"|\b\d[\d,.]*\s?(?:[$€£]|k€|k\$|m€|%|k\b|x\b|h\b|min\b|s\b"
    r"|heures?\b|minutes?\b|secondes?\b|jours?\b|semaines?\b|mois\b|ans?\b|années?\b"
    r"|euros?\b|balles\b|hrs?\b|hours?\b|mins?\b|days?\b|weeks?\b|months?\b|years?\b)?",
    re.IGNORECASE)
PROPER_RE = re.compile(rf"(?<![.!?]\s)(?<!^)\b[{UPPER}][{LOWER}]{{2,}}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")
MONEY_SIGN_RE = re.compile(r"[$€£]\s?\d|\d\s?(?:[$€£]|k€|euros?\b|balles\b)", re.IGNORECASE)

# Un hook parlé dit ses chiffres à voix haute. « Zéro euro » et « vingt mille
# balles » sont aussi concrets que « 0 € » et « 20 000 € ». « Un » et
# « premier » sont absents exprès : ce sont des mots de remplissage bien plus
# souvent que des quantités.
SPOKEN_NUMBERS = {
    "zéro", "zero", "deux", "trois", "quatre", "cinq", "six", "sept", "huit",
    "neuf", "dix", "onze", "douze", "quinze", "vingt", "trente", "quarante",
    "cinquante", "soixante", "cent", "cents", "mille", "million", "millions",
    "milliard", "milliards", "douzaine", "moitié", "double", "triple", "deux fois",
    # anglais
    "two", "three", "four", "five", "seven", "eight", "nine", "ten", "eleven",
    "twelve", "fifteen", "twenty", "thirty", "forty", "fifty", "hundred",
    "thousand", "billion", "dozen", "half", "twice",
}
MONEY_WORDS = {
    "euro", "euros", "balles", "boules", "patates", "k", "pourcent", "pour cent",
    "centimes", "millionnaire", "milliardaire", "chiffre d'affaires", "ca",
    "bénéfice", "bénéfices", "salaire", "smic", "loyer", "facture", "devis",
    "tarif", "tarifs", "prix",
    "dollars", "dollar", "bucks", "grand", "percent", "revenue", "profit", "salary", "rent",
}

# Les mots qui mettent quelque chose en jeu. Un hook sans aucun de ces mots
# est une affirmation ; un hook avec un seul est une raison de rester.
STAKES = {
    "arrête", "arrêtez", "arrêter", "stop", "jamais", "erreur", "erreurs",
    "faux", "fausse", "perdu", "perdue", "perdus", "perdre", "perds", "perd",
    "perte", "pertes", "coûte", "coûté", "coûter", "coût", "ruiné", "ruinée",
    "fauché", "fauchée", "raté", "ratée", "rater", "échec", "échoué",
    "personne", "rien", "pas", "ne", "n", "aucun", "aucune", "sans",
    "quitté", "quitter", "démissionné", "viré", "virée", "supprimé", "supprime",
    "supprimer", "tué", "tue", "remplacé", "remplace", "remplacer", "coupé",
    "battu", "gratuit", "gratuite", "payé", "payée", "facturé", "embauché",
    "économisé", "économiser", "premier", "première", "interdit", "interdite",
    "illégal", "pire", "déteste", "détesté", "haine", "gaspillé", "gaspiller",
    "arnaque", "arnaqué", "mensonge", "menti", "mentir", "vérité", "secret",
    "caché", "cachée", "volé", "volée", "avant", "jusqu'à", "jusqu", "au lieu",
    "mais", "sauf", "problème", "risque", "danger", "attention", "regret",
    "regrette", "dois", "devrais", "devez", "faut", "encore", "déjà",
    "seulement", "contre", "vs", "versus", "trop", "piège", "galère", "flop",
    "flopé", "banni", "shadowban", "bloqué", "plainte", "procès", "amende",
    # anglais
    "never", "wrong", "mistake", "mistakes", "lost", "lose", "losing", "cost",
    "costs", "broke", "broken", "failed", "failure", "fail", "nobody", "no",
    "not", "don't", "dont", "can't", "won't", "quit", "fired", "deleted",
    "killed", "replaced", "free", "paid", "saved", "first", "banned",
    "illegal", "worst", "hate", "wasted", "scam", "lie", "lied", "truth",
    "hidden", "stole", "stolen", "before", "until", "instead", "but",
    "problem", "risk", "warning", "regret", "should", "still", "already",
    "only", "without", "actually",
}

# Ouvertures qui dépensent la première seconde à ne rien dire.
WEAK_OPENERS = [
    "alors", "bon", "bref", "ok", "okay", "salut", "coucou", "hello", "hey",
    "bonjour", "bonsoir", "yo", "bienvenue", "aujourd'hui", "aujourd hui",
    "en gros", "honnêtement", "franchement", "écoute", "écoutez", "euh", "hum",
    "donc", "juste", "laisse moi", "laissez moi", "je voulais", "je veux",
    "l'un des", "une des", "un des", "est ce que", "est-ce que", "as tu",
    "avez vous", "tu sais", "vous savez", "dans cette", "dans ce", "il y a",
    "y a", "voici", "quand on", "si tu as déjà", "en tant que", "petite vidéo",
    "petit reel", "on se retrouve", "les amis", "les gars", "les filles",
    # anglais
    "so", "hi", "guys", "alright", "welcome", "today", "basically", "honestly",
    "look", "listen", "um", "let's", "i wanted", "i want", "have you",
    "did you", "do you", "are you", "in this", "in today", "there is",
    "there are", "this is", "you know",
]

# Impératifs qui méritent la première place.
IMPERATIVES = {
    "arrête", "arrêtez", "stop", "vole", "volez", "copie", "copiez", "supprime",
    "supprimez", "essaie", "essaye", "essayez", "regarde", "regardez", "lis",
    "lisez", "enregistre", "enregistrez", "garde", "gardez", "utilise",
    "utilisez", "construis", "fais", "faites", "écris", "écrivez", "envoie",
    "envoyez", "prends", "prenez", "commence", "commencez", "lâche", "lâchez",
    "quitte", "quittez", "jamais", "toujours", "ne", "mets", "mettez", "lance",
    "lancez", "vérifie", "vérifiez", "teste", "testez", "oublie", "oubliez",
    "évite", "évitez", "change", "changez", "note", "notez", "imagine",
    # anglais
    "steal", "copy", "delete", "try", "watch", "read", "save", "use", "build",
    "make", "write", "send", "take", "start", "never", "always", "don't", "do",
    "put", "run", "check",
}

SECOND_PERSON_RE = re.compile(
    r"\b(?:tu|te|toi|ton|ta|tes|vous|votre|vos|you|your|you're|youre|yourself)\b|\bt'",
    re.IGNORECASE)
FIRST_PERSON_RE = re.compile(
    r"\b(?:je|moi|mon|ma|mes|me|on|nous|notre|nos|i|my|me|we|our)\b|\b[jm]'",
    re.IGNORECASE)

DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:arr[êe]te(?:z)? de scroller|ne scrolle(?:z)? pas|stop,? ne scrolle|stop scrolling|don'?t scroll)"),
     "Ouvre sur « arrête de scroller ». Réclamer l'attention prouve qu'on ne l'a pas méritée."),
    (re.compile(r"(?i)\b(?:dans (?:cette|la|ma) (?:vidéo|video|reel)|aujourd'?hui je vais (?:te|vous) montrer"
                r"|je vais (?:te|vous) (?:montrer|expliquer|apprendre) comment"
                r"|in (?:this|today'?s) (?:video|reel)|i'?m going to show you)\b"),
     "Préambule de vidéo. Supprime-le et ouvre directement sur le résultat."),
    (re.compile(r"(?i)^\s*(?:salut|coucou|hello|hey|bonjour|bonsoir|yo|hi|what'?s up|bienvenue|welcome)\b"),
     "Salutation. Personne n'est venu sur le fil pour qu'on lui dise bonjour."),
    (HASHTAG_RE,
     "Hashtag dans le hook. Les hashtags vont en bas de la légende, si tant est qu'ils servent."),
    (EMOJI_RE,
     "Emoji dans le hook. À taille de hook, le texte à l'écran a la place pour des mots ou un emoji, pas les deux."),
]

WORDS_PER_SECOND = 3.0                   # ~180 mots/minute, débit de reel en français


def clamp(n):
    return max(0.0, min(100.0, n))


def normalise(text):
    """Apostrophes droites, séparateurs de milliers retirés (« 18 000 » = un mot)."""
    text = unicodedata.normalize("NFC", text).replace("’", "'").replace("‘", "'")
    text = re.sub(r"(?<=\d)[\s  .,](?=\d{3}\b)", "", text)
    return text


def tokens(text):
    """Mots tels qu'on les dit : l'élision est rattachée au mot suivant."""
    return WORD_RE.findall(normalise(text))


def lemmas(text):
    """Mots en minuscules, élision retirée, pour comparer aux lexiques.
    « n'ai » donne « n » puis « ai » pour que la négation compte."""
    out = []
    for w in tokens(text):
        low = w.lower().strip("'")
        m = ELISION_RE.match(low)
        if m:
            out.append(m.group(0)[:-1])
            low = low[m.end():]
        if low:
            out.append(low)
    return out


def check_length(text):
    """Un hook doit tomber avant que le pouce ne bouge. Environ deux secondes."""
    n = len(tokens(text))
    secs = n / WORDS_PER_SECOND
    chars = len(text.strip())
    if 5 <= n <= 13:                     # le français a plus de petits mots
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 13) * 11)
    if chars > 60:                       # deux lignes de gros texte à l'écran
        score -= 12
    return clamp(score), f"{n} mots, {chars} caractères, ~{secs:.1f}s à l'oral (idéal : 5 à 13 mots)"


def check_specificity(text):
    """Un élément concret vaut mieux que trois abstraits."""
    norm = normalise(text)
    nums = [n.strip() for n in NUMBER_RE.findall(norm) if n.strip()]
    propers = set(PROPER_RE.findall(norm))
    low = lemmas(text)
    joined = " ".join(low)
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    spoken += [p for p in ("deux fois", "pour cent", "chiffre d'affaires") if p in joined]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} élément(s) concret(s)" + (f" : {found}" if found else
                   " - pas de chiffre, pas de nom, rien de vérifiable"))


def check_stakes(text):
    """Tension, coût, négation. Quelque chose que le spectateur pourrait perdre."""
    low = lemmas(text)
    joined = " " + " ".join(low) + " "
    markers = sorted({x for x in low if x in STAKES and x != "n"})
    if "n" in low and "pas" not in markers and "jamais" not in markers and "rien" not in markers:
        markers.append("ne...")
    for phrase in ("au lieu", "jusqu'à", "à cause"):
        if f" {phrase} " in joined and phrase not in markers:
            markers.append(phrase)
    if MONEY_SIGN_RE.search(normalise(text)):
        markers.append("un prix")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} marqueur(s) d'enjeu" + (f" : {', '.join(markers[:4])}" if markers else
                                           " - rien n'est en jeu dans cette phrase")
    return clamp(score), detail


def check_frontload(text):
    """Le mot intéressant ne peut pas être en neuvième position."""
    w = tokens(text)
    if not w:
        return 0.0, "vide"
    low = [x.lower().strip("'") for x in w]
    opener = " ".join(low[:3]).replace("-", " ")
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        weak_n = weak.replace("-", " ")
        if opener == weak_n or opener.startswith(weak_n + " ") or low[0] == weak_n:
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        bare = ELISION_RE.sub("", token)
        if (bare in STAKES or token in STAKES or bare in SPOKEN_NUMBERS or bare in MONEY_WORDS
                or NUMBER_RE.match(w[i]) or (i and PROPER_RE.match(w[i]))
                or token.startswith("n'")):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "aucun mot fort dans toute la phrase"
    elif payload <= 3:
        base = 100.0
        where = f"mot fort en position {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"mot fort en position {payload + 1}, peut remonter"
    else:
        base = 40.0
        where = f"mot fort en position {payload + 1}, trop tard"
    detail = where + (f" ; ouverture faible « {hit_opener} »" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text):
    """Adressé à un spectateur, ou dans le vide."""
    norm = normalise(text)
    low = lemmas(text)
    if SECOND_PERSON_RE.search(norm):
        return 100.0, "parle au spectateur"
    if low and low[0] in IMPERATIVES:
        return 90.0, f"ouvre sur un impératif (« {low[0]} »)"
    if FIRST_PERSON_RE.search(norm):
        return 70.0, "première personne, aucun spectateur nommé"
    return 35.0, "troisième personne, personne dans la pièce"


CHECKS = ["LONGUEUR", "CONCRET", "ENJEU", "ATTAQUE", "ADRESSE"]


def run(text):
    results = {
        "LONGUEUR": check_length(text),
        "CONCRET": check_specificity(text),
        "ENJEU": check_stakes(text),
        "ATTAQUE": check_frontload(text),
        "ADRESSE": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(normalise(text))]
    scores = [results[c][0] for c in CHECKS]
    # Le critère le plus faible plafonne le hook, même logique que detect.py :
    # une seule faiblesse suffit pour que le pouce continue de descendre.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "FORT" if overall >= 70 and min(scores) >= 55 and not flags else (
        "MOYEN" if overall >= 50 else "FAIBLE")
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nSCORE DU HOOK", file=out)
    print("=" * 62, file=out)
    print(f"  « {text.strip()} »\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'SCORE':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  RÉDHIBITOIRE  {f}", file=out)
    if verdict != "FORT":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Critère le plus faible : {weakest}. Corrige celui-là et relance.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nCLASSEMENT DES HOOKS\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        print(f"        plus faible : {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        rédhibitoire : {f}", file=out)
    print("\nTourne le premier. S'il est sous 50, aucun de ceux-là n'est le bon hook.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Note un hook de Reel sur cinq propriétés.")
    ap.add_argument("input", nargs="?", default="-", help="fichier avec un hook par ligne, ou -")
    ap.add_argument("--hook", help="note un seul hook passé en ligne de commande")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("rien à noter", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
