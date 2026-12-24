On cherche une fonction ~f~, dérivable sur $\mathbb{R}$, telle que ~f(0)=1~ et, pour tout réel ~x~, ~f'(x)=f(x)~. On admet qu'elle existe : c'est la fonction exponentielle. La **méthode d'Euler** en construit des valeurs approchées sans aucune formule : on avance par petits pas ~h~ et, à chaque pas, on remplace la courbe par sa tangente.

1. L'idée.
   a. Pour ~h~ proche de ~0~, rappeler l'approximation de ~f(x+h)~ à l'aide de ~f(x)~ et de ~f'(x)~. En déduire que $f(x+h)\approx(1+h)f(x)$.
   b. On pose ~x_0=0~, ~y_0=1~ et, pour tout entier naturel ~k~, ~x_{k+1}=x_k+h~ et ~y_{k+1}=(1+h)y_k~. Que représente ~y_k~ ? Quelle est la nature de la suite ~(y_k)~ ? Exprimer ~x_k~ et ~y_k~ en fonction de ~k~ et de ~h~.
2. On choisit le pas ~h=0.5~.
   a. Calculer les coordonnées des points obtenus, de ~x_0=0~ à ~x_4=2~.
   b. Placer ces points dans un repère, puis les relier par des segments.
   c. Comparer ~y_4~ à la valeur de ~e^2~ donnée par la calculatrice. Sur ~x>0~, la ligne brisée est-elle au-dessus ou au-dessous de la courbe de l'exponentielle ? Expliquer en une phrase, à l'aide des pentes.
3. La fonction `euler` renvoie la liste des abscisses et la liste des ordonnées des points obtenus après ~n~ pas ~h~.

   ```python
   def euler(h, n):
       x = 0
       y = 1
       X = [x]
       Y = [y]
       for k in range(n):
           x = .........
           y = .........
           X.append(x)
           Y.append(y)
       return X, Y
   ```

   a. Compléter les pointillés. Que renvoie `euler(0.5, 4)` ?
   b. On prend ~h=1/n~, avec ~n~ entier non nul. Montrer que l'ordonnée obtenue en ~x=1~ est ~(1+1/n)^n~.
   c. Calculer cette ordonnée pour ~n=10~, ~n=100~ et ~n=1000~, puis son écart à ~e~. Comment cet écart évolue-t-il quand ~n~ est multiplié par ~10~ ?
4. Vers la gauche.
   a. Montrer que, pour ~h~ proche de ~0~, $f(x-h)\approx(1-h)f(x)$. En déduire que ~(1-1/n)^n~ est une valeur approchée de ~f(-1)~.
   b. Calculer cette valeur pour ~n=100~ et la comparer à ~1/e~.
   c. Montrer que $\left(1+\dfrac{1}{n}\right)^n\left(1-\dfrac{1}{n}\right)^n=\left(1-\dfrac{1}{n^2}\right)^n$. Calculer ce nombre pour ~n=100~ et ~n=1000~. De quelle propriété de l'exponentielle se rapproche-t-on ?
