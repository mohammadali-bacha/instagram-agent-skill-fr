---
name: ig-viral
description: >-
  Va chercher les reels qui marchent vraiment en ce moment dans la niche de
  l'utilisateur, les classe selon à quel point chacun a battu son propre
  compte, nomme la formule de hook utilisée et en fait un swipe file prêt à
  tourner. À utiliser quand l'utilisateur dit « trouve des vidéos virales »,
  « qu'est-ce qui marche en ce moment », « qu'est-ce que les gens postent dans
  ma niche », « décortique ce compte », « fais-moi un swipe file », « pourquoi
  ce reel cartonne », ou demande quoi faire ensuite sans avoir de preuve pour
  répondre.
---

# ig-viral

La skill de recherche. Toutes les autres skills du pack écrivent ; celle-ci va
regarder. Lance-la une fois par mois, pas tous les jours. Une formule tient une
saison.

Un outil est dans ce dossier et il tourne :

```bash
python3 swipe.py collecte.tsv --out ~/.claude/instagram/swipe.md
```

## L'idée qui rend tout ça utile

**Les vues brutes ne prouvent rien.** Un compte à deux millions d'abonnés qui
fait 400 000 vues a eu un mardi calme. Un compte à quatre mille abonnés qui
fait 400 000 vues a trouvé quelque chose, et ce quelque chose se reproduit.

Donc tout ici est classé sur le **multiple de surperformance** : les vues
divisées par la médiane récente du compte. Au-dessus de 3x, c'est un signal.
Sous 1,5x, c'est une journée normale pour ce compte et ça ne t'apprend rien,
même si le chiffre a l'air énorme.

Collecte des comptes **à environ 10x maximum de la taille de l'utilisateur**.
Une formule qui marche à 2 M d'abonnés marche souvent parce que le compte a
2 M d'abonnés.

## Étape 1 : choisir les comptes

Demande 6 à 12 comptes à l'utilisateur, ou propose-les et fais-les valider :

- **4 directs** : même niche, même offre, un peu en avance.
- **4 voisins** : autre niche, même audience. C'est là qu'on emprunte des
  formats avant que quiconque dans la niche ne les ait.
- **2 à 4 très gros** : comptes bien plus grands, pour le format seulement,
  jamais pour le rythme de publication ou le ton.

Pour une niche francophone, mélange des comptes français, belges, suisses et
québécois : le marché est plus petit qu'en anglais, et les formats anglophones
qui marchent arrivent souvent en France avec quelques mois de retard. Un format
qui cartonne en anglais et que personne n'a encore fait en français, c'est une
opportunité ; dis-le à l'utilisateur.

Demande-lui aussi d'ouvrir ses propres **Enregistrements**. C'est le corpus le
plus rapide et le plus pertinent qui existe, et il est déjà filtré par ses
goûts.

## Étape 2 : aller regarder

Utilise l'outil de navigation que cette session a vraiment : un navigateur
intégré, une extension connectée au Chrome de l'utilisateur, ou un outil de
contrôle de l'ordinateur. Il n'y a pas d'API pour ça et il n'en faut pas : le
volume est assez petit pour être lu.

**Règles non négociables :**

- **Ne te connecte jamais à Instagram à la place de l'utilisateur et ne
  demande jamais de mot de passe.** Si une page demande une connexion, c'est
  l'utilisateur qui est déjà connecté. Pilote son navigateur en sa présence,
  ou demande-lui de coller les infos.
- **C'est de la lecture, pas du scraping.** Dix comptes, une douzaine de reels
  chacun, à vitesse humaine. La collecte automatisée en volume viole les
  conditions d'utilisation d'Instagram et fait bloquer les comptes. Ne
  construis pas de robot, n'utilise pas de service de scraping, et ne fais pas
  tourner ça en arrière-plan.
- **Copie la formule, jamais la vidéo.** La forme du hook, la structure, la
  durée, le rythme des coupes. Pas leur script, pas leur voix, pas leur
  montage. Attribue chaque ligne du swipe file au compte d'où elle vient.

**Ce qu'il faut noter pour chaque reel**, avec les mots du créateur :

| champ | notes |
| --- | --- |
| compte | le @ |
| abonnes | depuis le profil |
| mediane | regarde les 12 derniers reels et prends le nombre de vues du milieu |
| vues | ce reel |
| hook | la première phrase, dite ou à l'écran, mot pour mot, fautes comprises |
| écran | le premier carton de texte, s'il est différent |
| durée | en secondes |
| cta | ce qu'ils demandent à la fin |

