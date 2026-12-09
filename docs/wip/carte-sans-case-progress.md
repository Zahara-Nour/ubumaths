# Chantier `carte-sans-case` — recto sans saisie sans la case finale

## Reprendre ici

_Mis à jour le 2026-12-09, après #3819._

- **État** : #3819 mergée (règle du recto sans saisie + consigne ajoutée à 11 modèles publiés). Worktree retiré.
- **Prochaine action** : `pnpm db:migrate` de `20261209210259_questions_carte_sans_case_contenu.sql` (contenu seul, aucun accès modifié), après `migration list --linked` ; puis `deploy:prod` pour le code (sur demande de David).
- **En attente de David** : go pour `db:migrate` et pour la mise en prod.
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun (chantier à archiver après la mise en prod).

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

- **Q1** : tranchée par la phase 0 (« ajouter une phrase de consigne ») : « Calcule : » avant la formule (pas « Calcule $f'(x)$. », qui ferait lire `f'(x)` deux fois au recto), « Détermine $n$. » pour la ligne `n = ?`.

## Revue (code-reviewer, 2026-12-09)

Traités : `x<=?`, `x:=?`, `x\ge=?` gardés ; « et » seul entre deux blocs `$$x=?$$` retiré ; énoncé réduit à `x = ?` gardé tel quel ; `\quad` compté comme espace. Assumé : listes, tableaux et blocs gardent leurs cases (documenté dans l'en-tête).
