Près de ~0~, ~x^2~ est très petit, ~x^3~ l'est encore plus, et ainsi de suite. Une fonction peut-elle être plus petite que toutes les puissances de ~x~ à la fois ?

1. Pour tout réel ~x~ non nul, on pose $u(x)=\exp\left(-\dfrac{1}{x}\right)$.
   a. Déterminer la limite de ~u(x)~ quand ~x~ tend vers ~0~, d'abord avec ~x>0~, puis avec ~x<0~. Interpréter graphiquement la seconde.
   b. Déterminer les limites de ~u~ en $+\infty$ et en $-\infty$. Interpréter graphiquement.
2. On définit sur $\mathbb{R}$ une fonction ~f~ : $f(x)=\exp\left(-\dfrac{1}{x}\right)$ si ~x>0~, et ~f(x)=0~ si $x\leqslant0$.
   a. Soit ~a~ et ~b~ deux réels tels que ~0<a<b~. Comparer ~f(a)~ et ~f(b)~. En déduire le sens de variation de ~f~ sur $]0\,;+\infty[$.
   b. Montrer que, pour tout réel ~x>0~, ~0<f(x)<1~.
   c. Calculer ~f(0.1)~, puis vérifier que $f(x)<10^{-6}$ pour tout ~x~ de $]0\,;0.07]$.
3. Face aux puissances. Soit ~n~ un entier, $n\geqslant1$.
   a. Pour ~x>0~, on pose $X=\dfrac{1}{x}$. Écrire $\dfrac{f(x)}{x^n}$ en fonction de ~X~, puis déterminer sa limite quand ~x~ tend vers ~0~ avec ~x>0~.
   b. En déduire que $f(x)<x^n$ pour tout ~x>0~ assez proche de ~0~.
   c. On prend ~n=10~. Comparer ~f(x)~ et ~x^{10}~ pour $x=\dfrac{1}{20}$, puis pour $x=\dfrac{1}{50}$. Est-ce contradictoire ?
   d. Pour quels entiers $n\geqslant1$ le quotient $\dfrac{x^{10}}{x^n}$ tend-il vers ~0~ quand ~x~ tend vers ~0~ avec ~x>0~ ? Quelle est la différence avec ~f~ ?
4. Étudier la limite, quand ~x~ tend vers ~0~, du taux de variation de ~f~ entre ~0~ et ~x~ : d'abord avec ~x>0~, puis avec ~x<0~. Conclure sur la dérivabilité de ~f~ en ~0~ et sur la tangente à la courbe.
5. Un fondu parfaitement doux. Au début d'un film, l'image passe du noir (luminosité ~0~) à la pleine lumière (luminosité ~1~). À l'instant ~x~, en secondes, la luminosité est :

   $$s(x)=\dfrac{f(x)}{f(x)+f(1-x)}$$

   a. Montrer que ~s(x)~ existe pour tout réel ~x~. Calculer ~s(x)~ pour $x\leqslant0$, puis pour $x\geqslant1$.
   b. Montrer que ~s(x)+s(1-x)=1~ pour tout réel ~x~. En déduire $s\left(\dfrac{1}{2}\right)$. Calculer ~s(0.2)~ et ~s(0.3)~ à ~0.001~ près.
   c. Montrer que, pour tout ~x~ de $\left]0\,;\dfrac{1}{2}\right]$, $0<s(x)\leqslant\mathrm{e}^2f(x)$.
   d. Soit ~n~ un entier, $n\geqslant1$. Déterminer la limite de $\dfrac{s(x)}{x^n}$ quand ~x~ tend vers ~0~ avec ~x>0~. Expliquer pourquoi le fondu commence et finit sans secousse.
