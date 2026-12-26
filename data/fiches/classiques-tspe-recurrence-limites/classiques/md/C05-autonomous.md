La suite de Fibonacci est définie par ~F_1=1~, ~F_2=1~ et, pour tout entier ~n>=1~, ~F_{n+2}=F_{n+1}+F_n~. Le **nombre d'or** est la solution positive de l'équation ~x^2=x+1~ ; on le note $\Phi$. On s'intéresse aux quotients de deux termes consécutifs. Pour tout entier ~n>=1~, on note :

$$q_n=\dfrac{F_{n+1}}{F_n}$$

On admet que tous les nombres ~F_n~ sont strictement positifs.

1. Donner la valeur exacte de $\Phi$. Montrer que, pour tout entier ~n>=1~, $q_n\geqslant1$ et $q_{n+1}=1+\dfrac{1}{q_n}$. En déduire que, si la suite ~(q_n)~ converge, alors sa limite est $\Phi$. Cela suffit-il pour affirmer qu'elle converge ?
2. Montrer que, pour tout entier ~n>=1~, $\left|q_{n+1}-\Phi\right|\leqslant\dfrac{1}{\Phi}\times\left|q_n-\Phi\right|$. En déduire que, pour tout entier ~n>=1~, $\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$, puis conclure.
3. Montrer que $\Phi$ est toujours strictement compris entre deux quotients consécutifs. Encadrer $\Phi$ par les fractions ~q_9~ et ~q_{10}~.
4. À partir de quel rang la question 2) garantit-elle que ~q_n~ est une valeur approchée de $\Phi$ à $10^{-6}$ près ? Trouver avec un programme Python le premier rang où cette précision est atteinte, puis comparer.
