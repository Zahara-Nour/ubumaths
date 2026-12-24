La proportion de carbone 14 suit une exponentielle décroissante : à intervalles de temps égaux, elle est multipliée par le même nombre. Pour remonter à l'âge, on cherche avec un programme.

1. Après ~5730~ ans, il reste la moitié du carbone 14 : **$e^{-5730\lambda}=\dfrac{1}{2}$**. Pour tout réel ~t>=0~ :

   $$\begin{align*} p(t+5730) &= e^{-\lambda t}\times e^{-5730\lambda} \\ &= \dfrac{1}{2}p(t) \end{align*}$$

   La proportion est divisée par ~2~ à chaque demi-vie. La suite de terme général $p(5730n)$ est donc géométrique de raison $\dfrac{1}{2}$ et de premier terme $p(0)=1$ : **au bout de ~n~ demi-vies, il reste $\left(\dfrac{1}{2}\right)^n$**.

   Avec $\lambda=1.21\times10^{-4}$, on a $5730\lambda=0.69333$ et $e^{-0.69333}\approx0.4999$. L'écart à ~0.5~ est inférieur à ~0.001~ : cette valeur convient.

2. La dérivée de $t\mapsto e^{at}$ est $t\mapsto ae^{at}$. Avec $a=-\lambda$, on obtient $p'(t)=-\lambda e^{-\lambda t}=-\lambda p(t)$. Comme $\lambda>0$ et $p(t)>0$, on a $p'(t)<0$ : **la fonction ~p~ est strictement décroissante**. L'égalité $p'(t)=-\lambda p(t)$ dit aussi que **la perte par an est proportionnelle à ce qui reste**.

   En un siècle, la proportion est multipliée par $e^{-100\lambda}=e^{-0.0121}\approx0.988$. Or ~1-0.988=0.012~ : **on perd environ ~1.2~ % par siècle**, quel que soit le siècle.

3. On avance d'un an tant que la proportion reste strictement supérieure à ~r~.

   ```python
   from math import exp

   def age(r):
       t = 0
       while exp(-0.000121 * t) > r:
           t = t + 1
       return t
   ```

   `age(0.53)` renvoie `5247` : **la momie a environ ~5247~ ans**. C'est le seul âge possible, car la fonction ~p~ est strictement décroissante : elle ne prend chaque valeur qu'une fois.

   Plus la proportion est grande, plus la momie est récente. `age(0.54)` renvoie `5093` et `age(0.52)` renvoie `5405`. **La momie a entre ~5090~ et ~5410~ ans environ**, soit une plage d'environ ~300~ ans.

4. $p(50000)=e^{-6.05}\approx0.0024$ : il ne reste qu'environ ~0.24~ % du carbone 14. Une trace aussi faible est très difficile à mesurer : **~50000~ ans, c'est à peu près la limite de la méthode**.

   ~66~ millions d'années représentent plus de ~11500~ demi-vies : la proportion a été divisée par ~2~ plus de ~11500~ fois. Il ne reste plus rien de mesurable. **On ne peut pas dater un fossile de dinosaure au carbone 14.**
