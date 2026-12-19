# Chantier `series-4e-translation` — séries « Je vérifie que j'ai compris », la translation (4e)

## Reprendre ici

_Mis à jour le 2026-12-19 : découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés sur une page à cocher · **Prochaine action** : la
  réponse de David (validations 1 et 2, questions 1 à 4), puis la phase 0 du lot (9 modèles neufs) · **En attente de
  David** : « oui » ou corrections sur la page · **Pièges en cours** : aucun · **Worktree / branche** : aucun (journal
  sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Faire glisser une figure : la translation »**, `4d905b7d-ceaa-4317-a5b4-90860f5b98c9`, grades
  `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **4-030** (effet d'une translation), **4-031** (lien avec les parallélogrammes, les angles),
  **4-032** (conservations), tous sur le nœud « Géométrie › Translations » (`34971ab0`) ; **4-069** (modifier un
  programme donné ; « Algorithmique › Variables et instructions », `506c3771`).
- BO : ni démonstration ni approfondissement ; prolongement culturel (pavages d'Escher, de l'Alhambra) ; automatismes
  de la rubrique : symétrie axiale ou demi-tour, reconnaître un parallélogramme (5e).

## Inventaire (prod, publiés, 2026-12-19)

- 4e : `0150ef82` Effet d'une translation (4-030, 4 var.) ; `c8306505` Translation et parallélogramme (4-031, 3 var.,
  aussi 3e) ; `e7ef2835` Ce que conserve une translation (4-032, 5 var.) ; `d43fda5a` Modifier un programme avec
  condition (4-069, sans lien avec la translation). **Aucun Cours ni Méthode de 4e.**
- 3e (chapitre des vecteurs, partie Translation, `3-vecteurs.json`) : Cours `6dd778e0` (carte), `11b25659` (vrai/faux,
  4 var.) ; Méthode `a24bb462` (3 var.) ; `c30aba98` (repère) ; Problèmes `0b5e8250` (pavage), `ac665f1e` (courant).
  Aucun ne parle de vecteur.
- 5e (Préparation) : `0cbc5ab7`, `9920615f`, `95bea43b`, `b23f88b2`, `56bd9e26`, `aac77fdb`.
- `question:specs --template` sur les 15 : specs vertes ; un seul avertissement, `95bea43b` v0, variation non retenue.
  **Aucun publié à compléter.**

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-4e-translation-composition.py`](questions/series-4e-translation-composition.py).
Page unique : https://claude.ai/artifact/6JCFBMsVPvYHDAHNa1KEEo (découpage et composition en tête, puis les 15
modèles publiés retenus).

| Partie      | Groupe                          | Notion       | Types                                       |
| ----------- | ------------------------------- | ------------ | ------------------------------------------- |
| Translation | Effet d'une translation         | Translations | Cours · Méthodes · Applications · Problèmes |
| Translation | Translation et parallélogramme  | Translations | Cours · Méthodes · Applications             |
| Translation | Ce que conserve une translation | Translations | Cours · Méthodes · Applications             |
| Translation | Translater un tracé             | Translations | Algorithmes                                 |
| Translation | —                               | Translations | Bilan                                       |

13 séries (12 du bloc, 1 de Préparation), 67 questions et 5 cartes (`--total`). **9 modèles à écrire**
(`grades: ['4']`) : 2 cartes (C1, C3), 2 Cours vrai/faux (C2, C4), 2 Méthodes (M1, M2), 2 Applications à case
numérique (A1 angles, A2 cercle et polygone), 1 Algorithme tortue (T1). Bilan : 16 questions, sans T1.

### Questions posées à David

1. `niveauxAcceptes: ["3"]` : 6 modèles de 3e (`6dd778e0`, `11b25659`, `a24bb462`, `c30aba98`, `0b5e8250`,
   `ac665f1e`) dans les séries du bloc ? Recommandation : oui (aucun ne parle de vecteur ; les coordonnées relatives
   sont connues depuis la 5e).
2. Préparation de 5e (« Demi-tour, parallélogramme et angles de 5e », 2 cartes + 6 questions),
   `niveauxPreparation: ["5"]` ? Recommandation : oui.
3. Le lien translation–angles (4-031) dans le groupe « Ce que conserve une translation » (C3, A1) plutôt qu'un groupe
   à part ? Recommandation : oui (un groupe de 2 ou 3 questions seulement).
4. `d43fda5a` (Modifier un programme avec condition, 4-069) laissé hors de ce chapitre : il irait au chapitre 6
   (programmes de calcul) ? Recommandation : oui, le noter au journal d'année.

## Journal

- 2026-12-19 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher).
