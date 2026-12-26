On note, jour après jour, un relevé qui se stabilise autour d'une valeur. La moyenne de tous les relevés se stabilise-t-elle autour de la même valeur, malgré les premiers jours ? Ernesto Cesàro a donné son nom à la réponse.

À partir d'une suite ~(u_n)~ définie pour ~n>=1~, on construit la suite ~(c_n)~ des **moyennes** de ses premiers termes. Pour tout entier ~n>=1~ :

$$c_n=\dfrac{u_1+u_2+\ldots+u_n}{n}$$

1. **Deux exemples.**
   a. On prend $u_n=\dfrac{1}{n}$. Calculer ~c_1~, ~c_2~, ~c_3~ et ~c_4~ sous forme de fractions irréductibles.
   b. On prend ~u_n=(-1)^n~. Calculer ~c_1~, ~c_2~, ~c_3~ et ~c_4~. Exprimer ensuite ~c_n~ selon que ~n~ est pair ou impair, et démontrer que ~(c_n)~ converge vers ~0~.
   c. Si la suite des moyennes ~(c_n)~ converge, la suite ~(u_n)~ converge-t-elle forcément ?
2. **Deux outils.** La démonstration utilise deux idées.

   **Premier outil : la limite ~0~ avec une valeur absolue.** On note $\epsilon$ (lettre grecque « epsilon ») un nombre strictement positif, aussi petit qu'on veut. Dire que ~u_n~ appartient à l'intervalle $]-\epsilon\,;\epsilon[$ revient à dire que $|u_n|<\epsilon$. Donc ~(u_n)~ a pour limite ~0~ lorsque, pour tout nombre $\epsilon>0$, on a $|u_n|<\epsilon$ à partir d'un certain rang.

   **Second outil : l'inégalité triangulaire.** Pour tous réels ~a~ et ~b~, $|a+b|\leqslant|a|+|b|$. En l'appliquant plusieurs fois, on obtient la même chose pour une somme de ~n~ termes : la valeur absolue d'une somme est inférieure ou égale à la somme des valeurs absolues.

   $$|x_1+x_2+\ldots+x_n|\leqslant|x_1|+|x_2|+\ldots+|x_n|$$

   a. Premier outil, pour s'entraîner : on prend $u_n=\dfrac{1}{n}$ et $\epsilon=0.01$. À partir de quel rang a-t-on $|u_n|<\epsilon$ ? Et $|u_n|<\dfrac{\epsilon}{2}$ ?
   b. Second outil, pour s'entraîner : vérifier l'inégalité triangulaire avec les trois nombres ~3~, ~-5~ et ~1~.
3. **Le théorème quand la limite est ~0~.** On suppose que la suite ~(u_n)~ a pour limite ~0~. On veut démontrer que ~(c_n)~ a aussi pour limite ~0~. On choisit un nombre $\epsilon>0$ quelconque.
   a. Justifier qu'il existe un entier ~N>=1~ tel que $|u_n|<\dfrac{\epsilon}{2}$ pour tout entier ~n>N~.
   b. On pose $A=|u_1|+|u_2|+\ldots+|u_N|$. Pour ~n>N~, on sépare la somme en deux paquets : les ~N~ premiers termes, puis les ~n-N~ suivants. Démontrer que :

      $$|c_n|\leqslant\dfrac{A}{n}+\dfrac{n-N}{n}\times\dfrac{\epsilon}{2}$$

      En déduire que $|c_n|\leqslant\dfrac{A}{n}+\dfrac{\epsilon}{2}$.
   c. Le nombre ~A~ ne dépend pas de ~n~. En déduire que $\dfrac{A}{n}<\dfrac{\epsilon}{2}$ à partir d'un certain rang, puis conclure.
4. **Le cas général.** On suppose que la suite ~(u_n)~ converge vers un réel $\ell$. En appliquant la question 3) à la suite de terme général $u_n-\ell$, démontrer le **théorème de Cesàro** : la suite des moyennes ~(c_n)~ converge aussi vers $\ell$.
5. **Une conséquence.** Soit ~(x_n)~ une suite définie à partir du rang ~0~, telle que $\lim\limits_{n \to +\infty} (x_{n+1}-x_n)=\ell$. Pour tout entier ~n>=1~, on pose ~u_n=x_n-x_{n-1}~.
   a. Simplifier la somme $u_1+u_2+\ldots+u_n$.
   b. En déduire que $\lim\limits_{n \to +\infty} \dfrac{x_n}{n}=\ell$.
6. **À quelle vitesse une suite tend-elle vers ~0~ ?** On considère la suite ~(y_n)~ définie par ~y_0=1~ et, pour tout entier naturel ~n~ :

   $$y_{n+1}=\dfrac{y_n}{1+y_n+y_n^2}$$

   a. Démontrer par récurrence que ~y_n>0~ pour tout entier naturel ~n~, puis que la suite ~(y_n)~ est décroissante.
   b. En déduire que la suite ~(y_n)~ converge vers un réel ~L~, et démontrer que ~L=0~. On pourra écrire la relation de récurrence sans quotient.
   c. Démontrer que $\dfrac{1}{y_{n+1}}-\dfrac{1}{y_n}=1+y_n$.
   d. En appliquant la question 5) à la suite de terme général $x_n=\dfrac{1}{y_n}$, démontrer que $\lim\limits_{n \to +\infty} n\times y_n=1$.
   e. Compléter la fonction Python `produit(n)`, qui renvoie une valeur approchée de $n\times y_n$. L'exécuter pour ~n=10~, ~n=100~ et ~n=1000~, et commenter.

      ```python
      def produit(n):
          y = 1
          for k in range(n):
              y = ............
          return n * y
      ```
