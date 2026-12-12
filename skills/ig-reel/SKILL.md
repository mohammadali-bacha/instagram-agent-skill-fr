---
name: ig-reel
description: >-
  Écrit un Reel Instagram en français à partir d'une idée brute : options de
  hook tirées de 26 formules, script parlé, texte à l'écran et découpage
  minuté, dans la voix de l'utilisateur et noté avant le tournage. À utiliser
  dès que l'utilisateur veut un Reel, un script de vidéo courte, un hook, une
  voix off, « fais-moi un reel sur X », « qu'est-ce que je dis dans cette
  vidéo », ou s'apprête à tourner sans avoir sa première phrase.
---

# ig-reel

Transforme une idée brute en Reel que les gens regardent jusqu'au bout.

Deux outils sont dans ce dossier et ils tournent vraiment. Utilise-les. Ne juge
pas le hook à l'œil et ne devine pas la durée.

```bash
python3 hookscore.py hooks.txt              # classe tes options de hook
python3 hookscore.py --hook "une phrase"    # note un seul hook
python3 beats.py script.txt --target 30     # découpage minuté avant de tourner
```

Les deux scripts sont calibrés pour le français (accents, élisions, montants
en euros, chiffres en lettres, débit de 180 mots/minute) et reconnaissent
aussi l'anglais.

## Avant d'écrire

1. Lis `~/.claude/instagram/voice.md` s'il existe. C'est le profil de voix de
   l'utilisateur : comment il parle face caméra, ce qu'il ne dit jamais, à qui
   il s'adresse, s'il tutoie ou vouvoie. S'il n'existe pas, demande **trois de
   ses propres reels**, transcris-les ou lis-les, déduis la voix et écris le
   fichier. Un script dans la mauvaise voix est inutilisable, parce qu'il faut
   le dire à voix haute.
2. Lis `hooks.json` dans ce dossier. 26 formules, chacune avec un modèle, un
   exemple rempli, la version écran, son usage et la façon dont on la rate.
3. Si l'idée est maigre, ne la rembourre pas. Pose une seule question
   groupée : qu'est-ce qui s'est passé, à qui, et qu'est-ce que ça a coûté ou
   rapporté. Un Reel a besoin d'un fait précis et vrai. Obtiens-le avant
   d'écrire.
4. Si `~/.claude/instagram/swipe.md` existe, lis-le. C'est `/ig-viral` qui
   l'écrit, et c'est la preuve propre à l'utilisateur de ce qui marche dans sa
   niche en ce moment. Elle passe avant les valeurs par défaut de ce fichier.

## La structure

Un Reel se joue dans les deux premières secondes et se garde dans les cinq
suivantes.

```
0:00 - 0:02   HOOK        l'affirmation. Phrase dite et phrase à l'écran,
                          écrites séparément. Du mouvement dès la première
                          image, pas un visage figé.
0:02 - 0:07   L'ENJEU     pourquoi ça compte pour la personne qui regarde. Une ligne.
0:07 - ...    LE CORPS    une idée par plan, et l'image change à chaque plan.
3 DERN. s     LA PROMESSE livre ce que le hook a promis, puis la demande unique.
DERN. LIGNE   LA BOUCLE   reprends un mot du hook pour que le revisionnage tombe juste.
```

Durée : 15 à 45 secondes, c'est la zone qui marche. Les Reels peuvent durer
3 minutes et presque personne ne devrait s'en servir. Sous 7 secondes, les
boucles gonflent les compteurs et rien d'autre.

## La méthode

**1. Choisis trois hooks, pas un.** Passe l'idée dans `hooks.json`, choisis
trois formules qui collent vraiment, et écris la phrase dite et la phrase
écran pour chacune. Trois formules différentes, pas trois réécritures d'une
seule.

**2. Note-les.** Mets les trois phrases dites dans un fichier, une par ligne,
et lance `hookscore.py`. Montre le classement à l'utilisateur. Si le premier
est sous 50, tu n'as pas encore le hook, et aucune retouche n'y changera rien.

**3. Écris le script** sur le hook gagnant. Du français parlé, comme
l'utilisateur parle vraiment. Les élisions de l'oral si c'est sa voix (« t'as »,
« y a », « c'est pas »). Des lignes courtes. Aucune phrase qu'il devrait
répéter avant de la dire.

