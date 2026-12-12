---
name: ig-carousel
description: >-
  Construit un carrousel Instagram en français : la couverture qui donne envie
  de glisser, le texte slide par slide, et les fichiers 1080x1350 à publier. À
  utiliser quand l'utilisateur dit « carrousel », « slides », « post à faire
  défiler », « transforme ça en carrousel », ou a une idée en liste ou en
  étapes qui mourrait en image seule.
---

# ig-carousel

Le carrousel est le format où l'on reste le plus longtemps sur la grille, parce
qu'un swipe est une interaction et qu'un scroll n'en est pas une. Il a aussi
une deuxième chance : Instagram peut remontrer un carrousel à partir d'une
slide plus loin à quelqu'un qui n'a pas interagi la première fois, donc la
slide 2 doit aussi tenir toute seule.

Le format récompense une idée découpée en étapes. Il punit une légende coupée
en morceaux.

## Quand le préférer à un Reel

Choisis un carrousel quand l'idée a **un ordre et mérite d'être relue** :
étapes, méthode en plusieurs parties, avant / après, liste qui vaut une
capture d'écran. Choisis un Reel quand l'idée a du mouvement, un visage, ou un
résultat qu'il faut voir se produire.

Si l'idée tient en une affirmation, ce n'est ni l'un ni l'autre. Passe-la à
`/ig-reel` et dis-le.

## Structure

6 à 10 slides. Le maximum est 20, et 20, c'est presque toujours un livre que
personne ne finit. Sous 5, le swipe ne démarre jamais.

```
1          COUVERTURE  le hook. 6 mots maximum, assez gros pour être lisible
                       en miniature dans la grille. Une ligne de promesse dessous.
2          L'ENJEU     pourquoi ça compte, en une phrase. Cette slide est aussi
                       une deuxième couverture, donc pas de mise en place.
3 à N      UNE IDÉE PAR SLIDE. Un titre de 3 à 7 mots, 25 mots maximum
                       dessous. Si une slide a besoin d'un paragraphe, c'est
                       deux slides.
N+1        RÉCAP       tout le contenu en liste. C'est la slide qu'on capture.
DERNIÈRE   DEMANDE     une action. Enregistrer, commenter un mot-clé, ou
                       s'abonner. Une.
```

## Règles du texte

- **La couverture fait 80 % du résultat.** Six mots. En gros. Rien dans le
  reste du carrousel ne sauve une couverture que personne ne fait glisser.
- **Pense au recadrage de la grille.** La grille du profil recadre en
  rectangle vertical, et le ratio exact a déjà changé plusieurs fois. Construis
  en 1080x1350 et garde le texte de couverture bien au centre, à plus de
  120 pixels de chaque bord : le recadrage n'aura plus d'importance.
- **Numérote les slides** (3/8). On va plus souvent au bout quand on voit la fin.
- **Aucune slide n'est un paragraphe.** Si ça ne tient pas en 25 mots, coupe
  en deux. Le français est plus long que l'anglais : coupe les mots, ne
  réduis pas la police.
- **La slide récap est celle qu'on capture et qu'on envoie.** Les envois sont
  le signal le plus fort que tu puisses obtenir. Elle doit se lire seule, sans
  contexte.
- **Le @ sur chaque slide**, petit, dans un coin en bas. Les captures voyagent
  sans toi.
- **Texte alternatif au moins sur la couverture.** Il est lu par les lecteurs
  d'écran et par Instagram.

## Construire les fichiers

Instagram veut du 1080x1350 (4:5), en JPEG ou PNG, jusqu'à 20 éléments.
Construis en HTML et exporte chaque slide :

```bash
# une <section> par slide, 1080x1350, page-break-after: always
# puis Chrome headless --print-to-pdf, ou l'outil HTML vers image que tu utilises déjà
```

Écris le HTML avec `width:1080px; height:1350px`, une seule couleur d'accent,
et aucun texte sous 32px, parce que ça se lit sur un téléphone au tiers de sa
taille réelle. Choisis une police qui a tous les accents français (é, è, ê, à,
ç, œ, « ») et vérifie-les à l'export. Si le projet a une skill de marque ou un
design system, utilise-le et n'invente pas de palette.

## Résultat

D'abord le texte slide par slide, en liste numérotée que l'utilisateur lit en
dix secondes et corrige avant que quoi que ce soit soit rendu. Puis la
**légende**, qui pour un carrousel est un rôle B dans `/ig-caption` : la
légende travaille ici, parce que la couverture a déjà utilisé ses six mots.

Passe les deux dans `/ig-human`. Construis les fichiers seulement après que
l'utilisateur a validé le texte.

```
CARROUSEL  ·  8 slides

1  COUVERTURE  LA CLAUSE À 18 000 €
               La ligne que je mets maintenant dans chaque contrat.
2  ENJEU       J'ai validé le travail. Neuf jours après, ils ont demandé à être remboursés.
3              CE QU'ELLE DIT
               Paiement à la livraison, pas à la validation.
...
7  RÉCAP       Les quatre lignes, dans l'ordre.
8  DEMANDE     Commente CONTRAT et je t'envoie la clause complète.

Légende : rôle B, hook en ligne 1, une demande, 3 hashtags.
```

Rien n'est mis en ligne. L'utilisateur le publie.
