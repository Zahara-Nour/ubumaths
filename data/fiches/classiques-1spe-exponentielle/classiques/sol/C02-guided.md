On remplace la courbe par sa tangente sur de petits pas : chaque ordonnée est alors la précédente multipliée par ~1+h~. On obtient une suite géométrique.

1.
   a. Pour ~h~ proche de ~0~, l'approximation linéaire donne $f(x+h)\approx f(x)+hf'(x)$. Comme ~f'(x)=f(x)~ :

      $$\begin{align*} f(x+h) &\approx f(x)+hf(x) \\ &\approx(1+h)f(x) \end{align*}$$

   b. On a ~y_0=1=f(0)~. À chaque pas, l'abscisse augmente de ~h~ et l'ordonnée est multipliée par ~1+h~, comme dans la question a). Donc **~y_k~ est une valeur approchée de ~f(x_k)~**.

      La suite ~(y_k)~ est géométrique de raison ~1+h~ et de premier terme ~1~ : **~y_k=(1+h)^k~**. La suite ~(x_k)~ est arithmétique de raison ~h~ et de premier terme ~0~ : **~x_k=kh~**.

2.
   a. Avec ~h=0.5~, on multiplie chaque ordonnée par ~1.5~ :

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $x_k$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
      | $y_k$ | $1$ | $1.5$ | $2.25$ | $3.375$ | $5.0625$ |

   b. La ligne brisée est en bleu ; la courbe de l'exponentielle, en rouge, sert à la question c).

      ```courbe
      x: 0 ; 2.4
      y: 0 ; 8
      grille: 0.5 ; 1
      f(x) = e^x   rouge   nom=\mathcal{C}
      données: (0 ; 1) ; (0.5 ; 1.5) ; (1 ; 2.25) ; (1.5 ; 3.375) ; (2 ; 5.0625)   bleu
      taille: moyenne
      description: La ligne brisée d'Euler de pas 0.5, en bleu, passe par (0 ; 1), (0.5 ; 1.5), (1 ; 2.25), (1.5 ; 3.375) et (2 ; 5.0625) ; elle reste sous la courbe de l'exponentielle, en rouge.
      ```

   c. La calculatrice donne $e^2\approx7.389$, alors que ~y_4=5.0625~ : la valeur approchée est nettement trop petite. **La ligne brisée est au-dessous de la courbe** : chaque segment garde la pente du début du pas, alors que la courbe monte de plus en plus vite, et le retard s'accumule.

3.
   a. À chaque pas, l'abscisse augmente de ~h~ et l'ordonnée est multipliée par ~1+h~.

      ```python
      def euler(h, n):
          x = 0
          y = 1
          X = [x]
          Y = [y]
          for k in range(n):
              x = x + h
              y = (1 + h) * y
              X.append(x)
              Y.append(y)
          return X, Y
      ```

      `euler(0.5, 4)` renvoie les deux lignes du tableau de la question 2) a) : les abscisses ~0~ ; ~0.5~ ; ~1~ ; ~1.5~ ; ~2~ et les ordonnées ~1~ ; ~1.5~ ; ~2.25~ ; ~3.375~ ; ~5.0625~.

   b. Avec ~h=1/n~, on a ~x_n=n*1/n=1~ : l'abscisse ~1~ est atteinte après ~n~ pas. L'ordonnée est alors ~y_n=(1+h)^n=(1+1/n)^n~.

   c. On arrondit les valeurs, obtenues par exemple avec `euler(0.01, 100)` pour ~n=100~ ; $e\approx2.7183$.

      | $n$ | $10$ | $100$ | $1000$ |
      | --- | --- | --- | --- |
      | $y_n$ | $2.5937$ | $2.7048$ | $2.7169$ |
      | $e-y_n$ | $0.1245$ | $0.0135$ | $0.0014$ |

      **Quand ~n~ est multiplié par ~10~, l'écart à ~e~ est à peu près divisé par ~10~.**

4.
   a. On remplace ~h~ par ~-h~ dans l'approximation de la question 1) a) : $f(x-h)\approx(1-h)f(x)$. Reculer d'un pas ~h~ revient donc à multiplier l'ordonnée par ~1-h~. En partant de ~f(0)=1~ et en reculant de ~n~ pas ~1/n~, on arrive en ~x=-1~ avec l'ordonnée ~(1-1/n)^n~ : c'est une valeur approchée de ~f(-1)~.

   b. Pour ~n=100~, $0.99^{100}\approx0.3660$. Or $\dfrac{1}{e}\approx0.3679$ : l'écart est d'environ ~0.002~. On obtient la même valeur avec `euler(-0.01, 100)`.

   c. Le produit de deux puissances de même exposant ~n~ est la puissance ~n~ du produit :

      $$\begin{align*} \left(1+\dfrac{1}{n}\right)^n\left(1-\dfrac{1}{n}\right)^n &= \left(\left(1+\dfrac{1}{n}\right)\left(1-\dfrac{1}{n}\right)\right)^n \\ &= \left(1-\dfrac{1}{n^2}\right)^n \end{align*}$$

      On trouve environ ~0.990~ pour ~n=100~ et ~0.999~ pour ~n=1000~. Ce produit semble se rapprocher de ~1~ : **on retrouve la propriété $\exp(1)\exp(-1)=1$**.
