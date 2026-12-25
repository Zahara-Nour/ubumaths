Dans le Grand Nord canadien, le lynx se nourrit surtout de lièvres d'Amérique. Les registres de fourrures de la Compagnie de la Baie d'Hudson montrent que les deux populations montent et descendent sur un cycle d'environ dix ans. Un modèle simple peut-il produire un tel cycle ?

Dans ce modèle, dont les coefficients sont inventés, ~u_n~ est le nombre de lièvres, en milliers, et ~v_n~ le nombre de lynx, en centaines, après ~n~ mois. On donne ~u_0=40~, ~v_0=10~ et, pour tout entier naturel ~n~ :

$$\begin{align*} u_{n+1} &= u_n+0.05u_n-0.005u_n\times v_n \\ v_{n+1} &= v_n-0.05v_n+0.001u_n\times v_n \end{align*}$$

1. Expliquer le rôle de chaque terme de ces relations. Que deviendrait chaque espèce sans l'autre ? Préciser après combien de mois les lièvres seuls auraient doublé, et après combien de mois la moitié des lynx seuls aurait disparu.
2. On suppose que ~u_n~ et ~v_n~ sont strictement positifs. Étudier le signe de $u_{n+1}-u_n$ et celui de $v_{n+1}-v_n$. En déduire les populations de départ, non nulles, qui resteraient constantes : c'est l'**équilibre**. Expliquer aussi pourquoi les populations peuvent suivre un cycle, et pourquoi le maximum des lynx vient après celui des lièvres.
3. Un **sommet** est un terme plus grand que le précédent et que le suivant. Écrire un programme Python qui calcule les termes de rangs ~0~ à ~360~ et affiche les sommets des lièvres. Voici les résultats pour les deux espèces.

   | Sommet | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- |
   | Mois (lièvres) | $67$ | $193$ | $320$ |
   | Lièvres $u_n$ | $62.5$ | $64.9$ | $67.7$ |
   | Mois (lynx) | $95$ | $221$ | $348$ |
   | Lynx $v_n$ | $12.6$ | $13.1$ | $13.7$ |

   Décrire le cycle : durée, retard des lynx, évolution des sommets par rapport à l'équilibre.
4. La nourriture des lièvres est maintenant limitée. La relation sur les lynx et les populations de départ ne changent pas, mais :

   $$u_{n+1}=u_n+0.05u_n\left(1-\dfrac{u_n}{100}\right)-0.005u_n\times v_n$$

   Voici les trois premiers sommets des lièvres.

   | Sommet | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- |
   | Mois (lièvres) | $122$ | $310$ | $498$ |
   | Lièvres $u_n$ | $57.7$ | $50.8$ | $50.1$ |

   Déterminer le nouvel équilibre, puis proposer une conjecture. Que devient l'équilibre si l'on double la nourriture, en remplaçant ~100~ par ~200~ ? Quelle espèce en profite ?
