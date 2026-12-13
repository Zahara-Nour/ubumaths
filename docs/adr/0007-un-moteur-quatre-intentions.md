# 0007 — Un moteur de simplification, quatre intentions

- **Statut** : acceptée — `réduire` et `auto` mis en œuvre le 2026-10-23 (chantier simplify-carte, lot 3) ; `développer` passe encore par `normalize` pour son résultat (`docs/systeme/mathast/README.md`) ; intention `factoriser` amendée par [0024](0024-moteur-commun-de-factorisation.md) ; précisée par [0032](0032-la-forme-affichee-se-choisit-par-le-but.md)
- **Date** : 2026-09-21 · **Décidée par** : David

## Contexte

Le panel (`docs/systeme/mathast/panel-simplifications.md`) a montré 13 écarts sur 51 entre `simplify` et le mode
`auto` de `pedagogical-simplify`. Cause : ce sont **deux moteurs** — `simplify` (`tidy` → `normalize`
sous barrière de coût, a un juge) et `pedagogical-simplify` (règles de motifs par intention, a le
vocabulaire). `pattern/rule-sets/index.ts` le dit : « The `simplify()` pipeline does NOT use these ».

## Décision

**Un seul moteur, quatre politiques sur une seule question : faut-il développer ?**

| Intention    | Politique                              |
| ------------ | -------------------------------------- |
| `réduire`    | jamais développer (= `tidy`)           |
| `développer` | toujours développer, puis `tidy`       |
| `auto`       | développer **seulement si moins cher** |
| `factoriser` | jamais développer, et factoriser       |

- `auto` ≠ `réduire` : sa spec case par case est `docs/systeme/mathast/tidy-spec.md` §C (colonne « attendu »).
- `auto` **ne factorise jamais** : garder `(x+1)²` est de la conservation, produire `(x+1)²` depuis
  `x²+2x+1` répond à une autre consigne.
  - **Précision (David, 2026-10-22, Q4 du chantier simplify-carte)** : la règle vise le
    **résultat**, pas les étapes. Une étape peut factoriser pour simplifier une fraction, si le
    facteur commun disparaît ensuite : `(x²−1)/(x+1) = (x−1)(x+1)/(x+1) = x−1`, pour `x ≠ −1`
    (condition affichée). Mise en œuvre le 2026-10-23 (`pedagogical-simplify/reduce-steps.ts`).
  - **Révision (David, 2026-10-26, chantier tidy-conditions)** : dans l'atelier, la ligne garde
    le **domaine** — comme une expression tapée et `.développer`, une simplification n'a lieu
    que si le domaine ne change pas. `.simplifier (x²−1)/(x+1)` laisse la fraction ; le calcul
    ci-dessus, condition comprise, passe derrière le bouton de la ligne « Simplifier pour
    x ≠ −1 ». Le moteur pédagogique n'a pas changé : c'est l'atelier qui coupe son calcul avant
    la première étape qui change le domaine (`atelier/domain-guard.ts`).
- `développer` contient `réduire` (« développer et réduire »), l'inverse est faux.
- **Les règles définissent ce qui est atteignable** : ce qu'on ne sait pas expliquer en étapes, on ne
  le fait pas. Les étapes de `normalize` ne sont pas pédagogiques.

## Écarté

- Supprimer `auto` : il a une spec validée.
- Déléguer le développement à `normalize` : ses étapes sont du calcul interne, pas une leçon.

## Conséquences

- `auto` dépend du niveau scolaire (l'inventaire de règles l'est déjà).
- « Développer si moins cher » calcule un candidat et peut le jeter : les étapes vont dans un tampon,
  retenues seulement si le candidat gagne.
- Le décideur n'est **pas** concerné (chemin propre, cf. ADR 0006) : la fusion ne peut pas casser la
  validation des réponses.
- Nom envisagé en dernier : `rewrite(node, { toward: 'reduced' | 'expanded' | 'factored' | 'cleanest' })`.
  **Fait le 2026-12-13** (chantier fusion-moteurs) : l'entrée du moteur pédagogique porte ce nom ;
  le moteur de règles bas niveau qui l'avait est devenu `rewriteToFixpoint`.
