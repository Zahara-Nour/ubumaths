On remplace la courbe par sa tangente sur de petits pas : chaque ordonnée est alors la précédente multipliée par ~1+h~. On obtient une suite géométrique.

1. Pour ~h~ proche de ~0~, l'approximation linéaire donne $f(x+h)\approx f(x)+hf'(x)$. Comme ~f'(x)=f(x)~, on a $f(x+h)\approx(1+h)f(x)$. À chaque pas, l'ordonnée est donc multipliée par ~1+h~ : **~y_{k+1}=(1+h)y_k~**. La suite ~(y_k)~ est géométrique de raison ~1+h~ et ~y_0=f(0)=1~, donc **~y_k=(1+h)^k~**.

2. Avec ~h=0.5~, on multiplie chaque ordonnée par ~1.5~ :

   | $x_k$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
   | --- | --- | --- | --- | --- | --- |
   | $y_k$ | $1$ | $1.5$ | $2.25$ | $3.375$ | $5.0625$ |

   La ligne brisée est en bleu, la courbe de l'exponentielle en rouge.

   ```courbe
   x: 0 ; 2.4
   y: 0 ; 8
   grille: 0.5 ; 1
   f(x) = e^x   rouge   nom=\mathcal{C}
   données: (0 ; 1) ; (0.5 ; 1.5) ; (1 ; 2.25) ; (1.5 ; 3.375) ; (2 ; 5.0625)   bleu
   taille: moyenne
   description: La ligne brisée d'Euler de pas 0.5, en bleu, passe par (0 ; 1), (0.5 ; 1.5), (1 ; 2.25), (1.5 ; 3.375) et (2 ; 5.0625) ; elle reste sous la courbe de l'exponentielle, en rouge.
   ```

   **La ligne brisée est au-dessous de la courbe** : chaque segment garde la pente du début du pas, alors que la courbe monte de plus en plus vite, et le retard s'accumule. En ~x=2~, on obtient ~5.0625~ au lieu de $e^2\approx7.389$.

3. À chaque pas, l'abscisse augmente de ~h~ et l'ordonnée est multipliée par ~1+h~.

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

   Avec ~h=1/n~, l'abscisse ~1~ est atteinte après ~n~ pas, et l'ordonnée est alors **~(1+1/n)^n~** : c'est la valeur approchée de ~e~. On arrondit ; $e\approx2.7183$.

   | $n$ | $10$ | $100$ | $1000$ |
   | --- | --- | --- | --- |
   | $y_n$ | $2.5937$ | $2.7048$ | $2.7169$ |
   | $e-y_n$ | $0.1245$ | $0.0135$ | $0.0014$ |

   **Quand ~n~ est multiplié par ~10~, l'écart à ~e~ est à peu près divisé par ~10~.**

4. On recule : en remplaçant ~h~ par ~-h~, on a $f(x-h)\approx(1-h)f(x)$. En partant de ~f(0)=1~ et en reculant de ~n~ pas ~1/n~, on obtient $f(-1)\approx\left(1-\dfrac{1}{n}\right)^n$. Pour ~n=100~, on trouve $0.99^{100}\approx0.3660$, avec `euler(-0.01, 100)` par exemple ; or $\dfrac{1}{e}\approx0.3679$.

   Le produit des deux valeurs approchées est :

   $$\begin{align*} \left(1+\dfrac{1}{n}\right)^n\left(1-\dfrac{1}{n}\right)^n &= \left(\left(1+\dfrac{1}{n}\right)\left(1-\dfrac{1}{n}\right)\right)^n \\ &= \left(1-\dfrac{1}{n^2}\right)^n \end{align*}$$

   Il vaut environ ~0.990~ pour ~n=100~ et ~0.999~ pour ~n=1000~. Il semble se rapprocher de ~1~ : **on retrouve la propriété $\exp(1)\exp(-1)=1$**.
