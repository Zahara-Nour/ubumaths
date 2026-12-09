# Chantier « constructions-bibliotheque » — `/constructions`, bibliothèque de constructions classiques

## Reprendre ici

_Mis à jour le 2026-12-09, à l'ouverture du chantier (aucune PR)._

- **État** : phase 0. Inventaire proposé (`constructions-bibliotheque-inventaire.md`, 77 constructions en 10 familles) ; décisions de David au § 2.
- **Prochaine action** : réponse de David à la question d'accès (§ 3), puis comportements de la phase 0 du lot 1 (liste exacte des constructions, filtre par niveau, regroupement des manières), à faire valider avant tout code.
- **En attente de David** : (1) question d'accès du § 3 ; (2) dépublier dans l'éditeur les 3 constructions en erreur (Soustraire 99, Ajouter 19, Exemple MathJax/LaTeX) ; (3) libellé « Constructions » qui touche les bords de la barre latérale (archive `constructions-publiques`, § 6).
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun pour l'instant (`ubumaths-wt-constructions-bibliotheque` au premier code).

---

## 1. Origine

Chantier `constructions-publiques` clos le 2026-12-09 (journal : `docs/archive/wip/constructions-publiques-progress.md`) :
`/constructions` se lit sans compte, mais ne montre que 8 anciennes constructions converties de
l'ancien moteur, dont 3 en erreur. David : `/constructions` doit être une bibliothèque de
constructions classiques, de la plus simple à la plus complexe, à la manière d'instrumenpoche.

## 2. Décisions (David, « je valide », 2026-12-09)

- **Réécrire de zéro** dans notre langage, avec les chorégraphies du moteur ; s'inspirer
  d'instrumenpoche (site), **ne pas convertir** ses scripts (règle d'`extern/` : s'inspirer,
  réimplémenter, jamais copier ni traduire). Le convertisseur `/constructions/conversion` deviendra
  inutile ; son retrait sera une décision à part.
- **Contenu** : tout l'inventaire sauf J7 (trisection à la règle marquée : un instrument neuf pour
  une seule page), remise à plus tard.
- **Ordre** : simple → complexe, **un filtre par niveau** au-dessus (pas de parcours séparés).
- **Lots** : lot 1 = les 18 constructions à chorégraphie existante + les incontournables de 6e–5e
  composables avec l'existant (carré, rectangle, symétriques, hauteurs, médianes, centre d'un
  cercle) ; lot 2 = gestes manquants (report de longueur, triangle par trois longueurs, règle
  graduée, rapporteur) et les constructions qui en dépendent ; lot 3 = art, curiosités, rares.
- **Plusieurs manières = une page par manière** (« Médiatrice au compas », « Médiatrice à
  l'équerre »), groupées côte à côte dans la liste.
- **Les 8 publiées** : les 3 en erreur sont dépubliées par David tout de suite (les deux calcul
  mental restent en brouillon, à recaser plus tard) ; les 4 de géométrie (parallélogramme par ses
  diagonales, partage en trois, symétrique au compas, axes de symétrie et carré) sont dépubliées
  quand leur réécriture est en ligne ; « Segment avec marque » est dépubliée à la sortie du lot 1.

## 3. Question d'accès (à trancher par David)

Filtre par niveau, famille, rang et regroupement des manières demandent des informations neuves sur
chaque construction (famille, niveau, rang, groupe), donc une migration. Question : **qui pourra
lire quoi, qu'il ne pouvait pas lire avant ?** Proposition : personne de plus ; ces informations
sont lues comme le reste d'une construction publiée (fonctions `get_public_constructions` /
`get_public_construction`, tout le monde, sans compte), et seul le prof les écrit.
