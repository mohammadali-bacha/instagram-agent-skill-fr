#!/usr/bin/env python3
"""
detect.py - cinq critères qui notent à quel point un brouillon a l'air écrit
par une machine. Version française.

Ce que c'est :  cinq heuristiques locales calquées sur les signaux que les
détecteurs d'IA publics mesurent vraiment : variation de longueur des
phrases, concret, vocabulaire tout fait, empreinte typographique et voix.
Tout est calculé sur ta machine à partir du texte seul. Rien n'est envoyé.

Ce que ce n'est PAS :  GPTZero, Originality, Copyleaks, Winston ou Compilatio.
Il n'appelle pas leurs API et ne peut pas promettre leur verdict. Il repère
ce sur quoi ils s'appuient tous, ce qui fait que corriger ces points fait
souvent bouger leurs scores aussi.

Adaptations au français : la « voix » compte les marques d'oral (ça, on,
y a, t'as, du coup...) à la place des contractions anglaises ; l'apostrophe
courbe ’ n'est pas comptée comme signe machine parce que le clavier iPhone la
produit tout seul.

Chaque critère renvoie un score HUMAIN de 0 à 100. Plus c'est haut, mieux c'est.

Utilisation
  python3 detect.py draft.txt
  pbpaste | python3 detect.py -
  python3 detect.py draft.txt --json
  python3 detect.py before.txt after.txt      # compare two drafts
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ'’]+")
# Marques d'oral : c'est ce qui sépare un texte dit d'un texte rédigé.
ORAL = re.compile(
    r"\b(?:ça|on|y a|y'a|t'as|t'es|j'sais|chais|bah|ben|bref|genre|du coup|en vrai"
    r"|franchement|perso|trop|grave|carrément|ouais|ok|hyper|truc|trucs|super)\b"
    r"|\bc'est pas\b|\bj'ai pas\b|\bje sais pas\b|\bil faut pas\b"
    r"|\b\w+'(?:s|t|re|ve|ll|d|m)\b", re.IGNORECASE)
PRONOUNS = re.compile(
    r"\b(?:je|moi|mon|ma|mes|me|on|nous|notre|nos|tu|toi|te|ton|ta|tes|vous|votre|vos"
    r"|i|me|my|mine|we|us|our|you|your)\b|\b[jmt]['’]", re.IGNORECASE)
NUMBERS = re.compile(r"\b\d[\d,.]*\s?%?|[$€£]\s?\d|\d\s?€")
PROPER = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-ZÀ-ÖØ-ÞŒÆ][a-zß-öø-ÿœæ]{2,}\b", re.MULTILINE)


def lex_pattern(find):
    body = re.escape(find).replace(r"\ ", r"\s+").replace("'", "['’]")
    head = r"\b" if find[:1].isalnum() else ""
    tail = r"\b" if find[-1:].isalnum() else ""
    return re.compile(head + body + tail, re.IGNORECASE)


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    """Map value onto 0-100 where `human` -> 100 and `machine` -> 0."""
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def words(text):
    return WORD_RE.findall(text)


def check_burstiness(text):
    """Les humains varient beaucoup la longueur des phrases. Les modèles écrivent régulier."""
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) < 4:
        return 50.0, "trop court pour juger"
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    score = scale(cv, human=0.70, machine=0.22)
    return score, f"variation {cv:.2f} sur {len(lens)} phrases (viser 0,55+)"


def check_specificity(text):
    """Chiffres, noms, choses concrètes. Le texte IA est abstrait."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "trop court pour juger"
    per100 = 100 / len(w)
    hits = len(NUMBERS.findall(text)) + len(set(PROPER.findall(text)))
    density = hits * per100
    score = scale(density, human=6.0, machine=0.5)
    return score, f"{hits} éléments concrets, {density:.1f} pour 100 mots (viser 4+)"


