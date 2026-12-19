# Chantier `series-4e-programmes` — séries « Je vérifie que j'ai compris », les programmes de calcul (4e)

## Reprendre ici

_Mis à jour le 2026-12-19 : découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés sur une page (validations 1 et 2 réunies) ·
  **Prochaine action** : à la réponse de David, phase 0 du lot (12 modèles neufs + erreurs prévues des publiés) ·
  **En attente de David** : « oui » ou corrections sur la page, et les 4 questions ci-dessous · **Pièges** : les six
  points de fonctions sont sur le même nœud (« Généralités sur les fonctions »), sans sous-notion adaptée : toutes
  les séries y sont rangées, avec un nom de groupe · **Worktree / branche** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `4`, chapitre 6 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Suivre et remonter un calcul : les programmes de calcul »**,
  `b95ee0da-4949-457f-9464-247fb935ad2e`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 7 points reliés : **4-060** (appliquer un programme à un nombre), **4-081** (à une variable), **4-061** (remonter
  un programme), **4-062** (produire une formule), **4-063** (représenter par un graphique), **4-064** (formule,
  graphique et tableau traduisent la dépendance), tous sur le nœud « Généralités sur les fonctions » `acb6a17e` (sous
  « Fonctions ») ; **4-067** (manipuler une variable), nœud « variables et affectation » `151ff8c9` (Algorithmique).
- Sous-notions de « Généralités sur les fonctions » (images et antécédents, variations, signe…) : aucune ne convient.
  Le nœud « programmes de calcul » `bd13a6e2` (Algèbre › Premiers pas algébriques) range les modèles de CM1-CM2, pas
  les points de 4e.
- BO : ni démonstration ni approfondissement ; un point d'algorithmique (4-067) → une série Algorithmes. Journal
  d'année : reprendre `d43fda5a` (« Modifier un programme avec condition », 4-069) dans cette série.

## Inventaire (prod, publiés, 2026-12-19)

| Série visée                   | Publiés de 4e                                                    | Empruntables (5e)                                 | Manque                   |
| ----------------------------- | ---------------------------------------------------------------- | ------------------------------------------------- | ------------------------ |
| Appliquer un programme        | `edcc194a` (4 var., 4-060), `15dd2a0f` (4 var., 4-081)           | `091c2784` (traduire en expression) : Préparation | Cours, Méthodes          |
| Remonter un programme         | `bd2aa548` (4 var., 4-061 ; v2 = choix « que faire en premier ») | —                                                 | Cours, Méthodes (calcul) |
| Programmer avec une variable  | `20cb9b55` (5), `01109f75` (3), `25991652` (3), `d43fda5a` (3)   | `57bf8629`, `6bf5ca7e`, `4cf28652` (écartés)      | —                        |
| Écrire une formule            | `cb545bd7` (7 var., 4-062)                                       | `2cc9db57`, `eca43ba8`, `9815bed5` : Préparation  | Cours, Méthodes          |
| Formule, tableau et graphique | `46ca97e7` (4 var., 4-063), `e678f1d0` (5 var., 4-064)           | `5e4f9ecf` (tableau de valeurs) : Préparation     | Cours, Méthodes          |

Sans erreur prévue (`question:specs --template`, numéros depuis 0) : `edcc194a` v2 ; `bd2aa548` v3 ; `15dd2a0f` v0,
v1, v3 ; `cb545bd7` v2 ; `20cb9b55` v0, v1, v2 ; en 5e, `2cc9db57` v0–v3 et `5e4f9ecf` v0–v2 (toutes cases).
Toutes les specs vertes. Choix (v2 de `15dd2a0f`, v3 d'`edcc194a`, v4 de `cb545bd7`…) : pas d'erreur prévue possible.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-4e-programmes-composition.py`](questions/series-4e-programmes-composition.py).
Page unique : https://claude.ai/artifact/QGokenfALQVmL6VT2Vog7S (découpage et composition en tête, puis les 14
modèles publiés retenus).

| Partie                | Groupe                           | Notion                        | Types                           |
| --------------------- | -------------------------------- | ----------------------------- | ------------------------------- |
| Programmes de calcul  | Appliquer un programme de calcul | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Programmes de calcul  | Remonter un programme de calcul  | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Programmes de calcul  | Programmer avec une variable     | variables et affectation      | Algorithmes                     |
| Programmes de calcul  | —                                | Généralités sur les fonctions | Bilan                           |
| Relier deux grandeurs | Écrire une formule               | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Relier deux grandeurs | Formule, tableau et graphique    | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Relier deux grandeurs | —                                | Généralités sur les fonctions | Bilan                           |

16 séries (15 du bloc, 1 de Préparation), 87 questions et 4 cartes (`--total`). **12 modèles à écrire**
(`grades: ['4']`) : 4 cartes (C1, C3, C5, C7), 4 Cours vrai/faux (C2, C4, C6, C8), 4 Méthodes (M1 à M4). Bilans :
10 et 9 questions, sans la série Algorithmes. Pas de Problèmes : les situations à modéliser sont les Applications
d'« Écrire une formule ».

### Questions posées à David

1. Préparation « Programmes de calcul et formules de 5e » (7 questions de 5e, sans Cours), `niveauxPreparation: ["5"]` ?
   Recommandation : oui.
2. Série Algorithmes : 8 questions, `d43fda5a` (conditions, 4-069) compris comme le prévoit le journal d'année ;
   écartés `20cb9b55` v2–v3 (compteur de 6) et `01109f75` v1 (table) ? Recommandation : oui.
3. Erreurs prévues des publiés de 4e repris qui n'en ont pas (5 modèles), dans le même lot ; et les deux de 5e de la
   Préparation (`2cc9db57`, `5e4f9ecf`) ? Recommandation : oui pour la 4e ; non pour la 5e (chantier des séries de 5e).
4. Tout le chapitre sous « Généralités sur les fonctions », avec des noms de groupe, faute de sous-notion ? Ou créer
   des sous-notions (« programmes de calcul », « formules ») sous ce nœud, par une migration de l'arbre ?
   Recommandation : garder le nœud tel quel.

## Journal

- 2026-12-19 : chapitre retrouvé (7 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 5 coché (12 séries), chapitre 6 en cours.
