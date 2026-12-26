The idea: demand falls when the price rises, and supply grows when the price rises. The two lines cross at one point: there, customers want to buy exactly what growers want to sell.

1.
   a. We know that ~f(4)=800~ and ~f(7)=500~. The gradient is:

      $$\dfrac{500-800}{7-4}=\dfrac{-300}{3}=-100$$

   b. So ~f(x)=-100x+b~, where ~b~ is a number to be found. Since ~f(4)=800~:

      $$\begin{align*} -100\times4+b &= 800 \\ b &= 1\,200 \end{align*}$$

      **We obtain $f(x)=1\,200-100x$.** Check: $f(7)=1\,200-700=500$.

   c. The gradient is $-100$. **When the price goes up by ~1~ €, customers want ~100~ kg less.**

      Moreover, $f(12)=1\,200-100\times12=0$. **At ~12~ € per kilogram, nobody buys strawberries any more.**

2.
   a. The gradient of ~g~ is ~200~, a positive number. **The function ~g~ is increasing.** This is reasonable: the higher the price, the more worthwhile it is for growers to sell strawberries.
   b. Two points are enough for each line. For ~f~, we take $(4\,;800)$ and $(12\,;0)$. For ~g~, we take $(2\,;100)$ and $(6\,;900)$.

      ```courbe
      x: 0 ; 15
      y: 0 ; 1300
      grille: 1 ; 100
      axes: x = price (€) ; y = quantity (kg)
      f(x) = 1200-100*x sur [2 ; 12]   bleu   nom=f
      g(x) = 200*x-300 sur [2 ; 8]   orange   nom=g
      points: E(5 ; 700)
      taille: moyenne
      description: The line of the demand f goes down from (2 ; 1000) to (12 ; 0). The line of the supply g goes up from (2 ; 100) to (8 ; 1300). They cross at the point E(5 ; 700).
      ```

      **We read that the lines cross at the point $E(5\,;700)$.** Economists often draw this graph with the price on the vertical axis. Here we keep ~x~ on the horizontal axis, as usual in mathematics.

   c. We look for the price at which demand is equal to supply:

      $$\begin{align*} 1\,200-100x &= 200x-300 \\ 1\,500 &= 300x \\ x &= 5 \end{align*}$$

      The quantity is ~g(5)=200*5-300=700~. Demand gives the same result: $f(5)=1\,200-500=700$.

      **The equilibrium price is ~5~ € per kilogram, and ~700~ kg are sold each day.** At this price, every customer is served and no strawberries are left on the stalls.

3.
   a. $f(3)=1\,200-300=900$ and ~g(3)=600-300=300~. Customers want ~900~ kg, but there are only ~300~ kg for sale. Now ~900-300=600~. **There is a shortage of ~600~ kg of strawberries.** Some customers are willing to pay more to get some: **the price is more likely to go up**.
   b. $f(7)=1\,200-700=500$ and $g(7)=1\,400-300=1\,100$. Now $1\,100-500=600$. **There is a surplus of ~600~ kg of unsold strawberries.** To sell them, growers have to lower their price: **the price is more likely to go down**.

      In both cases, the price moves towards ~5~ €.

   c. The law stops the price from rising to ~5~ €. At ~4~ €, the demand is ~800~ kg and the supply is ~g(4)=800-300=500~ kg. Now ~800-500=300~. **Every day, ~300~ kg of strawberries are missing: this is a shortage.** Strawberries are cheaper, but not all customers can buy as many as they want.

4.
   a. We take ~300~ away from the supply: ~h(x)=200x-300-300=200x-600~. We look for the new equilibrium:

      $$\begin{align*} 1\,200-100x &= 200x-600 \\ 1\,800 &= 300x \\ x &= 6 \end{align*}$$

      The quantity is ~h(6)=200*6-600=600~. **The new equilibrium price is ~6~ €, and ~600~ kg are sold each day.**

   b. The quantity sold goes from ~700~ kg to ~600~ kg. **It goes down by only ~100~ kg.**

      If the price had stayed at ~5~ €, supply would have fallen to $h(5)=1\,000-600=400$ kg. But the price went up by ~1~ €. Growers then offered ~200~ kg more, which does make ~600~ kg. **The rise in price brought back part of the supply.**

5.
   a. We replace ~x~ with ~x-3~ in the expression for ~g~:

      $$\begin{align*} k(x) &= 200(x-3)-300 \\ &= 200x-600-300 \\ &= 200x-900 \end{align*}$$

      We look for the new equilibrium:

      $$\begin{align*} 1\,200-100x &= 200x-900 \\ 2\,100 &= 300x \\ x &= 7 \end{align*}$$

      The quantity is $k(7)=1\,400-900=500$. **With the tax, the customer pays ~7~ € per kilogram, and ~500~ kg are sold each day.**

      ```courbe
      x: 0 ; 15
      y: 0 ; 1300
      grille: 1 ; 100
      axes: x = price (€) ; y = quantity (kg)
      f(x) = 1200-100*x sur [2 ; 12]   bleu   nom=f
      g(x) = 200*x-300 sur [2 ; 8]   orange   nom=g
      k(x) = 200*x-900 sur [5 ; 11]   violet pointillé   nom=k
      points: E(5 ; 700), T(7 ; 500)
      taille: moyenne
      description: The line of the demand f goes down. The lines of the supply without tax, g, and with tax, k, go up and are parallel. The line of k is dotted, 3 units to the right of the line of g. The lines of f and g cross at E(5 ; 700), the lines of f and k at T(7 ; 500).
      ```

      On the graph, the supply line has moved ~3~ units to the right. The equilibrium point goes from ~E~ to ~T~: its horizontal coordinate increases by only ~2~.

   b. The customer used to pay ~5~ € and now pays ~7~ €: **~2~ € more**. The seller used to receive ~5~ €. The seller now receives ~7-3=4~ euros: **~1~ € less**.

      Together this makes the ~3~ € of tax: ~2+1=3~. **The tax is taken from the seller, but the customer bears the larger share of it: two thirds.** The seller was able to raise the price, because customers do not cut down their purchases much when the price rises.

   c. The government receives ~3~ € for each of the ~500~ kg sold, and $3\times500=1\,500$. **The tax brings in $1\,500$ € per day.**
