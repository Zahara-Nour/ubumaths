Dans le Grand Nord canadien, le lynx se nourrit surtout de lièvres d'Amérique. Les registres de fourrures de la Compagnie de la Baie d'Hudson montrent que les deux populations montent et descendent sur un cycle d'environ dix ans. Un modèle simple peut-il produire un tel cycle ?

Dans ce modèle, dont les coefficients sont inventés, ~u_n~ est le nombre de lièvres, en milliers, et ~v_n~ le nombre de lynx, en centaines, après ~n~ mois. On donne ~u_0=40~, ~v_0=10~ et, pour tout entier naturel ~n~ :

$$\begin{align*} u_{n+1} &= u_n+0.05u_n-0.005u_n\times v_n \\ v_{n+1} &= v_n-0.05v_n+0.001u_n\times v_n \end{align*}$$

1. Comprendre le modèle.
   a. On suppose qu'il n'y a pas de lynx : ~v_n=0~ pour tout ~n~. Quelle est la nature de la suite ~(u_n)~ ? Après combien de mois le nombre de lièvres a-t-il doublé ?
   b. On suppose qu'il n'y a pas de lièvres : ~u_n=0~ pour tout ~n~. Quelle est la nature de la suite ~(v_n)~ ? Quelle est sa limite ? Après combien de mois la moitié des lynx a-t-elle disparu ?
   c. Expliquer pourquoi le produit $u_n\times v_n$ apparaît dans les deux relations, avec un signe $-$ dans l'une et un signe $+$ dans l'autre.
2. Les variations. On revient aux deux populations ensemble.
   a. Calculer ~u_1~, ~v_1~, ~u_2~ et ~v_2~.
   b. Montrer que $u_{n+1}-u_n=0.005u_n(10-v_n)$ et que $v_{n+1}-v_n=0.001v_n(u_n-50)$.
   c. On suppose que ~u_n~ et ~v_n~ sont strictement positifs. À quelle condition le nombre de lièvres augmente-t-il entre les mois ~n~ et ~n+1~ ? Et le nombre de lynx ?
   d. Pour quelles populations de départ, toutes deux non nulles, les suites ~(u_n)~ et ~(v_n)~ sont-elles constantes ? C'est l'**équilibre**.
3. Raconter le cycle. On part d'un mois où il y a beaucoup de lièvres (~u_n~ dépasse ~50~) et peu de lynx (~v_n~ est inférieur à ~10~). À l'aide de la question 2) c), décrire ce qui se passe ensuite. Pourquoi le nombre de lynx atteint-il son maximum **après** celui des lièvres ?
4. Calculer les termes. Un **sommet** est un terme plus grand que le précédent et que le suivant.
   a. Écrire un programme Python qui construit les listes `U` et `V` des termes de rangs ~0~ à ~360~, puis affiche les rangs et les valeurs des sommets de `U`. Attention : $v_{n+1}$ se calcule avec ~u_n~, et non avec $u_{n+1}$.
   b. Un tel programme donne les sommets suivants.

      | Sommet | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- |
      | Mois (lièvres) | $67$ | $193$ | $320$ |
      | Lièvres $u_n$ | $62.5$ | $64.9$ | $67.7$ |
      | Mois (lynx) | $95$ | $221$ | $348$ |
      | Lynx $v_n$ | $12.6$ | $13.1$ | $13.7$ |

      Combien d'années dure un cycle ? Combien de mois sépare un sommet des lièvres du sommet des lynx qui le suit ?
   c. Sur ces ~360~ mois, les populations semblent-elles s'approcher de l'équilibre ?
5. Un second modèle. La nourriture des lièvres est maintenant limitée. La relation sur les lynx et les populations de départ ne changent pas, mais :

   $$u_{n+1}=u_n+0.05u_n\left(1-\dfrac{u_n}{100}\right)-0.005u_n\times v_n$$

   a. Montrer que $u_{n+1}-u_n=0.005u_n(10-0.1u_n-v_n)$. En déduire le nouvel équilibre, où les deux populations ne sont pas nulles.
   b. Voici les trois premiers sommets des lièvres. Quelle conjecture peut-on faire ? Est-elle démontrée ?

      | Sommet | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- |
      | Mois (lièvres) | $122$ | $310$ | $498$ |
      | Lièvres $u_n$ | $57.7$ | $50.8$ | $50.1$ |

   c. On double la nourriture : ~100~ est remplacé par ~200~ dans la relation. Déterminer l'équilibre. Quelle espèce en profite ?
