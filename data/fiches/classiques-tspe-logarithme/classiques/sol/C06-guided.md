On prend le logarithme des puissances à comparer : tout se ramène alors aux variations de la fonction ~f~.

1.
   a. **En ~0~.** On écrit $f(x)=\dfrac{1}{x}\times\ln(x)$. Quand ~x~ tend vers ~0~ avec ~x>0~, $\dfrac{1}{x}$ tend vers $+\infty$ et $\ln(x)$ tend vers $-\infty$. Par produit :

      $$\lim\limits_{x \to 0,\ x>0} f(x)=-\infty$$

      **La droite d'équation ~x=0~ est asymptote verticale à la courbe de ~f~.**

      **En $+\infty$.** C'est une forme indéterminée du type « $\dfrac{\infty}{\infty}$ ». Par croissance comparée :

      $$\lim\limits_{x \to +\infty} f(x)=0$$

      **La droite d'équation ~y=0~ est asymptote horizontale à la courbe de ~f~ en $+\infty$.**
   b. On dérive un quotient de deux fonctions dérivables sur $]0\,;+\infty[$ :

      $$f'(x)=\dfrac{\frac{1}{x}\times x-\ln(x)\times1}{x^2}=\dfrac{1-\ln(x)}{x^2}$$

      Comme ~x^2>0~, ~f'(x)~ a le signe de $1-\ln(x)$. La fonction $\ln$ est strictement croissante et $\ln(\mathrm{e})=1$, donc $1-\ln(x)>0$ si et seulement si $x<\mathrm{e}$.

      ```variation
      variable: x
      domain: 0, \mathrm{e}, +inf

      sign: f'(x)
        0: ||
        0,\mathrm{e}: +
        \mathrm{e}: z
        \mathrm{e},+inf: -

      variation: f(x)
        0: ||, right, -inf, bottom
        \mathrm{e}: \dfrac{1}{\mathrm{e}}, top
        +inf: 0, bottom
      ```

      **La fonction ~f~ est strictement croissante sur $]0\,;\mathrm{e}]$, strictement décroissante sur $[\mathrm{e}\,;+\infty[$.** Son maximum est $f(\mathrm{e})=\dfrac{1}{\mathrm{e}}$, atteint seulement en $\mathrm{e}$.

2.
   a. La fonction $\ln$ est strictement croissante et les deux puissances sont strictement positives :

      $$\begin{align*} a^b>b^a &\iff b\ln(a)>a\ln(b) \\ &\iff \dfrac{\ln(a)}{a}>\dfrac{\ln(b)}{b} \end{align*}$$

      On a divisé par ~ab~, qui est strictement positif. **C'est bien ~f(a)>f(b)~.** De même, $a^b=b^a$ si et seulement si ~f(a)=f(b)~.
   b. On prend $a=\mathrm{e}$ et $b=\pi$. Le maximum de ~f~ est atteint seulement en $\mathrm{e}$, et $\pi\ne\mathrm{e}$, donc $f(\mathrm{e})>f(\pi)$. **Ainsi $\mathrm{e}^{\pi}>\pi^{\mathrm{e}}$.** La calculatrice le confirme : $\mathrm{e}^{\pi}\approx23.14$ et $\pi^{\mathrm{e}}\approx22.46$.
   c. Soit ~x>0~ différent de $\mathrm{e}$. Le raisonnement est le même : $f(\mathrm{e})>f(x)$. D'après la question 2) a), avec $a=\mathrm{e}$ et ~b=x~, **$\mathrm{e}^x>x^{\mathrm{e}}$**.
   d. On a $\mathrm{e}<2026<2027$ et ~f~ est strictement décroissante sur $[\mathrm{e}\,;+\infty[$, donc ~f(2026)>f(2027)~. **Ainsi $2026^{2027}>2027^{2026}$** : à partir de $\mathrm{e}$, c'est le plus petit nombre, avec le plus grand exposant, qui l'emporte.

3.
   a. D'après la question 2) a), $a^b=b^a$ équivaut à **~f(a)=f(b)~**. Supposons $a\geqslant\mathrm{e}$. Alors ~a~ et ~b~ sont dans $[\mathrm{e}\,;+\infty[$, où ~f~ est strictement décroissante. Comme ~a<b~, on aurait ~f(a)>f(b)~ : c'est contradictoire. Donc $a<\mathrm{e}$. Or $\mathrm{e}\approx2.72$ : **~a=1~ ou ~a=2~**.
   b. Si ~a=1~, alors ~f(a)=0~. Mais ~b>1~, donc $\ln(b)>0$ et ~f(b)>0~. L'égalité ~f(a)=f(b)~ est fausse : **~a=1~ est impossible**.
   c. On calcule :

      $$f(4)=\dfrac{\ln(2^2)}{4}=\dfrac{2\ln(2)}{4}=\dfrac{\ln(2)}{2}=f(2)$$

      Si ~a=2~, alors $b\geqslant3$, donc ~b~ est dans $[\mathrm{e}\,;+\infty[$. La fonction ~f~ y est strictement décroissante : elle n'y prend la valeur ~f(2)~ qu'une seule fois, en ~4~. Donc ~b=4~.

      **L'unique solution est ~a=2~, ~b=4~.** En effet, $2^4=4^2=16$.

4. Pour tout entier $n\geqslant1$, $\ln\left(n^{\frac{1}{n}}\right)=\dfrac{1}{n}\ln(n)=f(n)$. Comme $\ln$ est strictement croissante, le plus grand de ces nombres est celui pour lequel ~f(n)~ est le plus grand.

   La fonction ~f~ est strictement croissante sur $]0\,;\mathrm{e}]$, donc ~f(1)<f(2)~. Elle est strictement décroissante sur $[\mathrm{e}\,;+\infty[$, donc ~f(n)<f(3)~ pour tout $n\geqslant4$. Il reste à comparer ~f(2)~ et ~f(3)~.

   Or ~2^3=8~ et ~3^2=9~, donc ~2^3<3^2~. D'après la question 2) a), ~f(2)<f(3)~. **Le plus grand est $3^{\frac{1}{3}}\approx1.442$.**

5. La fonction ~f~ est dérivable, donc continue, sur $]0\,;+\infty[$. On applique le théorème des valeurs intermédiaires, dans le cas strictement monotone, sur chacun des deux intervalles.

   **Sur $]0\,;\mathrm{e}]$**, ~f~ est continue et strictement croissante, de limite $-\infty$ en ~0~, et $f(\mathrm{e})=\dfrac{1}{\mathrm{e}}$. L'équation ~f(x)=k~ a une unique solution si $k\leqslant\dfrac{1}{\mathrm{e}}$, aucune sinon.

   **Sur $[\mathrm{e}\,;+\infty[$**, ~f~ est continue et strictement décroissante, de $\dfrac{1}{\mathrm{e}}$ à sa limite ~0~, qui n'est pas atteinte car ~f(x)>0~. L'équation a une unique solution si $0<k\leqslant\dfrac{1}{\mathrm{e}}$, aucune sinon.

   Pour $k=\dfrac{1}{\mathrm{e}}$, les deux solutions sont le même nombre $\mathrm{e}$. **Bilan :**

   | valeur de $k$ | solutions |
   | --- | --- |
   | $k\leqslant0$ | une |
   | $0<k<\dfrac{1}{\mathrm{e}}$ | deux |
   | $k=\dfrac{1}{\mathrm{e}}$ | une |
   | $k>\dfrac{1}{\mathrm{e}}$ | aucune |

   Sur le graphique, la droite pointillée a pour équation ~y=f(2)~. Elle coupe la courbe en ~2~ et en ~4~ : ce sont les deux solutions entières de la question 3).

   ```courbe
   x: 0 ; 10
   y: -1 ; 0.6
   grille: 1 ; 0.2
   f(x) = ln(x)/x   bleu
   h(x) = ln(2)/2   rouge pointillé
   points: A(2 ; f(2)), B(4 ; f(4))
   taille: grande
   description: La courbe de f, en bleu, monte depuis moins l'infini près de l'axe des ordonnées, coupe l'axe des abscisses en 1, atteint son maximum en e, puis redescend lentement vers 0. La droite horizontale rouge en pointillés la coupe aux points A et B, d'abscisses 2 et 4.
   ```
