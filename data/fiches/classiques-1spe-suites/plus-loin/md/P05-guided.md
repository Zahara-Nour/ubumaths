La **suite de Fibonacci** est définie par $F_0=0$, $F_1=1$ et, pour tout entier naturel ~n~ :

$$F_{n+2}=F_{n+1}+F_n$$

Chaque terme est la somme des deux précédents. Pour calculer $F_{30}$, il semble donc falloir tous les termes d'avant. On cherche ici une formule directe.

L'idée est de chercher d'autres suites, plus simples, qui vérifient la même relation, notée $(R)$ :

$$w_{n+2}=w_{n+1}+w_n$$

1. Deux suites géométriques.
   a. Résoudre dans $\mathbb{R}$ l'équation ~x^2=x+1~. On note $\phi$ la solution positive (le **nombre d'or**) et $\psi$ la solution négative.
   b. En multipliant l'égalité $\phi^2=\phi+1$ par $\phi^n$, démontrer que la suite $(\phi^n)$ vérifie la relation $(R)$. Justifier que la suite $(\psi^n)$ la vérifie aussi.
2. La formule.
   a. Soit ~A~ et ~B~ deux réels. Démontrer que la suite de terme général $w_n=A\phi^n+B\psi^n$ vérifie la relation $(R)$.
   b. Déterminer ~A~ et ~B~ pour que ~w_0=0~ et ~w_1=1~.
   c. En déduire la **formule de Binet** : pour tout entier naturel ~n~,

      $$F_n=\dfrac{\phi^n-\psi^n}{\sqrt{5}}$$

3. Un calcul rapide.
   a. Démontrer que $\left|\dfrac{\psi^n}{\sqrt{5}}\right|<\dfrac{1}{2}$ pour tout entier naturel ~n~. En déduire que $F_n$ est l'entier le plus proche de $\dfrac{\phi^n}{\sqrt{5}}$.
   b. Calculer $F_{20}$ et $F_{30}$ à la calculatrice, sans calculer les termes précédents.
4. Démontrer que $F_{n+1}-\phi F_n=\psi^n$. En déduire que le quotient $\dfrac{F_{n+1}}{F_n}$ se rapproche de $\phi$ quand ~n~ devient grand.
