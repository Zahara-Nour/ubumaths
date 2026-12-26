La suite de Fibonacci est définie par ~F_1=1~, ~F_2=1~ et, pour tout entier ~n>=1~, ~F_{n+2}=F_{n+1}+F_n~. On s'intéresse aux quotients de deux termes consécutifs. Pour tout entier ~n>=1~, on note :

$$q_n=\dfrac{F_{n+1}}{F_n}$$

1. Les quotients.
   a. Calculer ~q_1~, ~q_2~, ~q_3~, ~q_4~ et ~q_5~.
   b. Démontrer par récurrence que, pour tout entier ~n>=1~, les nombres ~F_n~ et ~F_{n+1}~ sont strictement positifs. Cela justifie que ~q_n~ existe.
   c. Montrer que la suite ~(F_n)~ est croissante. En déduire que, pour tout entier ~n>=1~, $q_n\geqslant1$.
2. Une seule limite possible.
   a. Montrer que, pour tout entier ~n>=1~, $q_{n+1}=1+\dfrac{1}{q_n}$.
   b. On suppose que la suite ~(q_n)~ converge vers un réel $\ell$. Montrer que $\ell\geqslant1$, puis que $\ell^2=\ell+1$.
   c. En déduire que $\ell=\dfrac{1+\sqrt{5}}{2}$. Ce nombre s'appelle le **nombre d'or** ; on le note $\Phi$.
   d. A-t-on démontré que la suite ~(q_n)~ converge ?
3. La convergence.
   a. Justifier que $\Phi=1+\dfrac{1}{\Phi}$. En déduire que, pour tout entier ~n>=1~ :

      $$q_{n+1}-\Phi=\dfrac{\Phi-q_n}{\Phi\times q_n}$$

   b. En déduire que, pour tout entier ~n>=1~, $\left|q_{n+1}-\Phi\right|\leqslant\dfrac{1}{\Phi}\times\left|q_n-\Phi\right|$.
   c. Vérifier que $\left|q_1-\Phi\right|=\dfrac{1}{\Phi}$. Démontrer par récurrence que, pour tout entier ~n>=1~ :

      $$\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$$

   d. Conclure.
4. De part et d'autre.
   a. À l'aide de la question 3) a), montrer que $\Phi$ est toujours strictement compris entre deux quotients consécutifs.
   b. Calculer ~q_9~ et ~q_{10}~ sous forme de fractions. En déduire un encadrement de $\Phi$ et son amplitude.
5. La précision $10^{-6}$.
   a. À l'aide de la calculatrice et de la question 3) c), trouver un rang à partir duquel on est certain que ~q_n~ est une valeur approchée de $\Phi$ à $10^{-6}$ près.
   b. Écrire un programme Python qui affiche le premier entier ~n~ tel que $\left|q_n-\Phi\right|\leqslant10^{-6}$. Comparer avec la question précédente.
