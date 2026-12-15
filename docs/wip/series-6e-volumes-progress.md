# Chantier `series-6e-volumes` — séries « Je vérifie que j'ai compris », cubes et volumes (6e)

## Reprendre ici

_Mis à jour le 2026-12-15._

- **État** : découpage et composition proposés (validations 1 et 2 réunies), page à cocher publiée ·
  **Prochaine action** : selon la réponse de David, phase 0 du lot (19 modèles neufs) et des erreurs prévues
  (9 cases de modèles repris) · **En attente de David** : les 4 questions de la section « Questions posées » ·
  **Pièges en cours** : aucun · **Worktree / branche** : aucun (rien hors `docs/` pour l'instant).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Voir dans l'espace : cubes et volumes »**, `b613d126-0b5b-45e2-9dd9-9eed42becbf1`,
  grades `6`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 6 points reliés : 6-153 (unité cm³) sur « Grandeurs et mesures › Volumes › conversions » (`84d96a67`) ;
  6-154 (comparer des volumes), 6-155 (volume par dénombrement d'assemblages de cubes) sur « … › Volumes »
  (`773d6f5c`) ; 6-181 (vues d'un assemblage), 6-208 (retrouver un assemblage d'après ses vues), 6-209
  (dénombrer les cubes) sur « Géométrie › Solides » (`e567352e`).
- BO (`cycle-3/6-grandeurs.md` « Les volumes » ; `6-espace.md` « La vision dans l'espace ») : cm³, comparer,
  déterminer un volume « en lien avec le dénombrement d'assemblages de cubes » ; vision dans l'espace par les
  assemblages de cubes, dans les deux sens (objet ↔ représentations planes), dénombrements. Automatisme :
  identifier pyramides, boules, cubes, cylindres, pavés, cônes, prismes droits (sans point de 6e). Ni
  démonstration, ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-15)

Exportés et lus variation par variation (scratchpad) ; `question:specs` : specs vertes, tirages réussis.

| Point | Modèles publiés de 6e (id8, nb de var.)                                                               |
| ----- | ----------------------------------------------------------------------------------------------------- |
| 6-153 | 5db370fc (4 : volume d'un cube de 1 cm, n cubes → n cm³, choisir l'unité, définition à trous)         |
| 6-154 | 0464c3f6 (4 : le plus grand, formes différentes, combien ajouter, le plus petit face à un pavé)       |
| 6-155 | 650dcfc6 (4 : assemblage, pavé, pavé incomplet, pavé plein)                                           |
| 6-181 | 763d1183 (4 : colorier la vue de face, de dessus, de droite ou gauche ; reconnaître la vue de face)   |
| 6-208 | 37c6852c (3 : choisir l'assemblage d'après trois vues ; écrire les hauteurs d'après une ou deux vues) |
| 6-209 | ce3c4e11 (4 : une, deux, trois rangées ; compléter en grand cube)                                     |

**Aucune Méthode, aucune carte de cours** ; seul Cours : 5db370fc v1, v3, v4 (« À savoir » à choix et à trous).
Modèles de 5e (0761124d volume du pavé par formule, e2419609 perspective cavalière) : hors programme de 6e.
Préparation : CM1-CM2 sous « Solides » (b80d1619, af2d7e03, 281ad02d, 08337d34, patrons) ; CE1-CE2 écartés.

**Erreurs prévues** : 9 cases sans erreur prévue dans les modèles retenus (5db370fc v2, 0464c3f6 v3, 650dcfc6
v1 à v3, ce3c4e11 v1 à v3, 08337d34 v2 en Préparation). 763d1183 et 37c6852c : gestes et choix, sans case à
écriture mathématique.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-volumes-composition.py`](questions/series-6e-volumes-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés ; totaux par le script). Page à cocher par série :
https://claude.ai/artifact/FLn524biREr7nxsKy2ZpGw (capacité `db`).

| Partie                 | Groupes · types                                                                                                      | Séries | À écrire |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Voir dans l'espace  | Compter les cubes C M A · Les vues d'un assemblage C M A · Problèmes d'assemblages P · Bilan (14)                    | 8      | 12       |
| 2. Mesurer des volumes | Le centimètre cube C · Déterminer un volume M A P · Comparer des volumes C M A · Bilan (11)                          | 8      | 7        |
| Préparation            | Les solides et les assemblages de cubes au CM1 et au CM2 : b80d1619 v1, v3 · af2d7e03 v2 · 281ad02d v3 · 08337d34 v2 | 1      | 0        |

Rangement : partie 1 → « Solides » ; partie 2 → « Volumes », sauf « Le centimètre cube » → « conversions » (nœud
de 6-153) ; bilan de la partie 2 → « Volumes » (nœud commun). Chaque groupe a un nom de groupe. 17 séries,
77 questions (script de la composition ; cartes pour 0). Titres libres (aucun dans `6-*.json`). **19 modèles à
écrire** (`grades: ['6']`) : 3 cartes (compter les cubes, les vues, le centimètre cube), 5 vrai/faux,
6 Méthodes (4 choix simples, 2 étapes à ranger), 5 Problèmes (au plus / au moins de cubes d'après deux vues,
cube peint, escalier, boîte de cubes, boîte de sucres).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Les solides et les assemblages de cubes au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`
   (nommer les solides : automatisme de 6e sans point de 6e) ? Recommandation : oui.
3. Erreurs prévues des modèles repris (9 cases) dans ce chantier, phase 0 à part ? Recommandation : oui.
4. Problèmes P1 et P2 (« au plus » et « au moins » combien de cubes d'après la vue de face et la vue de droite) :
   les garder, bien qu'ils soient les plus durs du chapitre ? Recommandation : oui, dans les Problèmes et le bilan.
