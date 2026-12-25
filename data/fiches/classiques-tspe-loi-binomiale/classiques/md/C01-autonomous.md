En 1693, Samuel Pepys demande à Isaac Newton lequel de ces trois paris est le plus sûr. Les dés sont équilibrés et ont six faces.

| Pari | Dés lancés | On gagne si l'on obtient |
| --- | --- | --- |
| I | $6$ | au moins un six |
| II | $12$ | au moins deux six |
| III | $18$ | au moins trois six |

On pourrait penser : « Deux fois plus de dés, deux fois plus de six demandés : les chances sont les mêmes. »

1. Calculer la probabilité de gagner chacun des trois paris, à ~0.0001~ près. Quel est le plus sûr ?
2. On garde la règle du pari II, « au moins deux six », mais on peut lancer plus de ~12~ dés. À partir de combien de dés ce pari est-il au moins aussi sûr que le pari I ?
3. Soit ~N~ un entier, $N\geqslant 1$. On lance ~6N~ dés et on gagne si l'on obtient au moins ~N~ six. Écrire un programme en Python qui calcule la probabilité de gagner, et l'utiliser pour plusieurs valeurs de ~N~, dont ~10~ et ~100~. Quelle conjecture peut-on faire ? Après `from math import comb`, l'instruction `comb(n, j)` donne le coefficient binomial $\binom{n}{j}$.
