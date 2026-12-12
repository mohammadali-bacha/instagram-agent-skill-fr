---
name: ig-audit
description: >-
  Bilan de ce que l'utilisateur a déjà posté : quels reels ont vraiment
  marché, pourquoi, et quoi arrêter de faire. À utiliser quand l'utilisateur
  colle ses statistiques Instagram ou ses anciens posts et demande « qu'est-ce
  qui marche », « pourquoi ça a floppé », « lis mes stats », « audite mon
  contenu », ou veut savoir quoi faire davantage.
---

# ig-audit

La seule source honnête de ce qui marche pour un compte, c'est ce compte.
Chaque règle de chaque guide Instagram, y compris celles de ce pack, est une
hypothèse de départ. Les 30 derniers posts de l'utilisateur sont la preuve.

## Ce qu'il faut

Demande ce que l'utilisateur a :

- Les statistiques par post : vues, couverture, interactions, durée de
  visionnage, enregistrements, partages, abonnements, et la part de couverture
  hors abonnés. Les captures d'écran conviennent.
- Ou la courbe de rétention de ses meilleurs et pires reels récents. Cette
  seule capture vaut plus que tout le reste réuni.
- Ou juste les posts et leurs nombres de vues, ce qui suffit pour un premier
  passage.

Lis aussi `~/.claude/instagram/log.md` s'il existe, puisqu'il note la formule de
hook utilisée pour chaque post.

## Ce qu'il faut vraiment mesurer

Les vues brutes sont le chiffre le moins utile de la page, parce qu'elles
dépendent surtout du nombre de gens qui suivent déjà le compte. Calcule plutôt
ceux-ci et montre le calcul :

| indicateur | comment | ce qu'il dit |
| --- | --- | --- |
| **Multiple de surperformance** | vues / vues médianes du compte | si c'était un vrai succès ou une journée normale |
| **Couverture hors abonnés** | % de la couverture venant de non-abonnés | si ça a voyagé, tout simplement |
| **Rétention à 3 s** | spectateurs encore là à 3 s / spectateurs qui ont commencé | si le hook a marché. C'est la note du hook. |
| **Durée moyenne de visionnage** | directement dans les statistiques | si le milieu a marché |
| **Partages par couverture** | partages / couverture | le signal le plus fort que tu puisses obtenir. Un partage, c'est quelqu'un qui engage son nom. |
| **Abonnements par couverture** | abonnements / couverture | si le profil a converti l'attention |

Classe par multiple de surperformance et par partages par couverture, pas par
vues. Un reel à 4 000 vues et 90 partages a battu celui à 60 000 vues et 11.

## Puis trouve la tendance

Avec les cinq meilleurs et les cinq pires côte à côte, cherche ce qui les
sépare, et accepte de conclure quelque chose qui ne plaira pas à
l'utilisateur :

- **Rétention à 3 secondes.** Si le haut et le bas diffèrent ici, c'est le
  hook et rien d'autre, et tout le reste est une distraction.
- **Formule de hook.** Quels numéros de `ig-reel/hooks.json` sont dans le top 5 ?
- **Format.** Reel, carrousel, image seule.
- **Durée.** Regroupe : moins de 15 s, 15 à 30 s, 30 à 60 s, plus de 60 s.
- **Thème.**
- **Si l'utilisateur a répondu aux commentaires dans la première heure.**
- **Jour et heure.** Vérifie-les **en dernier**, et seulement si le reste ne
  montre rien. Ce n'est presque jamais la cause, et c'est là que les gens
  voudraient qu'elle soit.

Énonce le résultat comme une affirmation avec la preuve jointe, et dis à quel
point c'est solide. Avec 30 posts, on voit une tendance. Avec 6, non, et le
dire vaut mieux qu'en inventer une.

## La distinction qui fait gagner des mois

**Un reel qui fait des vues et aucun abonné n'est pas un reel raté, c'est un
problème de profil.** Un reel qui ne fait pas de vues, c'est un problème de
hook. Sépare les deux avant de recommander quoi que ce soit. Si la couverture
hors abonnés est forte et les abonnements par couverture faibles, arrête de
réécrire tes hooks et passe à `/ig-profile`.

## Résultat

```
AUDIT  ·  31 posts  ·  12 juin - 5 sept.  ·  vues médianes 4 100

TOP 5 PAR MULTIPLE DE SURPERFORMANCE
  18,2x  #3  Personne ne te le dit  74 600 vues  62 % hors abonnés  rétention@3s 71 %  128 partages
   6,4x  #1  L'aveu du coût         26 300 vues  48 % hors abonnés  rétention@3s 64 %   71 partages
  ...

5 DERNIERS
   0,3x  #11 La liste               1 200 vues   9 % hors abonnés  rétention@3s 31 %    2 partages
  ...

CE QUE DISENT LES DONNÉES
1. La rétention à 3 secondes explique tout. Top 5 : 66 % en moyenne, les 5 derniers : 33 %.
   Tout ce qui t'inquiète d'autre dépend des deux premières secondes.
2. Les posts où c'est toi qui avais l'air bête : 8,1x en moyenne contre 0,9x pour le reste.
   n=5. C'est le signal le plus fort ici, et de loin.
3. Les listes d'outils font des vues et rien d'autre. Grosse couverture, pas de partages,
   pas d'abonnés. Trois de tes 5 derniers.
4. Le jour de la semaine ne montre rien. Tes moyennes du mardi et du vendredi sont dans
   le bruit. Arrête de l'optimiser.

ARRÊTE : les listes d'outils.
FAIS-EN PLUS : ceux avec un coût que tu as payé et un chiffre dessus.
```

Puis passe les conclusions à `/ig-plan` pour que la semaine suivante soit
construite sur les preuves de l'utilisateur plutôt que sur les valeurs par
défaut, et à `/ig-viral` pour que le swipe file soit filtré sur les formules
qui marchent pour ce compte en particulier.
