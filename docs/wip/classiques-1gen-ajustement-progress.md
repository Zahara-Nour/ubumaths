---
title: Chantier classiques-1gen-ajustement — grands classiques de l'ajustement affine (1re générale)
date: 2026-12-26
status: en cours
---

# Chantier classiques-1gen-ajustement — grands classiques de « Prévoir à partir de données : l'ajustement affine » (1re générale)

## Reprendre ici

- **État** : conventions, plan et rangement écrits ; rédaction en cours.
- **Prochaine action** : rédaction des 3 exercices (un agent `pedagogy-expert`), puis `fiche:verifier`, simulation, essai local, PR.
- **En attente de David** : rien.
- **Pièges** : ni coefficient de corrélation, ni formule des moindres carrés à ce niveau ; `fiche:verifier` depuis le worktree avec `PYTHON_FICHES`.
- **Worktree** : `../ubumaths-wt-classiques-1gen-ajustement`, branche `feat/classiques-1gen-ajustement`.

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
- [ ] Rédaction, pages relues
- [ ] Simulation, essai local
- [ ] PR
- [ ] `--publier` par David, contrôle en base et PDF
