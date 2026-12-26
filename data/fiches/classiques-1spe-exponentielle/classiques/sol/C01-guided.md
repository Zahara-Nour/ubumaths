La proportion de carbone 14 suit une exponentielle décroissante : à intervalles de temps égaux, elle est multipliée par le même nombre. Pour remonter à l'âge, on cherche avec un programme.

1.
   a. Après ~5730~ ans, il reste la moitié du carbone 14 : $p(5730)=\dfrac{1}{2}$, soit **$e^{-5730\lambda}=\dfrac{1}{2}$**.
   b. Avec $\lambda=1.21\times10^{-4}$, on a $5730\lambda=0.69333$ et $e^{-0.69333}\approx0.4999$. L'écart à ~0.5~ est inférieur à ~0.001~ : cette valeur convient.

2.
   a. On utilise la relation $e^{a+b}=e^a\times e^b$ :

      $$\begin{align*} p(t+5730) &= e^{-\lambda(t+5730)} \\ &= e^{-\lambda t}\times e^{-5730\lambda} \\ &= \dfrac{1}{2}p(t) \end{align*}$$

      **Quel que soit le moment choisi, la proportion est divisée par ~2~ au bout de ~5730~ ans**, et pas seulement à partir de la mort.

   b. Pour tout entier naturel ~n~, la question a) avec ~t=5730n~ donne $u_{n+1}=p(5730n+5730)=\dfrac{1}{2}u_n$. La suite ~(u_n)~ est géométrique de raison $\dfrac{1}{2}$ et de premier terme $u_0=p(0)=1$ : **$u_n=\left(\dfrac{1}{2}\right)^n$**.

      ```courbe
      x: 0 ; 24000
      y: 0 ; 1.1
      grille: 5730 ; 0.25
      f(x) = e^(-0.000121*x)   bleu
      points: A(5730 ; 0.5), B(11460 ; 0.25), C(17190 ; 0.125)
      taille: moyenne
      description: Courbe décroissante de la proportion de carbone 14 en fonction du temps en années ; elle vaut 1 au départ, un demi en A après 5730 ans, un quart en B après 11460 ans, un huitième en C après 17190 ans.
      ```

3.
   a. La dérivée de $t\mapsto e^{at}$ est $t\mapsto ae^{at}$. Avec $a=-\lambda$, on obtient $p'(t)=-\lambda e^{-\lambda t}=-\lambda p(t)$. Comme $\lambda>0$ et $p(t)>0$, on a $p'(t)<0$ : **la fonction ~p~ est strictement décroissante**.
   b. La vitesse de variation $p'(t)$ est proportionnelle à $p(t)$. **La perte par an est donc proportionnelle à ce qui reste** : chaque année, elle est d'environ $1.21\times10^{-4}$ fois la quantité présente. Moins il reste de carbone 14, plus la perte est lente.
   c. Pour tout réel ~t>=0~ :

      $$p(t+100)=e^{-100\lambda}p(t)=e^{-0.0121}p(t)$$

      Or $e^{-0.0121}\approx0.988$, et ~1-0.988=0.012~. **On perd environ ~1.2~ % en un siècle.** Ce pourcentage ne dépend pas de ~t~ : il est le même pour tous les siècles.

4.
   a. On avance d'un an tant que la proportion reste strictement supérieure à ~r~.

      ```python
      from math import exp

      def age(r):
          t = 0
          while exp(-0.000121 * t) > r:
              t = t + 1
          return t
      ```

      `age(0.53)` renvoie `5247` : **la momie a environ ~5247~ ans**.

   b. La fonction ~p~ est strictement décroissante : avant la date cherchée, la proportion est strictement supérieure à ~53~ % ; après, elle est strictement inférieure. **Elle ne peut donc valoir ~53~ % qu'une seule fois.** Le programme montre que cet instant se situe entre ~5246~ et ~5247~ ans.

5. Plus la proportion est grande, plus la momie est récente. `age(0.54)` renvoie `5093` et `age(0.52)` renvoie `5405`. **La momie a entre ~5090~ et ~5410~ ans environ.** Une incertitude d'un point de pourcentage, en plus ou en moins, laisse donc une plage d'environ ~300~ ans : annoncer ~5247~ ans, à l'année près, n'aurait pas de sens.

6.
   a. $p(50000)=e^{-6.05}\approx0.0024$ : **il reste environ ~0.24~ %** du carbone 14. Une trace aussi faible est très difficile à mesurer : c'est à peu près la limite de la méthode.
   b. ~66~ millions d'années représentent plus de ~11500~ demi-vies : la proportion a été divisée par ~2~ plus de ~11500~ fois. Il ne reste plus rien de mesurable. **On ne peut pas dater un fossile de dinosaure au carbone 14.**
