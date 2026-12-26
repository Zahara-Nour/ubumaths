Au printemps, des maraîchers décident de la quantité à planter d'après le prix de l'**année précédente**. Toute la récolte est ensuite vendue, et le prix s'ajuste pour que la quantité demandée soit égale à la quantité offerte. Ce prix finit-il par se stabiliser ?

On étudie un modèle. Pour tout entier naturel ~n~, on note ~p_n~ le prix d'une caisse de légumes, en euros, l'année ~n~. On donne ~p_0=2~. Pour tout entier ~n>=1~, les quantités de l'année ~n~, en milliers de caisses, sont :

- quantité demandée : $120-5p_n$ ;
- quantité offerte : $4p_{n-1}+12$.

1. Montrer que, pour tout entier naturel ~n~, $p_{n+1}=-0.8p_n+21.6$. Construire les premiers termes de la suite à l'aide des droites d'équations $y=-0.8x+21.6$ et $y=x$, puis conjecturer l'évolution du prix.
2. On appelle prix d'équilibre le nombre ~c~ tel que la suite constante égale à ~c~ vérifie cette relation. Déterminer ~c~, puis étudier la suite de terme général $v_n=p_n-c$ pour démontrer la conjecture.
3. À partir de quelle année l'écart entre le prix et le prix d'équilibre reste-t-il inférieur ou égal à ~0.10~ € ? On pourra écrire un programme.
4. La demande ne change pas, mais les producteurs deviennent plus réactifs. Étudier l'évolution du prix quand la quantité offerte est $6p_{n-1}-12$ avec ~p_0=11~, puis quand elle est $5p_{n-1}$ avec ~p_0=2~. Le modèle garde-t-il un sens ? Dans quel cas le prix se stabilise-t-il ?
