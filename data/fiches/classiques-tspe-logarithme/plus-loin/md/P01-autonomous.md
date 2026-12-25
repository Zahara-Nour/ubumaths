On additionne les inverses des entiers : ~1~, puis $\dfrac{1}{2}$, puis $\dfrac{1}{3}$, et ainsi de suite. Les nombres ajoutés sont de plus en plus petits : la somme finit-elle par se stabiliser ? En la comparant au logarithme, on va répondre à cette question et rencontrer un nombre étudié par Leonhard Euler au XVIIIe siècle.

**Définition.** Pour tout entier $n\geqslant1$, on note ~H(n)~ la somme des inverses des entiers de ~1~ à ~n~ :

$$H(n)=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$$

Par exemple, $H(1)=1$, $H(2)=1+\dfrac{1}{2}=\dfrac{3}{2}$ et $H(3)=\dfrac{3}{2}+\dfrac{1}{3}=\dfrac{11}{6}$. Pour passer de ~H(n)~ à ~H(n+1)~, on ajoute $\dfrac{1}{n+1}$. Ces sommes forment la **série harmonique**.

**Rappels.** Une suite décroissante et minorée converge, et tous ses termes sont supérieurs ou égaux à sa limite. Une suite croissante et majorée converge, et tous ses termes sont inférieurs ou égaux à sa limite.

1. **Un encadrement.** Démontrer que $\ln(1+x)\leqslant x$ pour tout ~x>-1~. En choisissant $x=\dfrac{1}{n}$, puis $x=-\dfrac{1}{n+1}$, démontrer que, pour tout entier $n\geqslant1$ :

   $$\dfrac{1}{n+1}\leqslant\ln(n+1)-\ln(n)\leqslant\dfrac{1}{n}$$

2. **La constante d'Euler.** Pour tout entier $n\geqslant1$, on pose :

   $$\begin{align*} u_n &= H(n)-\ln(n) \\ v_n &= H(n)-\ln(n+1) \end{align*}$$

   Démontrer que la suite ~(u_n)~ est décroissante, que la suite ~(v_n)~ est croissante, et qu'elles convergent vers une même limite. On note $\gamma$ (« gamma ») cette limite : c'est la constante d'Euler. À l'aide d'un programme Python, donner une valeur approchée de $\gamma$ à $10^{-3}$ près, en justifiant la précision.
3. **Dépasser ~100~.** Démontrer que, pour tout entier $n\geqslant1$ :

   $$\ln(n+1)\leqslant H(n)\leqslant1+\ln(n)$$

   La somme ~H(n)~ finit-elle par se stabiliser ? Atteint-elle ~100~ ? Si oui, un ordinateur qui effectue un milliard d'additions par seconde peut-il aller jusque-là ? L'Univers est âgé d'environ $4.4\times10^{17}$ secondes.
