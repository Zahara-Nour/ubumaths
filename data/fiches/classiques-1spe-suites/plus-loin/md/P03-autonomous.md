Pour tout entier ~n>=1~, on additionne les inverses des ~n~ premiers entiers :

$$H_n=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$$

Les nombres ajoutés deviennent aussi petits qu'on veut. La somme reste-t-elle pour autant en dessous d'un certain nombre ?

1. Démontrer que, pour tout entier ~n>=1~, ~H_{2n}-H_n>=1/2~.
2. En déduire que ~H_n~ finit par dépasser n'importe quel nombre, et trouver un entier ~n~ pour lequel on est sûr que ~H_n>=10~. On pourra s'intéresser aux entiers ~n~ qui sont des puissances de ~2~.
3. Écrire une fonction Python `seuil(A)` qui renvoie le plus petit entier ~n~ tel que ~H_n>A~. Donner ce que renvoient `seuil(5)` et `seuil(10)`.
4. On empile des livres identiques, de longueur ~1~, au bord d'une table, avec un seul livre par étage. On **admet** que la distance maximale entre le bord de la table et l'extrémité du livre du dessus, sans que la pile de ~n~ livres tombe, est ~H_n/2~. Combien de livres faut-il au minimum pour que cette distance dépasse la longueur d'un livre ? Et cinq longueurs de livre ?
