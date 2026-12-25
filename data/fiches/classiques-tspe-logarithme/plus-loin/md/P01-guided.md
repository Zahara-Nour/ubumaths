On additionne les inverses des entiers : ~1~, puis $\dfrac{1}{2}$, puis $\dfrac{1}{3}$, et ainsi de suite. Les nombres ajoutés sont de plus en plus petits : la somme finit-elle par se stabiliser ? En la comparant au logarithme, on va répondre à cette question et rencontrer un nombre étudié par Leonhard Euler au XVIIIe siècle.

**Définition.** Pour tout entier $n\geqslant1$, on note ~H(n)~ la somme des inverses des entiers de ~1~ à ~n~ :

$$H(n)=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$$

Par exemple, $H(1)=1$, $H(2)=1+\dfrac{1}{2}=\dfrac{3}{2}$ et $H(3)=\dfrac{3}{2}+\dfrac{1}{3}=\dfrac{11}{6}$. Pour passer de ~H(n)~ à ~H(n+1)~, on ajoute $\dfrac{1}{n+1}$. Ces sommes forment la **série harmonique**.

**Rappels.** Une suite décroissante et minorée converge, et tous ses termes sont supérieurs ou égaux à sa limite. Une suite croissante et majorée converge, et tous ses termes sont inférieurs ou égaux à sa limite.

1. **Une inégalité.** Soit ~f~ la fonction définie sur $]-1\,;+\infty[$ par $f(x)=\ln(1+x)-x$.
   a. Montrer que, pour tout ~x>-1~ :

      $$f'(x)=\dfrac{-x}{1+x}$$

   b. Étudier les variations de ~f~ et calculer son maximum. En déduire que, pour tout ~x>-1~ :

      $$\ln(1+x)\leqslant x$$

2. **Un encadrement.** Soit ~n~ un entier, $n\geqslant1$.
   a. En choisissant $x=\dfrac{1}{n}$ dans l'inégalité de la question 1) b), montrer que $\ln(n+1)-\ln(n)\leqslant\dfrac{1}{n}$.
   b. On choisit maintenant $x=-\dfrac{1}{n+1}$. Vérifier que ~x>-1~ et que $1+x=\dfrac{n}{n+1}$. En déduire que :

      $$\dfrac{1}{n+1}\leqslant\ln(n+1)-\ln(n)$$

3. **Deux suites.** Pour tout entier $n\geqslant1$, on pose :

   $$\begin{align*} u_n &= H(n)-\ln(n) \\ v_n &= H(n)-\ln(n+1) \end{align*}$$

   a. Calculer ~u_1~ et ~v_1~.
   b. Exprimer $u_{n+1}-u_n$ et $v_{n+1}-v_n$ à l'aide de fractions et de logarithmes. Avec la question 2), montrer que la suite ~(u_n)~ est décroissante et que la suite ~(v_n)~ est croissante. Pour ~(v_n)~, on écrira l'inégalité de la question 2) a) avec ~n+1~ à la place de ~n~.
   c. Montrer que $u_n-v_n=\ln\left(1+\dfrac{1}{n}\right)$. En déduire que $v_n\leqslant u_n$, puis la limite de $u_n-v_n$.
   d. Démontrer que les deux suites convergent, et qu'elles ont la même limite. On note $\gamma$ (« gamma ») cette limite commune : c'est la **constante d'Euler**.
   e. Justifier que, pour tout entier $n\geqslant1$, $v_n\leqslant\gamma\leqslant u_n$.
4. **La somme se stabilise-t-elle ?**
   a. En utilisant ~v_1~, ~u_1~ et le sens de variation des deux suites, montrer que, pour tout entier $n\geqslant1$ :

      $$\ln(n+1)\leqslant H(n)\leqslant1+\ln(n)$$

   b. En déduire la limite de ~H(n)~ quand ~n~ tend vers $+\infty$. Répondre à la question posée au début.
   c. Montrer que, pour tout entier $n\geqslant2$, $1\leqslant\dfrac{H(n)}{\ln(n)}\leqslant1+\dfrac{1}{\ln(n)}$. En déduire la limite de $\dfrac{H(n)}{\ln(n)}$.
5. **Une valeur approchée.** En décembre 2026, personne ne sait si $\gamma$ est le quotient de deux entiers. On sait en revanche l'approcher.
   a. Recopier et compléter la fonction `encadrer(n)`, qui renvoie des valeurs approchées de ~v_n~ et de ~u_n~. En Python, `log` désigne le logarithme népérien.

      ```python
      from math import log

      def encadrer(n):
          H = 0
          for k in range(1, n + 1):
              H = H + ......
          v = H - log(n + 1)
          u = ............
          return v, u
      ```

   b. Exécuter `encadrer(1000)`. En déduire une valeur approchée de $\gamma$ à $10^{-3}$ près.
6. **Dépasser ~100~.** On cherche combien de termes il faut additionner pour que la somme atteigne ~100~.
   a. À l'aide de la question 4) a), montrer que, si $H(n)\geqslant100$, alors $n\geqslant e^{99}$. Donner une valeur approchée de $e^{99}$ en notation scientifique.
   b. Un ordinateur effectue un milliard d'additions par seconde. Combien de secondes lui faudrait-il, au moins ? Comparer avec l'âge de l'Univers, environ $4.4\times10^{17}$ secondes.
   c. Montrer que la somme dépasse pourtant ~100~ : il suffit que $n\geqslant e^{100}-1$.
