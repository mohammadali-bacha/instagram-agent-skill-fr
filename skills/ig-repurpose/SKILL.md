---
name: ig-repurpose
description: >-
  Transforme un contenu long (vidéo YouTube, podcast, live, newsletter,
  article de blog ou appel client) en une semaine de reels et de carrousels en
  français. À utiliser quand l'utilisateur dit « recycle ça », « transforme ça
  en reels », « j'ai une vidéo / un podcast / une transcription », « découpe
  ça », ou colle quelque chose de long qu'il veut sur Instagram.
---

# ig-repurpose

Un bon contenu long contient quatre à six posts. La plupart des gens en
extraient un et jettent le reste.

## Ce qu'il faut

Une transcription, un article, une newsletter, un script, un résumé d'appel,
un live. Si l'utilisateur donne une URL et que la session a un outil de
transcription, utilise-le ; sinon, demande-lui de coller le texte. Lis tout
avant d'extraire quoi que ce soit.

Si la source est une vidéo de l'utilisateur, demande aussi le fichier. Un Reel
construit sur ses propres images bat un Reel où il relit ses propres mots.

Si la source est en anglais, adapte, ne traduis pas : les exemples, les
chiffres en dollars et les références culturelles doivent devenir ceux de
l'audience francophone de l'utilisateur, ou être signalés comme tels.

## Extraire, pas résumer

Le résumé d'une vidéo n'est pas un Reel. Personne ne veut le résumé. Parcours
le contenu et sors les éléments qui tiennent seuls :

| extraire | ce que c'est |
| --- | --- |
| **Affirmations** | chaque phrase qui lancerait un débat |
| **Chiffres** | chaque montant, coût, durée, pourcentage |
| **Histoires** | chaque moment avec une personne, une scène et un coût |
| **Mécanismes** | chaque « en fait, ça marche comme ça... » |
| **Erreurs** | chaque aveu de quelque chose qui a raté |
| **Phrases** | chaque phrase déjà citable telle quelle |

Liste ce que tu as trouvé, avec les totaux, avant d'écrire quoi que ce soit. Si
le contenu donne moins de quatre éléments, il est maigre, et quatre posts
pressés dedans seront maigres aussi. Dis-le.

## Puis choisis le format pour chaque extrait

Tout n'est pas un Reel.

- **Affirmation, erreur, histoire** : Reel. Il leur faut une voix et un visage.
- **Mécanisme, liste numérotée** : carrousel. Il faut pouvoir les relire.
- **Phrase citable** : une image de story, pas un post.

## Puis construis la semaine

Chaque extrait devient un post, et chaque post tient complètement seul. Le
spectateur n'a pas vu la source et ne la verra jamais. N'écris jamais « comme
je le disais dans ma dernière vidéo ». Le post est la chose.

Attribue une formule de hook de `ig-reel/hooks.json` à chacun et varie-les.
Cinq posts d'une même source avec la même forme de hook, ça fait usine à
contenu, parce que c'en est une.

Si la source est la vidéo de l'utilisateur, **utilise les vraies images**. Le
passage où il a dit la chose, avec sa vraie réaction, bat un nouvel
enregistrement à chaque fois. Coupe sur la phrase, pas sur la respiration.

Ordonne la semaine pour que l'affirmation la plus forte passe en premier,
l'histoire au milieu de la semaine, et le mécanisme en dernier, quand ceux qui
ont aimé les précédents l'attendent.

## Résultat

```
SOURCE : « Pourquoi on a arrêté les appels découverte » (podcast de 42 min, 8 900 mots)

TROUVÉ  5 affirmations, 9 chiffres, 3 histoires, 4 mécanismes, 2 erreurs, 7 phrases citables

SEMAINE
MAR  REEL       #2  L'ordre négatif             Arrête les appels découverte
                                                prends l'extrait à 14:20, il rit à la fin
MER  CARROUSEL  légende rôle B                  Le formulaire de 4 questions qui a remplacé l'appel
VEN  REEL       #21 Démarrage en pleine phrase  « ...et il a demandé un remboursement neuf jours après »
DIM  REEL       #5  Le temps compressé          Six heures par semaine récupérées, un lien supprimé

Dis « écris mardi » et je le rédige.
```

Puis rédige à la demande, un à la fois, chacun via `/ig-reel` et `/ig-human`.
Ne balance pas quatre scripts finis d'un coup. Ils sonneront tous pareil et
l'utilisateur n'en tournera aucun.
