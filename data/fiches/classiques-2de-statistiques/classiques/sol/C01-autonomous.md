L'idée : la moyenne partage la somme de toutes les valeurs, donc une seule valeur énorme la déplace beaucoup. La médiane ne dépend que du milieu de la série rangée.

1. **Avant.** La somme des neuf revenus est $18\,000$ €, donc la moyenne est $\dfrac{18\,000}{9}=2\,000$. La médiane est la cinquième valeur, $2\,000$. Un quart de ~9~ est ~2.25~ : $Q_1$ est la troisième valeur, $1\,600$. Les trois quarts de ~9~ sont ~6.75~ : $Q_3$ est la septième, $2\,300$. L'écart interquartile est $2\,300-1\,600=700$.

   **Après.** La somme est $10\,018\,000$, donc la moyenne est $\dfrac{10\,018\,000}{10}=1\,001\,800$. La médiane est la demi-somme de la cinquième et de la sixième valeur : $\dfrac{2\,000+2\,100}{2}=2\,050$. Un quart de ~10~ est ~2.5~ : $Q_1$ est la troisième valeur, $1\,600$. Les trois quarts de ~10~ sont ~7.5~ : $Q_3$ est la huitième, $2\,500$. L'écart interquartile est $2\,500-1\,600=900$.

   La calculatrice donne les écarts types, environ ~521~ € puis environ $2\,999\,400$ €. Voici tous les résultats, en euros.

   | | Avant | Après |
   | --- | --- | --- |
   | Moyenne | $2\,000$ | $1\,001\,800$ |
   | Écart type (valeur approchée) | $521$ | $2\,999\,400$ |
   | Médiane | $2\,000$ | $2\,050$ |
   | Écart interquartile | $700$ | $900$ |

   **La moyenne et l'écart type sont bouleversés. La médiane et l'écart interquartile changent peu.** Après l'arrivée, la moyenne ne décrit plus personne : neuf clients gagnent au plus $3\,000$ €.

2. La somme des dix revenus est $18\,000+x$.

   $$m(x)=\dfrac{18\,000+x}{10}=0.1x+1\,800$$

   On résout $m(x)=3\,000$ :

   $$\begin{align*} 0.1x+1\,800 &= 3\,000 \\ 0.1x &= 1\,200 \\ x &= 12\,000 \end{align*}$$

   **On a $m(x)=0.1x+1\,800$. La nouvelle moyenne est $3\,000$ € si la dixième personne gagne $12\,000$ €.**

3. Il y a ~10~ valeurs. La médiane est la demi-somme de la cinquième et de la sixième valeur de la série rangée. Par exemple, pour $x=1\,000$, elle est égale à $1\,900$, et pour $x=1\,900$, à $1\,950$. On distingue trois cas.

   **Si $x\leqslant1\,800$**, les valeurs du milieu sont $1\,800$ et $2\,000$. La médiane est $\dfrac{1\,800+2\,000}{2}=1\,900$.

   **Si $1\,800\leqslant x\leqslant2\,100$**, les valeurs du milieu sont ~x~ et $2\,000$. La médiane est $\dfrac{2\,000+x}{2}$. Or :

   $$\begin{align*} 3\,800\leqslant 2\,000+x &\leqslant 4\,100 \\ 1\,900\leqslant \dfrac{2\,000+x}{2} &\leqslant 2\,050 \end{align*}$$

   **Si $x\geqslant2\,100$**, les valeurs du milieu sont $2\,000$ et $2\,100$. La médiane est $\dfrac{2\,000+2\,100}{2}=2\,050$.

   **Dans tous les cas, la nouvelle médiane est dans $[1\,900\,;2\,050]$**, alors que la moyenne augmente toujours avec ~x~. Sur le graphique, la moyenne est en bleu, en trait plein. La médiane est en rouge, en pointillés.

   ```courbe
   x: 0 ; 4000
   y: 1700 ; 2300
   grille: 500 ; 100
   m(x) = 0.1*x+1800 sur [0 ; 4000]   bleu
   p(x) = 1900 sur [0 ; 1800]   rouge pointillé
   q(x) = 1000+0.5*x sur [1800 ; 2100]   rouge pointillé
   r(x) = 2050 sur [2100 ; 4000]   rouge pointillé
   taille: moyenne
   description: En bleu, la moyenne : un segment qui monte de 1800 à 2200 quand x va de 0 à 4000. En rouge pointillé, la médiane : elle vaut 1900 jusqu'à x = 1800, monte jusqu'à 2050 pour x = 2100, puis reste constante.
   ```

4. **Non, tous les clients ne peuvent pas gagner strictement moins que la moyenne.** Supposons que ce soit le cas pour ~N~ clients. En additionnant leurs revenus, on obtient une somme strictement inférieure à ~N~ fois la moyenne. Or, par définition, la somme est égale à ~N~ fois la moyenne. C'est impossible.

   **En revanche, tous les clients sauf un, c'est possible.** À la question 1), après l'arrivée de la dixième personne, neuf clients sur dix gagnent strictement moins que la moyenne.
