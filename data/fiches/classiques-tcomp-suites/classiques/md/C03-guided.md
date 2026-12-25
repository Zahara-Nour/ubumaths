L'État dépense ~10~ milliards d'euros en travaux. Ceux qui reçoivent cet argent en dépensent une partie dans le pays, ce qui devient le revenu d'autres personnes, et ainsi de suite. L'économiste John Maynard Keynes a rendu cette idée célèbre en 1936. Combien de revenus cette dépense crée-t-elle en tout ?

On étudie un modèle : à chaque vague, ~80~ % de l'argent reçu est dépensé dans le pays et ~20~ % est épargné. On note $d_n$ la somme dépensée à la vague ~n~, en milliards d'euros. La vague ~0~ est la dépense de l'État : $d_0=10$.

1. Les vagues de dépenses.
   a. Calculer $d_1$ et $d_2$.
   b. Quelle est la nature de la suite $(d_n)$ ? Exprimer $d_n$ en fonction de ~n~, puis donner la limite de la suite.
2. Le revenu total. Pour tout entier naturel ~n~, on note $S_n=d_0+d_1+\ldots+d_n$ le revenu créé par les vagues ~0~ à ~n~.
   a. Calculer $S_1$, $S_2$ et $S_3$.
   b. Écrire les sommes $S_n$ et $0.8S_n$ l'une sous l'autre, puis les soustraire. En déduire que $S_n=50\left(1-0.8^{n+1}\right)$.
   c. Déterminer la limite de la suite $(S_n)$. Par combien la dépense de l'État est-elle multipliée ? Ce nombre s'appelle le **multiplicateur**.
3. Écrire un programme Python qui affiche le premier entier ~n~ tel que $S_n\geqslant45$. Quel résultat affiche-t-il ?
4. Où passent les ~10~ milliards ? Exprimer en fonction de $S_n$ la somme totale épargnée par ceux qui ont reçu l'argent des vagues ~0~ à ~n~. Quelle est sa limite ? Interpréter.
5. Le cas général. La part dépensée dans le pays à chaque vague est un nombre ~c~ tel que ~0<c<1~.
   a. En reprenant la méthode de la question 2), montrer que le revenu total tend vers $\dfrac{10}{1-c}$. Quel est le multiplicateur ?
   b. La part épargnée passe de ~20~ % à ~25~ %. Combien de milliards de revenus sont perdus ?
   c. Pour quelle valeur de ~c~ le multiplicateur vaut-il ~2~ ?
6. Un modèle plus réaliste. Sur ~100~ € reçus, chacun paie ~25~ € d'impôts. Il dépense ~80~ % de ce qui lui reste, mais un sixième de cette dépense achète des produits étrangers.
   a. Calculer la part ~c~ dépensée dans le pays, puis le multiplicateur.
   b. Citer une hypothèse du modèle qui n'est pas toujours vérifiée dans la réalité.
