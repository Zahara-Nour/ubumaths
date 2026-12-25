Que devient $\left(1+\dfrac{1}{n}\right)^n$ quand l'entier ~n~ devient très grand ? Un élève répond : « $\dfrac{1}{n}$ tend vers ~0~, donc la parenthèse tend vers ~1~. Or $1^n=1$, donc la limite est ~1~. » On va voir pourquoi il se trompe, puis trouver la vraie limite.

Dans tout l'exercice, ~n~ est un entier, $n\geqslant1$.

1. **Le piège.**
   a. Avec la calculatrice, compléter le tableau (arrondir à $10^{-4}$ près). La réponse de l'élève semble-t-elle juste ?

      | $n$ | $1$ | $10$ | $100$ | $1000$ |
      | --- | --- | --- | --- | --- |
      | $\left(1+\dfrac{1}{n}\right)^n$ | | | | |

   b. Pour ~n~ fixé, comparer $1+\dfrac{1}{n}$ et ~1~. Où est l'erreur dans le raisonnement de l'élève ?
2. **Une limite utile.** Pour ~h>-1~ et $h\neq0$, on considère le quotient $\dfrac{\ln(1+h)}{h}$.
   a. Quelle forme indéterminée rencontre-t-on quand ~h~ tend vers ~0~ ?
   b. Écrire ce quotient comme un taux de variation de la fonction $\ln$ en ~1~, c'est-à-dire sous la forme $\dfrac{\ln(1+h)-\ln(1)}{h}$. En déduire que :

      $$\lim\limits_{h \to 0} \dfrac{\ln(1+h)}{h}=1$$

3. **La limite cherchée.** Soit ~x~ un réel fixé, $x\neq0$. On prend ~n>-x~ et on pose $h=\dfrac{x}{n}$.
   a. Justifier que $1+\dfrac{x}{n}>0$ : on peut donc en prendre le logarithme.
   b. Montrer que :

      $$\ln\left(\left(1+\dfrac{x}{n}\right)^n\right)=x\times\dfrac{\ln(1+h)}{h}$$

   c. En déduire que :

      $$\lim\limits_{n \to +\infty} \left(1+\dfrac{x}{n}\right)^n=e^x$$

      Vérifier que ce résultat reste vrai pour ~x=0~. Quelle est la limite de $\left(1+\dfrac{1}{n}\right)^n$ ?
4. **À quelle vitesse ?** On revient au cas ~x=1~.
   a. En étudiant deux fonctions sur $[0\,;+\infty[$, montrer que, pour tout $h\geqslant0$ :

      $$h-\dfrac{h^2}{2}\leqslant\ln(1+h)\leqslant h$$

      On pourra poser $f(h)=h-\ln(1+h)$ et $g(h)=\ln(1+h)-h+\dfrac{h^2}{2}$.
   b. En choisissant $h=\dfrac{1}{n}$, montrer que :

      $$1-\dfrac{1}{2n}\leqslant\ln\left(\left(1+\dfrac{1}{n}\right)^n\right)\leqslant1$$

   c. Rappel : $e^t\geqslant1+t$ pour tout réel ~t~, car la courbe de la fonction exponentielle est au-dessus de sa tangente en ~0~. En déduire que :

      $$0\leqslant e-\left(1+\dfrac{1}{n}\right)^n\leqslant\dfrac{e}{2n}$$

   d. Trouver un entier ~n~ pour lequel $\left(1+\dfrac{1}{n}\right)^n$ est égal à ~e~ à $10^{-6}$ près.
5. **La machine se trompe.** Pour obtenir ~e~ avec beaucoup de décimales, on choisit dans Python des valeurs de ~n~ énormes, $10^{15}$ puis $10^{16}$. Le premier résultat affiché est environ ~3.035~, le second est `1.0`.

   ```python
   print((1 + 10**-15) ** (10**15))
   print((1 + 10**-16) ** (10**16))
   ```

   a. D'après la question 4) c), le nombre $\left(1+10^{-15}\right)^{10^{15}}$ peut-il valoir environ ~3.035~ ?
   b. Python calcule avec environ ~16~ chiffres significatifs. Combien de chiffres faut-il pour écrire exactement $1+10^{-16}$ ? Expliquer le second résultat.
   c. Python enregistre $1+10^{-15}$ sous la forme $1+1.11\times10^{-15}$, environ. Expliquer le premier résultat, à l'aide de la question 3).
6. **Une chance sur ~n~.** À un jeu, la probabilité de gagner est $\dfrac{1}{n}$, avec $n\geqslant2$. On joue ~n~ parties indépendantes.
   a. Montrer que la probabilité de ne gagner aucune partie est $\left(1-\dfrac{1}{n}\right)^n$. Quelle est sa limite quand ~n~ tend vers $+\infty$ ?
   b. Un joueur affirme : « J'ai une chance sur ~100~ de gagner et je joue ~100~ fois, donc je suis sûr de gagner au moins une fois. » Calculer la probabilité qu'il gagne au moins une fois. La comparer à $1-\dfrac{1}{e}$.
