Pour tout entier ~n>=1~, on additionne les inverses des ~n~ premiers entiers :

$$H_n=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$$

Les nombres ajoutés deviennent aussi petits qu'on veut. La somme reste-t-elle pour autant en dessous d'un certain nombre ?

1. Premiers termes.
   a. Calculer ~H_1~, ~H_2~, ~H_3~ et ~H_4~ sous forme de fractions irréductibles.
   b. Exprimer ~H_{n+1}-H_n~ en fonction de ~n~ et en déduire le sens de variation de la suite ~(H_n)~.
2. Une somme qui dépasse tout nombre.
   a. Combien de termes la somme ~H_{2n}-H_n~ contient-elle ? En comparant chacun d'eux au plus petit, démontrer que, pour tout entier ~n>=1~ :

      $$H_{2n}-H_n\geqslant\dfrac{1}{2}$$

   b. En appliquant cette inégalité à ~n=1~, puis ~n=2~, ~n=4~, ~n=8~…, démontrer de proche en proche que, pour tout entier naturel ~k~ :

      $$H_{2^k}\geqslant1+\dfrac{k}{2}$$

   c. En déduire un entier ~n~ pour lequel on est sûr que ~H_n>=10~. Expliquer pourquoi ~H_n~ finit par dépasser n'importe quel nombre.
3. La fonction Python `seuil(A)` doit renvoyer le plus petit entier ~n~ tel que ~H_n>A~. Compléter les pointillés, puis exécuter `seuil(5)` et `seuil(10)`.

   ```python
   def seuil(A):
       n = 1
       h = 1
       while ............ :
           n = n + 1
           h = ............
       return n
   ```

4. On empile des livres identiques, de longueur ~1~, au bord d'une table, avec un seul livre par étage. Le **débord** est la distance entre le bord de la table et l'extrémité du livre du dessus.

   ```figure
   fenetre: -1.7 ; 1.4 ; -0.75 ; 1.15
   description: Trois livres empilés au bord d'une table, chacun dépassant celui du dessous ; une double flèche marque le débord, du bord de la table à l'extrémité du livre du dessus.
   ---
   T1 = point(-1.6, 0, visible=faux)
   T2 = point(0, 0, visible=faux)
   T3 = point(0, -0.65, visible=faux)
   T4 = point(-1.6, -0.65, visible=faux)
   polygone(T1, T2, T3, T4, couleur="gris", remplissage="gris")
   A1 = point(-0.8333, 0, visible=faux)
   A2 = point(0.1667, 0, visible=faux)
   A3 = point(0.1667, 0.2, visible=faux)
   A4 = point(-0.8333, 0.2, visible=faux)
   polygone(A1, A2, A3, A4, couleur="bleu", remplissage="bleu")
   B1 = point(-0.5833, 0.2, visible=faux)
   B2 = point(0.4167, 0.2, visible=faux)
   B3 = point(0.4167, 0.4, visible=faux)
   B4 = point(-0.5833, 0.4, visible=faux)
   polygone(B1, B2, B3, B4, couleur="bleu", remplissage="bleu")
   C1 = point(-0.0833, 0.4, visible=faux)
   C2 = point(0.9167, 0.4, visible=faux)
   C3 = point(0.9167, 0.6, visible=faux)
   C4 = point(-0.0833, 0.6, visible=faux)
   polygone(C1, C2, C3, C4, couleur="bleu", remplissage="bleu")
   D1 = point(0.9167, -0.4, visible=faux)
   D2 = point(0, -0.3, visible=faux)
   D3 = point(0.9167, -0.3, visible=faux)
   segment(D1, C2, couleur="orange", trait="tirets")
   segment(D2, D3, couleur="orange")
   texte(0.46, -0.5, "débord", couleur="orange")
   texte(-0.8, -0.35, "table", couleur="noir")
   texte(0.4167, 0.78, "longueur 1", couleur="bleu")
   ```

   On **admet** que le plus grand débord possible avec ~n~ livres, sans que la pile tombe, est égal à ~H_n/2~. Combien de livres faut-il au minimum pour que le débord dépasse la longueur d'un livre ? Et pour qu'il dépasse cinq longueurs de livre ?
