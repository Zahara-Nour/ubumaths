---
rubrique: claude
verifie: 2026-12-08
---

# Écrire un article du Shtam

Charte (voix, qui parodier, rien du Collège) : Compendium §IX « Le Shtam » (`docs/Chiphres/lore-pataphysique.md`).

## En clair

### Ce que ça fait

Le Shtam est la gazette parodique du Royaume : de fausses nouvelles mathématiques racontées avec le
sérieux d'une dépêche, sur la page publique `/shtam`. Chaque article finit par un encadré
**« Le vrai du faux »**, qui rétablit le fait mathématique réel : la blague devient un petit cours.

Un article ne se saisit pas dans une page d'administration : c'est un **fichier texte du dépôt**,
un par article (54 aujourd'hui). Son en-tête donne le titre, la date de parution, l'auteur (un des
quatre Palotins de la Rédaction) et le chapeau ; le corps suit, puis l'encadré. Les formules
s'écrivent comme dans les exercices (ubumark).

Exemple : l'article sur les soldes de Mère Ubu (« moins 50 % puis encore moins 50 % ») porte la
date du 9 novembre 2026. Avant ce jour, personne ne le voit, ni sur la une ni par son adresse ; le
9, heure de Paris, il paraît tout seul, sans nouvelle mise en ligne du site. Son encadré explique
que deux baisses de 50 % font 75 %, pas 100 %. L'accueil du site tire un article au hasard à
chaque visite.

<!-- capture: /shtam/nombrilie-soldes-mere-ubu format=ordi zone="aside[aria-labelledby^=vrai-du-faux]" -->

![L'encadré « Le vrai du faux » de l'article sur les soldes : des pourcentages successifs se multiplient, ils ne s'additionnent pas](images/shtam-vrai-du-faux.webp)

### Comment s'en servir

**Claude** : écrire l'article avec la skill `shtam` (ton, humour, relecture), au format décrit plus
bas, puis lancer les deux vérifications. Un article écrit d'avance se date dans le futur : il
paraît seul, à son jour.

**David** : relire et valider le texte (titre, chute, encadré). Il ne touche à aucun fichier ; un
article validé est poussé directement sur `main`, sans PR.

### Les décisions et pourquoi

- **Un fichier par article, dans le dépôt, pas en base** : il se relit dans un diff, et une faute
  est arrêtée par la CI avant d'atteindre le site.
- **La date décide de la parution** : les articles s'écrivent d'avance (jusqu'à fin mars 2027) et
  sortent un par un, sans geste ni redéploiement. Un article à venir ou en brouillon ne quitte
  jamais le serveur : son adresse répond « introuvable », comme une adresse inventée.
- **« Le vrai du faux » obligatoire et unique** : les lecteurs ont de 11 à 18 ans ; une fausse
  nouvelle dite avec aplomb peut leur rester en tête. L'encadré la corrige, dans la voix neutre des
  cours : un bloc, une voix, comme le veut le Compendium.
- **Ni personne vivante, ni institution réelle nommée** : site pour mineurs, risque de
  diffamation. Les mathématiciens morts et les personnages du Royaume, oui.
- **Les articles à l'écart de prettier** : l'outil de mise en forme abîmait les formules
  (`~q*2~` devenait `~q\*2~`) ; un test vérifie maintenant qu'aucune formule ne s'affiche en
  rouge.
- **Un article cassé ne fait jamais tomber l'accueil** : le lien vers le Shtam disparaît, l'erreur
  est journalisée, le reste de la page s'affiche.

### Ce qu'on pourrait améliorer

- **La réserve d'idées est vide** : les prochains articles partent d'une page blanche.
- **Rien ne prévient quand le dernier article à paraître est passé** : après fin mars 2027, la une
  cesse de changer sans que personne le remarque.

## Le fichier

Un article = `src/lib/server/shtam/articles/<slug>.md`. Le nom du fichier est l'adresse : `/shtam/<slug>` (kebab-case, sans accents).

```markdown
---
title: Bedonstan — un triangle rectangle porte plainte
date: 2026-10-05
author: cotice
lede: Une ou deux phrases de chapeau, formules ubumark permises (~\pi~).
---

Corps de l'article, en ubumark (voix de la Rédaction).

## Le vrai du faux

Le fait mathématique réel (voix de l'Académie). Section obligatoire et unique.
```

- `author` : `cotice` (rédacteur en chef), `giron`, `pile`, `merdranpo`.
- `date` : jour de parution, heure de Paris. **Daté dans le futur = invisible jusqu'à ce jour-là** (parution programmée, sans redéploiement).
- `draft: true` : jamais visible.
- Le titre est du texte brut (pas de `~…~`) : écrire π, ², √ en Unicode.
- Un titre ou un chapeau qui contient « : » ou « # » se met **entre guillemets simples** (`title: 'Exclusif : le Czar parle'`, apostrophe doublée : `'l''hypoténuse'`). Sinon YAML lit une clé ou un commentaire ; le test le signale.

## Les formules

Notation ubumark : `~\pi~` (grec **avec** antislash), `~q*2~` (produit affiché ×), décimales en `$3{,}14$`. Pièges : `docs/pratiques/notation-unites.md`.

Les articles sont **exclus de prettier** (`.prettierignore`) : il échappait `~q*2~` en `~q\*2~`, ce qui casse la formule.

## Vérifier

```bash
pnpm test:server src/lib/server/shtam      # en-tête, vrai du faux, formules sans erreur rouge
pnpm check:ubumark src/lib/server/shtam/articles
```

Un article mal formé fait échouer la CI, jamais la production.

## Réserve d'idées

Sujets pas encore écrits. Un sujet écrit sort de la liste.

_Vide : les idées en réserve ont toutes été rédigées._

Revérifiée en entier le 2026-12-08 (`verifie:`).
