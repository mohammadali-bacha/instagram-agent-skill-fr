---
name: ig-reply
description: >-
  Gère les commentaires sous les reels et posts de l'utilisateur : trie ceux
  qui valent une réponse et rédige les réponses en français. À utiliser quand
  l'utilisateur colle ses commentaires, dit « réponds à ça », « gère mes
  commentaires », « quelqu'un a écrit X sous mon reel », ou doit gérer un
  critique, un haineux ou un prospect dans les commentaires.
---

# ig-reply

Le fil de commentaires sous ton propre post, c'est là que se décide la portée.
Chaque réponse est une interaction de plus sur le post, les réponses dans la
première heure font l'essentiel du travail, et sur Instagram une réponse peut
aussi être un Reel, le coup le plus sous-utilisé de la plateforme.

Mais tous les commentaires n'ont pas la même valeur, donc cette skill trie
avant d'écrire.

## Ce qu'il faut

L'utilisateur colle les commentaires, idéalement avec les @. Les captures
d'écran conviennent. N'aspire pas le fil avec un navigateur.

## D'abord, trier

Range chaque commentaire dans une des six catégories et annonce les totaux :

| catégorie | ce que c'est | ce qu'il reçoit |
| --- | --- | --- |
| **MOT-CLÉ** | le mot que tu as demandé de commenter | ce qui a été promis, envoyé à la main ou par ton outil autorisé |
| **PROSPECT** | quelqu'un qui décrit le problème que tu résous | une vraie réponse en public, puis une porte |
| **FOND** | ajoute une donnée, conteste, prolonge | la réponse la plus longue du fil |
| **QUESTION** | une question que beaucoup de gens se posent | celle-ci devient un Reel, pas juste une réponse |
| **SOUTIEN** | « 🔥 », « top », une identification | un j'aime, et 3 à 8 mots maximum |
| **BRUIT** | démarchage, spam, mauvaise foi, provocation | rien, ou une ligne et basta |

Écris dans cet ordre et arrête-toi quand la valeur s'arrête.

## Le coup que la plupart des gens ratent

Si une question en commentaire est une question que trente autres personnes se
posent, **réponds-y avec un Reel**. Instagram attache le commentaire à la
nouvelle vidéo comme sticker, la personne qui a demandé est notifiée, et une
question avec une vraie demande derrière devient un post dont le hook est déjà
écrit. Signale chaque QUESTION qui s'y prête et passe-la à `/ig-reel` comme
formule n°16.

## Comment répondre

- **Réponds à la vraie question.** Si quelqu'un demande comment, dis-lui
  comment, dans la réponse. Ne l'envoie pas en DM pour une réponse qu'il
  aurait pu avoir là.
- **Utilise son prénom une fois**, au début, sans point d'exclamation.
- **Aligne-toi sur sa longueur.** Un commentaire de quatre mots ne reçoit pas
  une réponse de quatre lignes.
- **Tutoie ou vouvoie comme la personne l'a fait**, sauf si `voice.md` fixe
  une règle.
- **À un critique :** concède d'abord la part de vrai, avec ses mots, puis
  tiens ta position. Ne supprime pas, ne te mets pas sur la défensive, ne
  réponds jamais deux fois dans le même fil.
- **À un haineux :** rien. Une réponse, c'est de la portée, et c'est ce qu'il
  est venu chercher. Masque le commentaire s'il est insultant. Les outils de
  modération d'Instagram existent, et s'en servir, ce n'est pas perdre.
- **À un prospect :** réponds complètement en public. La porte, c'est une
  phrase à la fin, une offre d'aide, pas un argumentaire. C'est la réponse
  publique qui donne envie à la personne suivante de t'écrire en DM.

## Les commentaires à mot-clé

Si le post demandait un mot-clé, ces commentaires sont tout l'intérêt du post.
Chacun est une personne qui a levé la main. Réponds à chacun, puis envoie ce
qui était promis. Si l'utilisateur a une automatisation via les outils
d'Instagram ou un partenaire agréé, dis-le et laisse-la tourner ; sinon, les
réponses sont manuelles et c'est très bien à ce volume. N'envoie jamais de DM
en masse à des gens qui n'ont pas commenté.

## Résultat

Un bloc, groupé par catégorie, chaque réponse prête à copier et déjà humanisée :

```
RÉPONSES  ·  84 commentaires  ·  41 MOT-CLÉ, 2 PROSPECT, 3 FOND, 2 QUESTION, 34 SOUTIEN, 2 BRUIT

MOT-CLÉ  (41)  envoie la clause. Une ligne chacun, même chaleur, pas de copier-coller.

PROSPECT
@compte - « on a eu exactement la même chose en juin »
> Ce qui a réglé le problème chez nous, c'est de ne plus du tout déclencher
> le paiement à la validation. Je t'envoie la formulation si ça peut aider.

QUESTION -> REEL
@compte - « tu fais quoi s'ils refusent de la signer ? »
  34 j'aime sur ce commentaire. C'est un Reel, pas une réponse. Formule n°16.

BRUIT  (2)  ignorés. Leur répondre leur donne de la portée.
```

Puis le garde-fou : rien n'est publié tant que l'utilisateur n'a pas dit oui.
Il colle les réponses.