def check_slop(text, lex):
    """Densité de vocabulaire tout fait, d'après le lexique."""
    w = words(text)
    if not w:
        return 50.0, "vide"
    hits, found = 0, []
    for entry in lex["words"] + lex["phrases"]:
        pattern = lex_pattern(entry["find"])
        n = len(pattern.findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    score = scale(density, human=0.0, machine=4.0)
    detail = f"{hits} termes tout faits, {density:.1f} pour 100 mots"
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return score, detail


def check_fingerprint(text):
    """Les caractères qu'un clavier de téléphone ne produit pas."""
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = text.count("—")
    curly = sum(text.count(c) for c in "‘“”")          # ’ exclu : l'iPhone le met seul
    guill = sum(text.count(c) for c in "«»")
    ellip = text.count("…")
    nbsp = sum(text.count(c) for c in "\u00a0\u202f\u2009")
    total = invisible * 4 + em * 2 + curly + guill * 0.5 + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    score = scale(per1k, human=0.0, machine=12.0)
    detail = (f"{invisible} invisible(s), {em} tiret(s) cadratin, {curly + guill} guillemet(s) typo, "
              f"{ellip} points de suspension, {nbsp} espace(s) insécable(s)")
    return score, detail


def check_voice(text, lex):
    """Marques d'oral, personnes, et les formes par défaut des modèles."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "trop court pour juger"
    per100 = 100 / len(w)
    contractions = len(ORAL.findall(text)) * per100
    person = len(PRONOUNS.findall(text)) * per100
    tells = 0
    names = []
    for s in lex["structures"]:
        try:
            n = len(re.compile(s["regex"], re.MULTILINE).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    uniform = (len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6)
    score = (scale(contractions, human=3.0, machine=0.0) * 0.35
             + scale(person, human=8.0, machine=1.0) * 0.35
             + clamp(100 - tells * 22) * 0.30)
    if uniform:
        score -= 12
        names.append("puces-uniformes")
    detail = (f"{contractions:.1f} marques d'oral, {person:.1f} pronoms personnels "
              f"pour 100 mots, {tells} tic(s) de structure")
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail


CHECKS = ["RYTHME", "CONCRET", "LEXIQUE IA", "TYPOGRAPHIE", "VOIX"]


def run(text, lex):
    results = {}
    results["RYTHME"] = check_burstiness(text)
    results["CONCRET"] = check_specificity(text)
    results["LEXIQUE IA"] = check_slop(text, lex)
    results["TYPOGRAPHIE"] = check_fingerprint(text)
    results["VOIX"] = check_voice(text, lex)
    scores = [results[c][0] for c in CHECKS]
    # The weakest check drags the verdict: a detector only needs one signal.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = "HUMAIN" if overall >= 70 and min(scores) >= 55 else (
        "À REVOIR" if overall >= 50 else "REPÉRÉ")
    return results, overall, verdict


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, label=None, out=sys.stdout):
    title = "DÉTECTION IA" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 62), file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'SCORE HUMAIN':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    if verdict != "HUMAIN":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Signal le plus faible : {weakest}. Corrige-le en premier.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Note à quel point un brouillon a l'air écrit par une machine.")
    ap.add_argument("input", nargs="?", default="-", help="fichier, ou - pour stdin")
    ap.add_argument("compare", nargs="?", help="second fichier, pour un avant/après")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lexicon", default=LEX)
    args = ap.parse_args()

    lex = json.load(open(args.lexicon, encoding="utf-8"))
    read = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

    targets = [(args.input, read(args.input))]
    if args.compare:
        targets.append((args.compare, read(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict = run(text, lex)
        payload.append({
            "source": name,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "human_score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if args.compare else payload[0], indent=2, ensure_ascii=False))
        return

    for (name, text), p in zip(targets, payload):
        results, overall, verdict = run(text, lex)
        render(results, overall, verdict, label=os.path.basename(name) if args.compare else None)
    if args.compare:
        a, b = payload
        delta = b["human_score"] - a["human_score"]
        print(f"  {a['human_score']:.1f} {a['verdict']}  ->  "
              f"{b['human_score']:.1f} {b['verdict']}   ({delta:+.1f})\n")

    sys.exit(0 if payload[-1]["verdict"] == "HUMAIN" else 1)


if __name__ == "__main__":
    main()
