# Chantier `carte-sans-case` — recto sans saisie sans la case finale

## Reprendre ici

_Mis à jour le 2026-12-09, avant la PR._

- **État** : règle codée et testée (`src/lib/components/question-inputs/recto-sans-case-finale.ts`, branchée dans `FillBlanksInput` en `flashMode`) ; relecture des modèles publiés faite par requête.
- **Prochaine action** : réponse de David sur les modèles où `= ?` EST la question (`f'(x)=?` seul, cf. Q1) ; puis check, revue, PR.
- **En attente de David** : Q1.
- **Pièges en cours** : 5 tests de saisie lents rouges sous charge (lancés tous ensemble), verts seuls.
- **Worktree / branche** : `../ubumaths-wt-carte-sans-case` · `fix/carte-sans-case`.

## Demande (David, 2026-12-09)

En « En classe », la carte « Résous cette équation. 6x=9 » montre une ligne `x = ?` inutile.

## Comportements validés (phase 0, 2026-12-09)

Recto d'une carte sans saisie (`FlashCard` non interactive : « En classe », flash-cards, révisions, aperçus) :

- `3+4=?` → `3+4` (case finale d'une formule retirée) ;
- ligne faite seulement de `lettre = ?` (`x = ?`, `S = ?`, `x = ? ou x = ?`, `x = ? et y = ?`) → disparaît ;
- case au milieu (`3+?=7`, `\frac{3}{4}=\frac{?}{8}`, `? cm`) → reste ;
- case préremplie → reste (valeur montrée) ;
- saisie (« Contrôle blanc », course, évaluations) et verso : inchangés.
- Relire les modèles dont la question disparaît sans la case : ajouter une consigne.

## Relecture des modèles publiés (prod, lecture seule, 2026-12-09)

- 219 modèles avec une ligne `lettre = ?` seule ; 803 avec une formule finissant par `= ?`.
- Sans consigne une fois la ligne masquée : « Énigmes de puissances » (variation 0 : `n = ?`).
- Sans consigne une fois `= ?` retiré (13 modèles, ~25 variations) : `f'(x)=?` (Dérivée de kf, d'une somme, d'un polynôme), `f'(a)=?`, `P(C)=?`, `Card(A∩B)=?`, `V(aX)=?`, intégrales (Chasles). Le recto ne montrerait que `f'(x)` → Q1.

## Questions

- **Q1** (posée le 2026-12-09) : pour ces modèles, ajouter une consigne (« Calcule $f'(x)$. ») ou garder `= ?` quand le membre gauche est une notation (f'(x), P(C)…) ?
