---
name: ig-plan
description: >-
  Construit la semaine Instagram : quoi poster, sous quel format, quand, et
  avec qui interagir. À utiliser quand l'utilisateur dit « planifie ma
  semaine », « qu'est-ce que je poste », « calendrier éditorial », « j'ai rien
  à poster », ou veut un planning de publication et une liste de comptes avec
  qui interagir.
---

# ig-plan

La salle de contrôle. Toutes les autres skills du pack exécutent ; celle-ci
décide de ce qui est exécuté. Lance-la une fois par semaine, toujours le même
jour.

## Ce qu'il faut

Si `~/.claude/instagram/voice.md`, `swipe.md` et `log.md` existent, lis-les.
Le swipe file est la preuve propre à l'utilisateur, issue de `/ig-viral`, des
formules qui marchent dans sa niche en ce moment, et il passe avant tout ce
qui est écrit ici. Le journal évite que le plan répète un thème des quinze
derniers jours.

S'ils n'existent pas, demande quatre choses et note-les :

1. Ce que l'utilisateur vend, et à qui.
2. Les trois ou quatre thèmes pour lesquels il veut être reconnu.
3. Ce qui s'est vraiment passé cette semaine : un appel client, un chiffre,
   une erreur, un truc qu'il a construit, un désaccord. C'est de là que
   viennent les posts.
4. Dix comptes auprès desquels il vaut la peine d'être visible.

## Quoi poster

Quatre à cinq posts par semaine, dont au moins trois Reels. Le Reel est le seul
format Instagram qui touche de façon fiable des gens qui ne suivent pas le
compte. Les carrousels approfondissent avec ceux qui suivent déjà. Les stories
sont quotidiennes et planifiées à part.

Mélange sur la semaine, jamais deux du même type d'affilée :

| type | fréquence | rôle |
| --- | --- | --- |
| **Preuve** | 1 par semaine | quelque chose qui s'est passé, avec un chiffre. Reel. |
| **Apprendre** | 1 à 2 par semaine | une chose que le spectateur peut faire aujourd'hui. Reel ou carrousel. |
| **Opinion** | 1 par semaine | une position qui pourrait te faire perdre des abonnés. Reel. |
| **Histoire** | 1 toutes les deux semaines | une scène avec un coût. Reel. |
| **Offre** | 1 toutes les deux semaines | ce que tu vends, dit simplement, sans t'excuser. Carrousel ou stories. |

Pour chaque créneau, donne : le thème, l'angle précis tiré de ce qui s'est
vraiment passé cette semaine, le format, et le numéro de formule de hook de
`ig-reel/hooks.json`. Pas un sujet, un angle. « L'IA », ce n'est pas un plan.
« Le devis qu'on a perdu parce que le brouillon avait un tiret cadratin
dedans », c'est un Reel.

## Quand poster

Poste quand l'audience est réveillée et pas au travail. Pour la plupart des
audiences grand public, c'est en début de soirée heure locale ; pour une
audience pro, tôt le matin ou à la pause déjeuner (12 h - 14 h, un vrai
créneau en France).

Mais dis-le clairement : **l'heure compte beaucoup moins que les deux
premières secondes.** Instagram continue de montrer un Reel pendant des jours
s'il performe, et enterre celui qui ne performe pas, même posté à la bonne
heure. Si l'utilisateur optimise ses horaires avant que ses hooks marchent, il
polit la mauvaise chose, et tu dois le lui dire.

Cale les horaires sur le fuseau de l'audience, pas sur celui de l'utilisateur
s'ils diffèrent (audience au Québec ou au Maghreb depuis la France, par
exemple).

## Le tour d'interactions, qui n'est pas optionnel

20 minutes par jour, avant de poster, pas après. Fais une liste de 10 :

- **5 portée** : des comptes qui ont l'audience que l'utilisateur veut, où un
  bon commentaire est vu. Commente tôt, avant que le fil ait 200 réponses.
- **3 pairs** : même taille, même domaine. C'est le groupe qui rend la pareille.
- **2 acheteurs** : des gens qui pourraient vraiment acheter. Commente pendant
  des semaines avant tout DM, et ne vends jamais dans un commentaire.

Passe la liste à `/ig-comment`.

## Résultat

```
SEMAINE DU 15 SEPTEMBRE

LUN  interactions seulement  (20 min, liste ci-dessous)
MAR  19 h 30  REEL       PREUVE     #5  Le temps compressé  - devis de 5 h à 20 min
MER  stories seulement + interactions
JEU  19 h 00  CARROUSEL  APPRENDRE  légende rôle B          - la clause en 4 slides
VEN  19 h 30  REEL       OPINION    #2  L'ordre négatif     - arrête les appels découverte
SAM  -
DIM  18 h 00  REEL       HISTOIRE   #21 Démarrage en pleine phrase - le mail de remboursement

STORIES  tous les jours, 3 à 5 images, boîte à questions le jeudi.

INTERACTIONS  (5 portée / 3 pairs / 2 acheteurs)
  ...

Dis « écris mardi » et je le rédige.
```

Écris le plan dans `~/.claude/instagram/plan.md` pour que les autres skills
puissent le lire. Rien n'est programmé ni publié nulle part. C'est un plan, et
c'est l'utilisateur qui l'exécute.
