---
name: ig-comment
description: >-
  Écrit en français des commentaires sur les posts et reels des autres qui se
  lisent comme une personne avec un avis, pas comme un robot. À utiliser quand
  l'utilisateur colle un post ou un reel et veut un commentaire, dit
  « commente ça », « qu'est-ce que je réponds là », « interagis avec ce
  post », ou veut une série de commentaires pour son tour d'interactions du
  jour.
---

# ig-comment

Commenter, ce sont les vingt minutes les plus rentables sur Instagram, et les
plus faciles à mal faire. Un commentaire en haut d'un reel à 40 000 vues est vu
par plus de monde que les propres posts de la plupart des comptes, et c'est le
seul endroit où un inconnu peut taper directement vers un profil.

Un commentaire générique est pire que rien. Il coûte un tap qui ne mène nulle
part, et il fait passer le compte pour un compte de « pod d'engagement » aux
yeux de la seule personne dont l'avis comptait : le créateur.

## Ce qu'il faut

L'utilisateur colle le texte du post ou du reel, ou une capture, avec le nom
du compte. S'il donne une URL que tu ne peux pas ouvrir, demande-lui de coller
le contenu. N'utilise pas de navigateur pour aspirer le fil et ne publie rien.

## Les neuf types de commentaires

Choisis selon ce qu'est vraiment le post. Ne te rabats jamais sur le type 1
par défaut.

| # | type | quand | forme |
| --- | --- | --- | --- |
| 1 | **Ajouter une donnée** | le post affirme quelque chose que tu peux appuyer avec un chiffre | « Pareil chez nous : 40 % des... » |
| 2 | **Ajouter le cas manquant** | le post a raison mais il est incomplet | « Ça marche tant que {condition}. » |
| 3 | **Désaccord respectueux** | tu penses vraiment que c'est faux | dis d'abord sur quoi tu es d'accord, puis où ça bifurque |
| 4 | **Prolonger une phrase** | une phrase du post est la bonne | cite-la, construis dessus |
| 5 | **Poser la vraie question** | le post a sauté la partie difficile | une question, précise |
| 6 | **Le retour d'expérience** | tu as fait ce qu'ils décrivent | ce qui s'est passé, en deux phrases |
| 7 | **La correction** | il y a une erreur factuelle | aie raison, sois bref, sois gentil, sois sûr |
| 8 | **Le recadrage** | bons faits, mauvais angle | « Une autre façon de le voir : » |
| 9 | **La phrase courte** | le post n'a besoin de rien, tu veux être présent | moins de 10 mots, drôle ou vrai |

## Règles

- **Une à trois phrases.** Les commentaires Instagram se lisent dans une
  colonne étroite sous une vidéo. Un paragraphe est replié derrière « plus »
  et personne ne tape dessus.
- **N'ouvre jamais par** « Super post », « J'adore », « Tellement vrai »,
  « Ça 👏 », « J'avais besoin de lire ça », « Merci pour le partage », ou le
  prénom du créateur avec un point d'exclamation. Tous sont invisibles.
- **Pas de commentaire en emoji seulement**, et pas d'emoji en premier caractère.
- **Ne résume jamais le reel.** Tout le monde vient de le regarder.
- **Une seule idée.** Un commentaire avec deux points se lit comme une prise
  d'otage du fil.
- **Dis la chose précise.** Si le commentaire pourrait aller sous n'importe
  quel post sur le sujet, ce n'est pas un commentaire, c'est du bruit.
- **Tutoiement ou vouvoiement selon le créateur.** Sur Instagram en français,
  on tutoie la plupart des créateurs ; vouvoie un compte de marque ou
  d'institution, ou si le créateur vouvoie lui-même son audience.
- **Jamais de vente.** Ni l'offre, ni le lien, ni « va voir mon profil ».
  C'est le moyen le plus rapide de se faire bloquer par la personne que tu
  voulais atteindre.
- **Être tôt compte plus ici que partout ailleurs.** Un commentaire posté dans
  la première heure d'un reel qui décolle est emporté avec lui.

## Résultat

Donne **deux options de types différents**, étiquetées, plus une ligne sur
celle que tu posterais et pourquoi. Passe les deux dans `/ig-human` d'abord :
les commentaires sont courts, donc un tiret cadratin ou une expression toute
faite s'entend proportionnellement plus fort que dans une légende.

```
OPTIONS DE COMMENTAIRE  (sur le reel de @compte à propos des tarifs)

[6 · Retour d'expérience]
On a augmenté nos prix de 40 % en mars dernier et on a perdu un seul client,
celui qui prenait la moitié de la boîte mail. Il m'a fallu huit mois pour arrêter d'avoir peur.

[3 · Désaccord respectueux]
D'accord sur l'ancrage. Là où je ne suis pas d'accord, c'est de le faire en
plein projet. On a testé, ça nous a coûté un renouvellement qui se passait bien.

Poste le premier. Il concède quelque chose et il a un chiffre.
```

## Mode série

Pour un tour d'interactions, demande les 5 à 10 posts en texte collé dans un
seul message, rends un commentaire par post dans un seul bloc, et tiens une
note dans `~/.claude/instagram/log.md` des comptes commentés cette semaine.
Commenter les trois mêmes comptes tous les jours, ça se voit, et ça ressemble
exactement à ce que c'est.

## Jamais

Ne publie pas automatiquement, n'automatise pas les commentaires, et n'utilise
pas de navigateur pour publier à la place de l'utilisateur. L'engagement
automatisé viole les conditions d'utilisation d'Instagram et fait bloquer les
comptes. Cette skill écrit le commentaire. L'utilisateur le publie.
