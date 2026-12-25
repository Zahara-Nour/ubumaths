# Chantier classiques-2de-multiples-diviseurs — grands classiques d'arithmétique (2de)

## Reprendre ici

- **État** : les deux fiches rédigées, 84 pages relues (FR et EN), simulation et essai local réussis ; PR ouverte.
- **Prochaine action** : merger la PR ; après l'écriture par David, contrôle en base et PDF, paragraphe dans `fiches-exercices.md` § 1, lot clos.
- **En attente de David** : après le merge, `! pnpm classiques:creer data/fiches/classiques-2de-multiples-diviseurs --publier`.
- **Pièges** : ni PGCD, ni congruence, ni liste Python dans « Grands classiques » ; un seul script commun, ne pas le modifier ;
  `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG) ;
  `fiche:verifier` de `classiques/` finit en échec sur « mots découpés : a b c d | a b b a » : fausse alerte (chiffres surlignés).
- **Worktree** : `../ubumaths-wt-classiques-2de-multiples-diviseurs`, branche `feat/classiques-2de-multiples-diviseurs`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : sept classiques, trois sujets « Au-delà ».
- PGCD, congruences, chiffrement : au programme de maths expertes, pas de 1re → note, sans point ; une seule section « Au-delà du programme ».
- Notions Divisibilité et Nombres premiers → titre composé attendu « Arithmétique · … » (confirmé par la simulation).
- Code-barres au chiffre effacé : 210x463052182 au lieu du code de la question 1, qui donnait la réponse.

## Relevé en base (prod, 2026-12-25)

- Aucun des dix sujets n'existe (titres et énoncés). À marquer : « Triangles rectangles presque isocèles » `250f7564`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (7 exercices, 7 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 3 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
