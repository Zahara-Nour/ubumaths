# Chantier `series-6e-algebre` — séries « Je vérifie que j'ai compris », schémas en barre et motifs (6e)

## Reprendre ici

_Mis à jour le 2026-12-15, composition validée._

- **État** : découpage et composition validés par David (« je valide », les 5 questions à oui) · **Prochaine action** :
  écrire la phase 0 du lot (17 neufs + erreurs prévues de 12 publiés, `ERREURS_A_ECRIRE` du fichier de composition),
  greper les titres neufs en prod, lire `node_id` des points, puis attendre la validation 3 · **En attente de David** :
  rien · **Pièges** : modèle de chapitre sans chapitre de classe lié (séries publiées nulle part pour l'instant) ;
  `niveauxAcceptes: ["CM2"]` (3ffa86cd) · **Worktree / branche** : aucun (journal sur `main`) ; le worktree s'ouvre au
  premier fichier du lot.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Trouver le nombre caché : schémas en barre et motifs »**, `86186bbc-e4c4-44c4-9286-0e20be399acc`,
  grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Six sections, dont « Préparation ».
- 3 points reliés : 6-142 (schémas en barre, nœud « nombre inconnu » `b71cd23f`), 6-143 (motif évolutif, nœud « suites de
  motifs » `c330a893`), 6-196 (répéter à la main une séquence, `algorithme`, nœud « Préalgorithmique » `3854295b`). Nœud
  commun des deux premiers : « Algèbre › Premiers pas algébriques » (`76ec9d1e`).
- BO (`cycle-3/6-nombres.md` § Algèbre) : quantités inconnues en mots, dessins, « éventuellement » lettres ; pas de lettres
  formelles avant le cycle 4. Exemples de réussite 6e : les primes d'une course (or, argent, bronze), la pastèque et
  l'ananas, les maisons d'allumettes (1, 4, 25 maisons ; tableau 6 + 24 × 5). Ni démonstration, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-15)

Export dans le scratchpad, lu variation par variation. **Aucun Cours** (ni carte, ni « À savoir »). Méthodes : seulement
des choix sans calcul (a9c37578 schéma, 9e0a8c36 calcul, 3ffa86cd CM2 calcul de l'étape n).

| Point | Modèles de 6e publiés (id8, nb de variations)                                                                                                                                                                                                                                                              |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 6-142 | a9c37578 (6, choisir le schéma), 9e0a8c36 (4, choisir le calcul), 660db94b (4, compléter l'énoncé), d79ea0bc (2, n fois plus), 2af325bb (3, parts et reste), 399342ff (4, somme et écart), e97ca3dd (2, trois parts), 4c967bde (2, deux achats), a06458ad (4, balances), 4048d9c5 (5, billets, devinettes) |
| 6-143 | 974dd27b (4, construire l'étape 4), 39bafe0e (7, régularité), 048246da (3, nombre dans la suite), b407006d (3, motif répétitif)                                                                                                                                                                            |
| 6-196 | a8ec4c14 (6, boucle « répéter »)                                                                                                                                                                                                                                                                           |

Aussi : 54fd68a7 (tableur, sans point, nœud Préalgorithmique) ; CM1/CM2 : c4011427, b28c7f78, 98f558e4, d962df2c (nombre
inconnu), 557f32a9, 37dd213b, ac5fcd5c, 4baa1364, 6223743f, dcb448fb, 3ffa86cd (motifs), b47f2699, e59976bf, 4d75350c,
1b122322 (suites) ; égalités à trous (818d5e6b, ba899229, f3bf4c64, CM2 et 6e) laissées hors chapitre.

**Erreurs prévues** (`question:specs --file` sur l'export) : 12 modèles retenus ont des cases sans erreur prévue —
`ERREURS_A_ECRIRE` du fichier de composition (dont 5 de la Préparation). Les cases à choix n'en prennent pas.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-algebre-composition.py`](questions/series-6e-algebre-composition.py) (`python3` le
fichier donne les comptes). Page à cocher par série : https://claude.ai/artifact/54Gc63JKXYcoCZLdVdjPty (capacité `db`).

| Partie           | Groupes · types (rangement)                                                                                                                                                                     | Séries | À écrire |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| Schémas en barre | Lire un schéma en barres C M A · Parts égales M A · Somme et écarts M A · Problèmes à deux nombres inconnus M P · Bilan (18) — tous « nombre inconnu »                                          | 10     | 12       |
| Motifs           | Motifs évolutifs C M A · Motifs répétitifs M A · Problèmes de motifs P (« suites de motifs ») · Répéter une séquence Algo (« Préalgorithmique », hors bilan) · Bilan (12, « suites de motifs ») | 8      | 5        |
| Préparation      | Nombres inconnus et motifs au CM1 et au CM2 : c4011427 v1, v3 · b28c7f78 v2 · d962df2c v2 · b47f2699 v1 · 37dd213b v3                                                                           | 1      | 0        |

19 séries, **98 questions** (+ 2 cartes). **17 modèles à écrire** (`grades: ['6']`) : 2 cartes (C1 schéma en barres, C3
motif évolutif), 2 vrai/faux, 8 Méthodes (combien de parts, par quoi commencer, combien d'ajouts, quelle étape, forme
n° R), 5 Problèmes (P1 à P3 sans schéma donné : l'élève le fait, la correction le dessine ; P4 maisons d'allumettes du
BO ; P5 tables accolées). Tous les groupes ont un nom de groupe. Titres libres dans `scripts/series/chapitres/6-*.json`.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Deux parties (Schémas en barre, Motifs) avec un bilan chacune, plutôt qu'un seul bilan sous « Premiers pas
   algébriques » ? Recommandation : deux (deux savoir-faire distincts, bilans de 18 et 12).
3. Modèle de CM2 dans les séries de 6e (3ffa86cd, choisir le calcul de l'étape n, en Méthodes et au bilan), donc
   `niveauxAcceptes: ["CM2"]` ? Recommandation : oui.
4. Préparation « Nombres inconnus et motifs au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
5. Erreurs prévues des 12 modèles publiés retenus (dont 5 de la Préparation) dans ce chantier ? Recommandation : oui.

### Réponse de David (2026-12-15)

« je valide » : composition validée ; **2. oui** (deux parties, un bilan chacune) ; **3. oui**
(`niveauxAcceptes: ["CM2"]`, 3ffa86cd) ; **4. oui** (Préparation « Nombres inconnus et motifs au CM1 et au CM2 »,
`niveauxPreparation: ["CM1", "CM2"]`) ; **5. oui** (erreurs prévues des 12 modèles publiés dans ce chantier).