La médiane est la plus importante. Sans elle, on revient à classer par nombre
d'abonnés, et c'est exactement ce que cette skill existe pour éviter.

**Quand Instagram n'en montre pas assez :** la même grammaire de hook tourne
sur YouTube Shorts, où les vues et les transcriptions sont publiques et sans
connexion. C'est un second corpus légitime, et le hook parlé y est plus facile
à récupérer :

```bash
# vues des shorts d'une chaîne
python3 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@CHAINE/shorts" > chaine.json

# la première phrase dite d'un short, depuis ses sous-titres auto
python3 -m yt_dlp --skip-download --write-auto-subs --sub-langs "fr.*" \
  --sub-format json3 -o hook "https://www.youtube.com/watch?v=ID_VIDEO"
```

Prends tous les mots des sous-titres avec un horodatage sous 3,0 secondes.
C'est le hook tel qu'il est dit, pas tel qu'il est écrit. Pour une chaîne
anglophone, remplace `fr.*` par `en.*`.

## Étape 3 : classer

Remplis un fichier séparé par des tabulations, avec une ligne d'en-tête
(colonnes en français ou en anglais), et lance le script :

```
compte	abonnes	mediane	vues	hook
@quelquun	48000	11000	412000	personne te dit que tes 30 premiers reels sont censés floper
```

```bash
python3 swipe.py collecte.tsv --out ~/.claude/instagram/swipe.md
```

Il calcule le multiple de surperformance, nomme la formule de hook avec les
mêmes 26 formules que `/ig-reel` (reconnues en français et en anglais), note
chaque hook avec `hookscore.py`, et affiche ce qui sépare le tiers du haut du
tiers du bas.

## Étape 4 : dire ce que ça signifie, prudemment

Rapporte trois choses, pas plus :

1. **Les formules surreprésentées** dans le tiers du haut, avec les comptes.
   Deux formules qui apparaissent quatre fois chacune sur six comptes, c'est
   un résultat. Une qui apparaît deux fois, non.
2. **Ce que le tiers du haut a en commun dans sa structure** et que le tiers
   du bas n'a pas : longueur du hook, résultat visuel ou non, première image
   en mouvement ou non, place de la demande.
3. **Les lignes non classées.** Chaque hook que le script n'a pas su nommer
   est soit du bruit, soit une formule qui n'est pas encore dans `hooks.json`.
   Lis-les à la main. C'est la colonne la plus précieuse du résultat, et c'est
   pour ça que le script en affiche le nombre.

Puis donne la taille de l'échantillon et le niveau de confiance en mots
simples. Quarante reels sur six comptes appuient une affirmation. Douze, non,
et le dire, c'est la différence entre de la recherche et un horoscope.

## Étape 5 : en faire quelque chose à tourner

Pour les trois meilleures formules, écris **la version de l'utilisateur** : sa
propre histoire, son propre chiffre, dans la forme qui marche. Passe chacune à
`/ig-reel` avec le numéro de formule déjà choisi.

Ne rends jamais « fais un reel comme celui-là ». Rends une phrase de hook qu'il
pourrait dire demain.

## Résultat

```
SWIPE  ·  38 reels  ·  7 comptes  ·  référence : médiane du compte

SURPERFORMANCES (au-dessus de 3x)
  38,4x  hook 86  #3  Personne ne te le dit   @compte_a   412 000  (médiane 10 700)
  11,2x  hook 79  #9  Le vol autorisé         @compte_c   180 000  (médiane 16 100)
  ...

CE QUI EST SURREPRÉSENTÉ
  #3 Personne ne te le dit   x5 dans le tiers du haut, 0 en bas
  #2 L'ordre négatif         x4
  longueur médiane du hook   9 mots en haut, 21 en bas

NON CLASSÉS (6)
  Deux d'entre eux ont la même forme et elle n'est pas dans hooks.json : un
  hook qui commence par lire à voix haute le commentaire de quelqu'un.
  À ajouter.

TA VERSION
  #3  « Personne te dit que tes 20 premiers devis sont censés être refusés. »
  ...
```

Écris le swipe file dans `~/.claude/instagram/swipe.md`. `/ig-reel` et
`/ig-plan` le lisent tous les deux, c'est tout l'intérêt : après un premier
passage, le reste du pack travaille sur les preuves de l'utilisateur au lieu
des valeurs par défaut.

Cette skill ne publie, ne suit, n'aime et n'envoie rien. Elle lit.
