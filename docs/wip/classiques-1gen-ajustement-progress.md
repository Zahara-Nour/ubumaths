---
title: Chantier classiques-1gen-ajustement — grands classiques de l'ajustement affine (1re générale)
date: 2026-12-26
status: en cours
---

# Chantier classiques-1gen-ajustement — grands classiques de « Prévoir à partir de données : l'ajustement affine » (1re générale)

## Reprendre ici

- **État** : #4674 mergée le 2026-12-26 ; dépôt principal à jour, simulation rejouée depuis `main`. Rien n'est encore écrit en prod.
- **Prochaine action** : après l'écriture, contrôler en base (1 fiche brouillon, 2 sections, 3 exercices), tirer les PDF (`regen-depuis-base.ts`), clore le lot (`classiques-lots.md`, journal archivé).
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-1gen-ajustement --publier` depuis le dépôt principal.
- **Pièges** : ni coefficient de corrélation, ni formule des moindres carrés à ce niveau ; `fiche:verifier` depuis le worktree avec `PYTHON_FICHES`.
- **Worktree** : retiré ; la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de la 1re générale](classiques-liste-1gen.md), en entier, sans ajout : trois classiques, une seule fiche (pas de « Pour aller plus loin »). Sources et plan : `data/fiches/classiques-1gen-ajustement/`.
- « Les records du 100 mètres » finit par la prévision de Nature (2004) : les femmes plus rapides que les hommes en 2156.
- Sources écrites dans les énoncés, sous les données (demande de David) ; règle ajoutée à la skill `/classiques-chapitre`.

## Sources des données (relevées le 2026-12-26)

- Challenger : Dalal, Fowlkes et Hoadley (1989), table 1, 23 vols, °F convertis en °C et arrondis ; faits : rapport de la commission Rogers, chapitre VI.
- 100 m : records homologués, Wikipédia, « Men's 100 metres world record progression ».
- Nature : Tatem et al., 30 septembre 2004. Droites recalculées sur les temps olympiques (saisis de mémoire) : elles redonnent les prévisions publiées (9.73 et 10.57 en 2008 ; 8.098 et 8.079 en 2156).
- CO₂ : NOAA, `co2_annmean_mlo.txt`. Océans : NOAA, altimétrie par satellite, moyennes annuelles rapportées à 1993, sans correction du rebond des sols. Rythmes : OMM.

## Relevé en base (prod, 2026-12-26)

- Aucun des trois sujets n'existe ; rien à marquer.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction, pages relues
- [x] Simulation, essai local
- [x] PR (#4674)
- [ ] `--publier` par David, contrôle en base et PDF

## À regarder à la relecture

- **Durées (versions guidées, estimées, sans essai en classe)** : Challenger, 50 à 55 min ; le 100 m, environ 60 min ; le CO₂, 65 à 70 min.
  Pour alléger : la question 3) a) du 100 m ; la question 5 du CO₂ (2100), gardée dans la version autonome.
- **Les plus délicats** : la réponse à « on peut lancer » (Challenger, 4) c)) ; les Jeux de 2152, où les deux temps ne diffèrent que de 0.002 s (100 m, 4) a)).
- **Sans source écrite** : les temps de Paris 2024 et la critique de la méthode dans Nature (corrigé du 100 m).
