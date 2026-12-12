# Instagram Agent Skill, version française

Treize skills Claude pour gérer un compte Instagram, **adaptées au français**.
Gratuit, licence MIT, sans inscription, sans clé d'API, rien à connecter.

Fork de [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
(v1.0, septembre 2026), traduit et recalibré pour le français par
[Seenapse](https://seenapse.io).

**Rien n'est publié tant que tu n'as pas dit oui.** Ces skills écrivent. Toi, tu publies.

## Ce qui change par rapport à l'original

La version anglaise fonctionne en français pour la rédaction (c'est Claude qui
écrit), mais ses **outils de notation sont calibrés pour l'anglais**. Sur un
même hook :

| hook | original | cette version |
| --- | --- | --- |
| « I lost $18,000 on one missing contract. » | 81 FORT | 81 FORT |
| « J'ai perdu 18 000 € à cause d'une seule clause manquante. » | 51 MOYEN | 81 FORT |

Le script anglais ne reconnaissait ni « perdu » comme un enjeu, ni « 18 000 € »
comme un seul montant. Ce fork corrige ça partout :

- **Les 13 SKILL.md** sont réécrits en français, avec des exemples et des
  repères francophones (tutoiement ou vouvoiement, euros, horaires de
  publication en France, veille sur les comptes FR/BE/CH/QC).
- **`hookscore.py`** : lexiques français (enjeux, chiffres en lettres, euros,
  ouvertures faibles comme « alors », « salut », « aujourd'hui je vais vous
  montrer »), élisions gérées (« j'ai » compte pour un mot), débit de
  180 mots/min. L'anglais reste reconnu pour le franglais.
- **`hooks.json`** : les 26 formules en français, avec des exemples crédibles
  et des regex de reconnaissance françaises **et** anglaises (pour analyser
  des reels anglophones en veille). Les 26 exemples français sont reconnus
  par leur propre formule.
- **`slop.json`** : nouveau lexique du français « écrit par une IA »
  (environ 260 entrées : « tirer parti de », « véritable levier », « il est
  crucial de », « dans un monde où », « en constante évolution », « à la fin
  de la journée »...), avec les formes accordées listées à part, et 16 tics de
  structure (« ce n'est pas juste X, c'est Y », « non seulement... mais
  aussi », « Le résultat ? »).
- **`detect.py` / `humanize.py`** : la « voix » compte les marques d'oral
  (ça, on, y a, t'as, du coup) au lieu des contractions anglaises ; les
  espaces avant `; : ! ?` sont conservées ; les guillemets « » sont gérés ;
  l'apostrophe ’ du clavier iPhone n'est plus comptée comme trace machine.
- **`beats.py`, `caption.py`, `swipe.py`** : sorties en français, montants
  et séparateurs de milliers français, appels à l'action français reconnus
  (« commente », « lien en bio », « dis-moi »...), hashtags génériques
  français (#pourtoi, #reelsfrance...), colonnes TSV en français acceptées.

## Installation

Dans Claude Code, colle ce message :

```
https://github.com/mohammadali-bacha/instagram-agent-skill-fr

Installe cette skill, puis vérifie que /ig-reel fonctionne.
```

Ou à la main :

```bash
git clone https://github.com/mohammadali-bacha/instagram-agent-skill-fr.git
cp -r instagram-agent-skill-fr/skills/ig-* ~/.claude/skills/
```

Ou en plugin :

```
/plugin marketplace add mohammadali-bacha/instagram-agent-skill-fr
/plugin install instagram-agent-fr
```

Sans Claude Code : colle le contenu d'un `SKILL.md` au début d'une
conversation Claude et il fonctionne pour cette conversation. Tu perds les
outils Python (l'essentiel de `/ig-reel` et `/ig-human`), mais le reste marche.

Ensuite, passe dix minutes sur `templates/voice.md`. Copie-le dans
`~/.claude/instagram/voice.md` et remplis-le, ou envoie à Claude trois de tes
reels et dis-lui « écris mon voice.md à partir de ça ». Toutes les skills
lisent ce fichier.

## Les treize

| commande | ce qu'elle fait |
| --- | --- |
| `/ig-reel` | Une idée devient un Reel : 3 hooks parmi 26 formules, notés, puis le script, le texte à l'écran et le découpage minuté |
| `/ig-viral` | Trouve les reels qui cartonnent dans ta niche, classés selon à quel point ils battent leur propre compte |
| `/ig-caption` | Écrit la légende et montre ce qu'on voit avant le « ... plus » |
| `/ig-carousel` | Couverture, texte slide par slide et fichiers 1080x1350 |
| `/ig-story` | La séquence de stories du jour, avec les stickers |
| `/ig-profile` | Note le profil sur 100 et réécrit ce qui perd des points |
| `/ig-plan` | La semaine : quoi poster, quel format, quand, et 10 comptes avec qui interagir |
| `/ig-human` | Retire l'empreinte IA d'un texte et le note sur 5 critères |
| `/ig-comment` | Des commentaires sur les posts des autres qui ne sonnent pas robot |
| `/ig-reply` | Trie les commentaires sous tes posts et prépare les réponses |
| `/ig-dm` | Envoi après mot-clé, premier message, collab, relances |
| `/ig-repurpose` | Une vidéo, un podcast ou une newsletter devient une semaine de posts |
| `/ig-audit` | Analyse tes anciens posts et dit ce qui a vraiment marché |

## Les outils qui tournent

```bash
python3 skills/ig-reel/hookscore.py --hook "J'ai perdu 18 000 € à cause d'une seule clause."
python3 skills/ig-reel/beats.py script.txt --target 30
python3 skills/ig-caption/caption.py legende.txt --keywords "devis freelance"
python3 skills/ig-human/humanize.py brouillon.txt --report
python3 skills/ig-human/detect.py avant.txt apres.txt
python3 skills/ig-viral/swipe.py collecte.tsv --out ~/.claude/instagram/swipe.md
```

Python 3 standard, aucune dépendance, aucun accès réseau.

## Les limites, honnêtement

**Les scores ne sont pas recalibrés sur un corpus français.** L'auteur
d'origine a mesuré son score de hook sur 74 vrais hooks anglais : il repère
bien les hooks ratés (AUC 0,83) mais ne départage pas deux bons hooks
(AUC 0,56, quasiment pile ou face). Cette version applique la même logique
avec des lexiques français ; elle n'a pas encore été mesurée sur un corpus
français. Prends les scores comme un filtre contre les erreurs évidentes, pas
comme une prédiction de vues. La courbe de rétention reste le juge.

**Les remplacements automatiques du lexique peuvent casser une phrase.** Le
français accorde et conjugue ; le lexique liste les formes courantes, pas
toutes. Relis toujours le texte nettoyé.

**Ces skills ne publient rien sur Instagram.** Pas de connexion à ton compte,
pas de commentaire, pas de DM envoyé à ta place. L'automatisation de
publication, de commentaires ou de DM par navigateur ou outil tiers viole les
[conditions d'utilisation d'Instagram](https://help.instagram.com/581066165581870)
et fait bloquer les comptes. La seule exception, ce sont les réponses
automatiques à mot-clé via les outils d'Instagram ou un partenaire agréé, qui
ne partent qu'après un commentaire de la personne.

**`/ig-viral` lit, il n'aspire pas.** Dix comptes, une douzaine de reels
chacun, à vitesse humaine, avec ton navigateur. Il ne demande jamais ton mot
de passe.

**Les cinq critères de détection sont des heuristiques locales**, pas les API
de GPTZero, Originality, Copyleaks, Winston ou Compilatio. Personne ne peut
honnêtement te vendre de l'« indétectable ».

**Rien n'est inventé.** Aucun chiffre, client ou résultat inventé sous ton nom.
Si un brouillon a besoin d'un chiffre que tu n'as pas donné, il revient avec
`{{ton chiffre}}` et un signalement.

**Les chiffres de la plateforme vieillissent.** Plafond de 5 hashtags depuis
décembre 2025, coupure de légende vers 125 caractères, zones sûres des
reels : si quelque chose ici contredit ce que fait Instagram au moment où tu
le lis, c'est Instagram qui a raison.

## Fichiers

```
skills/ig-reel/hooks.json          26 formules de hooks (FR + regex EN)
skills/ig-reel/hookscore.py        le score de hook sur 5 critères
skills/ig-reel/beats.py            script vers découpage minuté
skills/ig-caption/caption.py       aperçu de la coupure et vérification de légende
skills/ig-human/slop.json          le lexique IA français, 18 classes d'invisibles, 16 tics
skills/ig-human/humanize.py        les trois passes de nettoyage
skills/ig-human/detect.py          les cinq critères de détection
skills/ig-viral/swipe.py           classement par surperformance et formules
skills/ig-profile/rubric.json      la grille de profil sur 100
templates/voice.md                 ton profil de voix. À remplir en premier.
```

## Crédits

Skills originales : Jake Schincariol, [opusjake.ai](https://opusjake.ai),
[instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill).

Adaptation française : Mohammad-Ali Bacha, [Seenapse](https://seenapse.io).

## Licence

MIT. Voir [LICENSE](LICENSE).