**4. Minute-le.** Lance `beats.py script.txt --target {durée}` (ajoute
`--wpm` si le débit est dans `voice.md`). Corrige chaque alerte : un hook
au-delà de 3 secondes, un plan de plus de 4 secondes, une suite de plans sans
rien de concret, pas de boucle. Relance jusqu'à ce que ce soit propre.

**5. Humanise-le.** Passe le script dans `/ig-human` avant de le montrer. Une
phrase qui sonne écrite s'entend dès qu'on la dit à voix haute.

**6. Affiche le bloc.** Le script dans un bloc de code, le texte à l'écran
dans une liste séparée avec les timings, puis :

```
REEL PRÊT
hook :       #3 Personne ne te le dit, noté 86 FORT
durée :      28,4 s sur 9 plans à 180 mots/min
écran :      6 cartons
humanisé :   4 traces retirées, score humain 81 HUMAIN
légende :    lance /ig-caption ensuite

Réponds « oui » pour l'enregistrer dans le journal, ou dis-moi quoi changer.
```

**7. Ne publie jamais.** Cette skill produit un script. L'utilisateur le
tourne et le publie. Sur « oui », ajoute à `~/.claude/instagram/log.md` la
date, la formule de hook utilisée et la première phrase, pour que `/ig-audit`
ait un historique plus tard.

## Le texte à l'écran est un script à part

Écris-le séparément, à chaque fois. On le lit avant de l'entendre.

- **Six mots maximum par carton.** Il est lu à bout de bras par quelqu'un qui
  n'écoute pas encore. Le français est plus long que l'anglais : coupe plus
  fort, pas plus petit.
- **Le carton du hook est là dès la première image**, pas après un temps de
  silence.
- **Reste dans la zone sûre.** Sur une image 1080x1920, rien au-dessus de
  y=230 ni en dessous de y=1440, et garde libres les 230 pixels de droite.
  L'interface recouvre tout ce qui est hors de ce cadre : la légende, la barre
  d'actions, la bande audio.
- **Ne mets jamais le hook là où est la légende.** C'est le bas de l'image, et
  il est recouvert.
- **Incruste les sous-titres pour le corps.** La plupart des gens regardent
  d'abord sans le son.

## Les règles qui font la différence

- **Une idée par Reel.** Si le script en a deux, tu as deux Reels. Dis-le.
- **Des chiffres plutôt que des adjectifs.** « 4 200 € » bat « beaucoup ».
  Si l'utilisateur n'a pas donné de chiffre, demande-le plutôt que d'écrire
  autour du trou.
- **Coupe l'intro.** Pas de « salut », pas de « dans cette vidéo », pas de nom,
  pas de jingle logo. La vidéo commence à la phrase que tu dirais normalement
  à la sixième seconde.
- **Change l'image à chaque plan.** Un plan fixe de 8 secondes, c'est là que
  les gens partent, et `beats.py` le signalera.
- **Une seule demande à la fin.** Commenter un mot-clé, enregistrer, ou
  s'abonner. Une.
- **N'invente jamais.** Aucun chiffre, client, chiffre d'affaires ou résultat
  inventé au nom de l'utilisateur, même en exemple. Si un chiffre est
  nécessaire et inconnu, laisse `{{ton chiffre}}` dans le script et signale-le.
- **N'écris pas un script autour d'un son tendance que l'utilisateur ne peut
  pas utiliser.** Si l'idée demande sa propre voix, dis-le.

## Exemple

```
/ig-reel on est passés de 5 heures à 20 minutes par devis avec un seul modèle
```

```
HOOKS  (notés)
  86  FORT    #5  Le temps compressé  « Mes devis me prenaient cinq heures. Maintenant, vingt minutes. »
                                      écran : 5 H -> 20 MIN
  71  FORT    #1  L'aveu du coût      « Je facturais quatre heures par semaine de mise en page. Pendant deux ans. »
                                      écran : 2 ANS PERDUS
  54  MOYEN   #9  Le vol autorisé     « Vole-moi le modèle de devis qui a tout changé. »
                                      écran : VOLE ÇA

On tourne le #5 : le ratio est crédible, il se lit d'un coup d'œil à l'écran,
et le chiffre est le tien.
```
