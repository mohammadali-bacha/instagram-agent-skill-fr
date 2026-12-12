---
name: ig-human
description: >-
  Retire l'empreinte « machine » de n'importe quel brouillon en français :
  tirets cadratins, mots typiques de l'IA, caractères invisibles, puis le note
  avec cinq critères de détection avant publication. À utiliser dès qu'un
  texte doit sonner humain, quand l'utilisateur dit « humanise », « ça fait
  IA ? », « enlève les tirets », « ça sonne ChatGPT », ou avant de montrer à
  l'utilisateur une légende, un script, un commentaire, une réponse ou un DM.
---

# ig-human

Deux outils sont dans ce dossier et ils tournent vraiment. Utilise-les. Ne
juge pas à l'œil.

```bash
python3 humanize.py brouillon.txt --report       # nettoie, montre ce qui a changé
python3 detect.py brouillon.txt                   # note sur cinq critères
python3 detect.py avant.txt apres.txt             # prouve l'écart
```

Les deux lisent `slop.json`, version française : environ 260 mots et
expressions typiques du français « écrit par une IA » avec leurs remplacements
simples (formes masculines, féminines et plurielles listées à part pour que
l'accord reste juste), 18 familles de caractères invisibles, 13 substitutions
typographiques et 16 tics de structure. Le dernier bloc de chaque liste est
propre à Instagram. Le fichier est fait pour être modifié : si l'utilisateur a
un mot qu'il emploie vraiment et que le lexique retire, enlève-le du fichier.

## Pourquoi ça compte plus sur Instagram qu'il n'y paraît

Les légendes sont courtes et les scripts sont dits à voix haute. Une phrase qui
sonne écrite pèse plus lourd dans une légende de 600 caractères que dans un
article, et une voix off que personne ne pourrait dire naturellement s'entend
dès la première prise. Le vrai signal, ce n'est pas un détecteur qui repère le
post. C'est quelqu'un qui fait défiler parce que ça sonne comme une marque, ou
un créateur qui bute sur son propre script.

Le français écrit par une IA a ses propres tics, différents de l'anglais :
« véritable levier », « il est crucial de », « dans un monde où », « en
constante évolution », « en somme », « plonger dans », et les anglicismes
traduits mot à mot (« à la fin de la journée », « game changer »). Le lexique
les vise en priorité.

## Ce qui est corrigé automatiquement

**1. Les caractères invisibles.** Espaces de largeur nulle, liants, traits
d'union conditionnels, BOM, caractères « tag » Unicode, séparateurs
invisibles, espaces insécables et fines. Un clavier de téléphone ne les
produit pas. Ils survivent au copier-coller, sont invisibles dans tous les
éditeurs, et sont la trace la plus mécanique d'un texte généré.
`humanize.py` les supprime tous.

**2. La typographie.** Tiret cadratin vers virgule, demi-cadratin vers trait
d'union, guillemets « » et courbes vers droits, points de suspension vers trois
points, puce vers tiret. Le tiret cadratin est celui qui compte. Les espaces
devant `; : ! ?` sont gardées : c'est la typographie française, pas une trace
de machine.

**3. Le lexique IA.** « tirer parti de », « crucial », « véritable »,
« incontournable », « en outre », « il est important de noter que », « dans un
monde où », plus le bloc Instagram : « arrête de scroller », « dans cette
vidéo je vais te montrer », « abonne-toi pour plus », « identifie quelqu'un
qui », « l'algorithme adore ». Chacun est remplacé par un mot simple ou
supprimé, en gardant les majuscules et sans toucher aux liens.

Relis toujours le texte nettoyé : un remplacement automatique peut casser une
phrase (« un témoignage de client » est légitime, « au cœur de » peut l'être
aussi). Si c'est le cas, corrige la phrase à la main plutôt que de garder le
mot d'origine.

## Ce qui n'est PAS corrigé automatiquement

Les tics de structure sont **signalés, pas réécrits**, parce que changer la
forme d'une phrase demande du jugement :

- « Ce n'est pas juste X, c'est Y » et « non seulement X, mais aussi Y »
- « Il ne s'agit pas de X. Il s'agit de Y. »
- Les triades en trois temps
- Les lignes-questions de mise en scène : « Le résultat ? »
- Le préambule vidéo : « dans cette vidéo je vais te montrer »
- Les listes à puces en emoji
- Trois mots ou plus en majuscules d'affilée
- Les murs de hashtags
- Les appâts réflexes : « abonne-toi pour plus », « identifie quelqu'un qui »,
  « double-tape si », « qu'en pensez-vous ? »

Cette liste, c'est ton travail. Réécris chaque ligne signalée à la main, en
gardant le sens, puis relance `detect.py`. C'est ce qui fait passer le score
de À REVOIR à HUMAIN, et c'est ce qu'un script ne peut pas faire.

## Les cinq critères

`detect.py` note cinq signaux de 0 à 100, plus c'est haut, plus c'est humain :

| critère | ce qu'il mesure | ce qui fait machine |
| --- | --- | --- |
| RYTHME | variation de longueur des phrases | toutes les phrases de la même longueur |
| CONCRET | chiffres, noms, éléments concrets pour 100 mots | noms abstraits, aucun chiffre |
| LEXIQUE IA | occurrences du lexique pour 100 mots | vocabulaire tout fait |
| TYPOGRAPHIE | invisibles, tirets cadratins, guillemets typo pour 1 000 caractères | typographie parfaite |
| VOIX | marques d'oral (ça, on, y a, t'as, du coup...), pronoms, tics de structure | aucune marque d'oral, révélations mises en scène |

En français, il n'y a pas de contractions comme en anglais : le critère VOIX
compte donc les marques d'oral. L'apostrophe courbe ’ n'est pas comptée comme
trace machine, parce que le clavier iPhone la met tout seul.

Le verdict pondère la moyenne à 60 % et le **critère le plus faible** à 40 %,
parce qu'un seul signal suffit. HUMAIN demande 70+ au global et aucun critère
sous 55.

## Dis-le honnêtement

Ce sont cinq heuristiques locales calquées sur les signaux que les détecteurs
publics utilisent. Elles tournent entièrement sur la machine de l'utilisateur
et rien n'est envoyé. Ce ne sont **pas** GPTZero, Originality, Copyleaks,
Winston ou Compilatio : elles n'appellent pas leurs API et ne peuvent pas
promettre leur verdict. Corriger ce qu'elles mesurent fait souvent bouger ces
scores, parce qu'elles mesurent la même chose au fond. C'est tout ce qu'on
peut affirmer. N'affirme rien de plus à la place de l'utilisateur, et ne lui
dis jamais que son texte est indétectable.

La version française du lexique n'a pas été calibrée sur un corpus mesuré
comme la version anglaise d'origine : c'est un filtre solide, pas un
instrument de mesure.

## Ordre des opérations

1. `humanize.py brouillon.txt -o propre.txt --report`
2. Lis les tics de structure signalés. Réécris ces lignes toi-même.
3. `detect.py brouillon.txt propre.txt` pour montrer l'avant / après.
4. Si le verdict n'est pas HUMAIN, corrige le critère le plus faible indiqué et
   recommence. Deux tours, c'est normal. Cinq, c'est que le brouillon a été
   écrit à la formule, et la solution est un autre brouillon, pas plus de
   passes.
5. Montre à l'utilisateur le texte nettoyé et le score. Jamais le score seul.
