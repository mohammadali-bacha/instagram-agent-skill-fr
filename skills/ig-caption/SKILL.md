---
name: ig-caption
description: >-
  Écrit la légende Instagram en français : la ligne qui survit à la coupure
  « ... plus », le corps, la demande unique, les termes de recherche et les
  hashtags, puis la vérifie avant publication. À utiliser quand l'utilisateur
  dit « écris la légende », « fais-moi la description », « qu'est-ce que je
  mets en texte », a un reel ou un carrousel prêt et a besoin du texte, ou pose
  une question sur les hashtags.
---

# ig-caption

Un outil est dans ce dossier et il tourne :

```bash
python3 caption.py legende.txt
python3 caption.py legende.txt --keywords "devis freelance,tarifs agence"
```

Il affiche la légende comme le fil l'affiche : les 125 premiers caractères dans
un cadre, le reste derrière le tap. Lis ce cadre avant de relire quoi que ce
soit d'autre que tu as écrit.

## D'abord, décide du rôle de cette légende

C'est la décision qui ruine les légendes quand on la saute.

**Rôle A : la vidéo a déjà accroché.** Un Reel porte son propre hook dans les
deux premières secondes, à l'oral et à l'écran. La légende n'est pas un second
hook, et faire concurrence à la vidéo, c'est perdre les deux. Son rôle : la
demande, le contexte qui rend la demande logique, et les mots que les gens
recherchent.

**Rôle B : la légende est le contenu.** Une photo, une image seule, une
couverture de carrousel qui ouvre une boucle. Ici, la ligne 1 est le hook et
fonctionne exactement comme un hook de Reel : concret, court, et coupé sur un
suspense plutôt qu'en pleine subordonnée.

Demande-toi lequel tu écris. Si l'utilisateur a un Reel avec un hook fort,
écris un A et explique pourquoi.

## La structure

```
Ligne 1     125 caractères visibles. Rôle A : la demande, simplement.
            Rôle B : le hook.
            Jamais un « salut », jamais un hashtag, jamais un emoji en
            premier caractère.
Corps       paragraphes courts, une ligne vide entre chaque. Deux à six.
            C'est là que vivent les termes de recherche.
Demande     une seule. Commenter un mot-clé, enregistrer, ou écrire en DM.
Hashtags    cinq maximum, sur leur propre ligne en bas, ou aucun.
```

La limite est de 2 200 caractères, et presque rien n'en a besoin. Une légende
qui mérite le tap puis livre 600 caractères bat une légende qui en livre 1 800.
En français, les phrases sont environ 15 à 20 % plus longues qu'en anglais :
la ligne 1 doit être d'autant plus serrée.

## Les hashtags, honnêtement

Les hashtags ne sont plus un levier de portée, et la plateforme l'a dit avec un
changement de produit. **Instagram a plafonné les hashtags à cinq par post le
18 décembre 2025**, contre trente avant, en expliquant aux créateurs que moins
de hashtags, plus ciblés, marchent mieux que beaucoup de génériques. Adam
Mosseri avait déjà dit en février 2025 que les hashtags n'augmentent pas la
portée : c'est une étiquette, pas un levier de diffusion.

Donc : cinq maximum, précis, comme étiquettes de sujet. Si l'utilisateur a un
bloc de vingt hashtags dans ses notes, ce bloc est maintenant un poids mort et
le vérificateur le refusera.

`#viral`, `#fyp`, `#pourtoi`, `#explorepage`, `#reelsfrance` ne décrivent
rien. Coupe-les.

## Les termes de recherche comptent plus que les hashtags

La recherche Instagram lit le texte de la légende. Donc l'expression sur
laquelle l'utilisateur veut être trouvé va dans la légende, telle qu'un humain
la taperait, dans une phrase qui se lit normalement. « Devis freelance » en
mots en ligne 3, pas « #devisfreelance » dans un bloc en bas.

Pense aux deux orthographes quand elles existent (avec et sans accent,
« e-commerce » et « ecommerce ») : écris celle que les gens tapent vraiment.

Demande deux ou trois de ces termes, puis passe-les au vérificateur :

```bash
python3 caption.py brouillon.txt --keywords "devis freelance,tarifs agence"
```

## Règles

- **Pas de lien dans la légende.** Les légendes ne sont pas cliquables. Une URL
  dans le texte, c'est du texte mort qui dit « je n'utilise pas cette
  plateforme ». Bio ou DM.
- **Une seule demande.** Deux demandes, c'est comme aucune. `caption.py` les
  compte.
- **Le mot-clé doit pouvoir se taper.** Un mot, sans espace, sans emoji, sans
  accent (les gens tapent vite et le DM automatique doit matcher), et dis-le
  aussi à voix haute dans la vidéo. `Commente CONTRAT` marche.
  `Commente « le guide du contrat »` ne marche pas.
- **Tutoiement ou vouvoiement : celui de `voice.md`**, et le même du début à la
  fin. Un « tu » dans la ligne 1 et un « vous » dans la demande, ça se voit.
- **Écris le premier commentaire à part** s'il y a un lien. Signale-le dans le
  récapitulatif.
- **Les emoji comme ponctuation, pas comme décoration.** Le vérificateur
  signale tout ce qui dépasse 4 pour 100 caractères.
- **Le texte alternatif vaut 20 secondes.** Pour les carrousels et les photos,
  écris-le. Il est lu par les lecteurs d'écran et par Instagram.

## La méthode

1. Décide rôle A ou rôle B, et dis lequel.
2. Rédige.
3. Passe-la dans `/ig-human`. Les légendes sont courtes, donc le style IA s'y
   entend plus que n'importe où ailleurs dans le pack.
4. Lance `caption.py` avec les termes de recherche de l'utilisateur. Corrige
   chaque ÉCHEC. Tranche chaque ALERTE à voix haute plutôt qu'en silence.
5. Affiche le bloc prêt à copier, puis le récapitulatif :

```
LÉGENDE PRÊTE
rôle :        A - le reel porte le hook
visible :     118 caractères sur 125 avant la coupure
demande :     une, commenter CONTRAT
hashtags :    3
recherche :   « devis freelance » en ligne 3, « tarifs agence » en ligne 5
vérif :       PRÊTE
```

Rien n'est publié. L'utilisateur colle le texte.
