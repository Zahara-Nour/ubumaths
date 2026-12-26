Que devient $\left(1+\dfrac{1}{n}\right)^n$ quand l'entier ~n~ devient très grand ? Un élève répond : « $\dfrac{1}{n}$ tend vers ~0~, donc la parenthèse tend vers ~1~. Or $1^n=1$, donc la limite est ~1~. » Pourtant, pour ~n=1000~, la calculatrice affiche environ ~2.7169~.

Dans tout l'exercice, ~n~ est un entier, $n\geqslant1$.

1. **La limite.** Expliquer l'erreur de l'élève. En utilisant un taux de variation de la fonction $\ln$ en ~1~, déterminer la limite de $\dfrac{\ln(1+h)}{h}$ quand ~h~ tend vers ~0~. Démontrer ensuite que, pour tout réel ~x~ :

   $$\lim\limits_{n \to +\infty} \left(1+\dfrac{x}{n}\right)^n=e^x$$

   On pourra calculer le logarithme de $\left(1+\dfrac{x}{n}\right)^n$ pour ~n>-x~, et poser $h=\dfrac{x}{n}$.
2. **La vitesse.** Démontrer que, pour tout $h\geqslant0$ :

   $$h-\dfrac{h^2}{2}\leqslant\ln(1+h)\leqslant h$$

   Rappel : $e^t\geqslant1+t$ pour tout réel ~t~, car la courbe de la fonction exponentielle est au-dessus de sa tangente en ~0~. En déduire que :

   $$0\leqslant e-\left(1+\dfrac{1}{n}\right)^n\leqslant\dfrac{e}{2n}$$

   Trouver un entier ~n~ pour lequel $\left(1+\dfrac{1}{n}\right)^n$ est égal à ~e~ à $10^{-6}$ près.
3. **Le jeu.** Un joueur affirme : « J'ai une chance sur ~100~ de gagner et je joue ~100~ parties indépendantes, donc je suis sûr de gagner au moins une fois. » Calculer la probabilité qu'il gagne au moins une fois. Que devient cette probabilité si l'on remplace ~100~ par un entier ~n~ de plus en plus grand ?
