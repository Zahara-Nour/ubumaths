On peut dériver une fonction, puis sa dérivée, et ainsi de suite. On note $f^{(n)}$ la fonction obtenue en dérivant ~n~ fois la fonction ~f~ : c'est la dérivée ~n~-ième de ~f~. Ainsi $f^{(0)}=f$, $f^{(1)}=f'$, $f^{(2)}=f''$ et, pour tout entier naturel ~n~, $f^{(n+1)}$ est la dérivée de $f^{(n)}$. On admet que toutes les fonctions de cet exercice peuvent être dérivées autant de fois que l'on veut.

1. Une première formule. Soit ~f~ la fonction définie sur $\mathbb{R}$ par ~f(x)=x e^x~.
   a. Calculer ~f'(x)~, ~f''(x)~ et $f^{(3)}(x)$.
   b. Conjecturer une expression de $f^{(n)}(x)$ en fonction de ~n~ et de ~x~.
   c. Démontrer cette conjecture par récurrence.
2. Une famille de courbes. Pour tout entier naturel ~n~, on note $C_n$ la courbe de la fonction $f^{(n)}$.
   a. Étudier les variations de $f^{(n)}$. En déduire que $C_n$ a un unique point le plus bas, noté $M_n$, et donner ses coordonnées en fonction de ~n~.
   b. Montrer que tous les points $M_n$ sont sur la courbe d'équation $y=-e^x$.
   c. Étudier la convexité de $f^{(n)}$. Montrer que $C_n$ a un unique point d'inflexion, noté $I_n$, et donner ses coordonnées. Sur quelle courbe se trouvent tous les points $I_n$ ?
3. La factorielle. Pour tout entier ~n>=1~, on note ~n!~ (on lit « factorielle ~n~ ») le produit de tous les entiers de ~1~ à ~n~ : $n!=1\times2\times\ldots\times n$. Par exemple, $4!=1\times2\times3\times4=24$. On convient que $0!=1$. Ainsi, pour tout entier naturel ~n~, $(n+1)!=(n+1)\times n!$.

   Soit ~g~ la fonction définie sur $]0\,;+\infty[$ par $g(x)=\dfrac{1}{x}$.
   a. Calculer ~g'(x)~, ~g''(x)~ et $g^{(3)}(x)$.
   b. Conjecturer une expression de $g^{(n)}(x)$ à l'aide de $(-1)^n$ et de ~n!~.
   c. Démontrer cette conjecture par récurrence.
4. Décomposer pour dériver. Soit ~h~ la fonction définie sur $]0\,;+\infty[$ par $h(x)=\dfrac{1}{x(x+1)}$.
   a. Vérifier que, pour tout ~x>0~, $h(x)=\dfrac{1}{x}-\dfrac{1}{x+1}$.
   b. Soit ~w~ la fonction définie sur $]0\,;+\infty[$ par $w(x)=\dfrac{1}{x+1}$. Justifier que ~w(x)=g(x+1)~, puis démontrer par récurrence que, pour tout entier naturel ~n~, $w^{(n)}(x)=g^{(n)}(x+1)$.
   c. En déduire une expression de $h^{(n)}(x)$, puis calculer $h^{(3)}(1)$.
   d. Étudier le signe de $h^{(n)}(x)$ selon la parité de ~n~. Parmi les fonctions ~h~, ~h'~, ~h''~, $h^{(3)}$, …, lesquelles sont convexes ? Lesquelles sont concaves ?
