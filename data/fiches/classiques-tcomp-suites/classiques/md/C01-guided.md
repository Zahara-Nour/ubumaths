Au printemps, des maraîchers décident de la quantité à planter d'après le prix de l'**année précédente**. Toute la récolte est ensuite vendue, et le prix s'ajuste pour que la quantité demandée soit égale à la quantité offerte. Ce prix finit-il par se stabiliser ?

On étudie un modèle. Pour tout entier naturel ~n~, on note ~p_n~ le prix d'une caisse de légumes, en euros, l'année ~n~. On donne ~p_0=2~. Pour tout entier ~n>=1~, les quantités de l'année ~n~, en milliers de caisses, sont :

- quantité demandée : $120-5p_n$ ;
- quantité offerte : $4p_{n-1}+12$.

1. Les premières années.
   a. Justifier que, pour tout entier naturel ~n~, $120-5p_{n+1}=4p_n+12$. En déduire que $p_{n+1}=-0.8p_n+21.6$.
   b. Calculer ~p_1~, ~p_2~, ~p_3~ et ~p_4~. La suite ~(p_n)~ est-elle croissante ? décroissante ?
2. Le prix d'équilibre.
   a. Déterminer le nombre ~c~ tel que $c=-0.8c+21.6$.
   b. Calculer la quantité demandée et la quantité offerte quand le prix reste égal à ~c~ d'une année à l'autre. Expliquer le nom « prix d'équilibre ».
3. La toile d'araignée. On a tracé les droites d'équations $y=-0.8x+21.6$ et $y=x$.

   ```courbe
   x: 0 ; 25
   y: 0 ; 25
   grille: 5 ; 5
   repere: orthonormé
   taille: grande
   f(x) = -0.8*x + 21.6   bleu
   g(x) = x   vert pointillé
   description: Deux droites dans un repère orthonormé. La droite d'équation y = -0.8x + 21.6, en trait plein, descend. La droite d'équation y = x, en pointillés, monte.
   ```

   a. Placer ~p_0~ sur l'axe des abscisses, puis construire ~p_1~, ~p_2~, ~p_3~ et ~p_4~ à l'aide des deux droites.
   b. Quelle conjecture peut-on faire sur le prix lorsque ~n~ devient grand ?
4. La limite. Pour tout entier naturel ~n~, on pose $v_n=p_n-c$, où ~c~ est le prix d'équilibre.
   a. Montrer que la suite ~(v_n)~ est géométrique. Préciser sa raison et son premier terme.
   b. Exprimer ~v_n~, puis ~p_n~, en fonction de ~n~.
   c. En distinguant ~n~ pair et ~n~ impair, montrer que $-10\times0.8^n\leqslant v_n\leqslant10\times0.8^n$.
   d. En déduire la limite de la suite ~(v_n)~, puis celle de la suite ~(p_n)~.
5. Écrire un programme Python qui affiche le premier entier ~n~ pour lequel l'écart entre ~p_n~ et ~c~ est inférieur ou égal à ~0.10~ €. L'écart reste-t-il ensuite inférieur à ~0.10~ € ?
6. Des producteurs plus réactifs. La demande ne change pas.
   a. La quantité offerte devient $6p_{n-1}-12$, et ~p_0=11~. On admet que le prix d'équilibre ~c~ est le même et que, pour tout entier naturel ~n~, $p_n=c-(-1.2)^n$. Calculer ~p_1~, ~p_2~, ~p_3~ et une valeur approchée de ~p_{14}~. Que devient l'écart avec le prix d'équilibre ? Que penser du modèle ?
   b. La quantité offerte devient $5p_{n-1}$, et ~p_0=2~. Montrer que $p_{n+1}=24-p_n$ pour tout entier naturel ~n~. Décrire l'évolution du prix.
   c. Dans les trois cas, comparer le coefficient du prix dans l'offre (~4~, ~5~ ou ~6~) au nombre ~5~ de la demande. Quand le prix se stabilise-t-il ?
