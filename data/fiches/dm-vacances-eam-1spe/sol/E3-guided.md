1. $f(x) = ax^2 + bx + c$ avec $a = 1$, $b = 2$ et $c = -3$. Le sommet d'une parabole d'équation $y = ax^2 + bx + c$ a pour abscisse :

   $$x_S = -\dfrac{b}{2a} = -\dfrac{2}{2 \times 1} = -1.$$

   Son ordonnée est l'image de $-1$ par $f$ :

   $$f(-1) = (-1)^2 + 2 \times (-1) - 3 = 1 - 2 - 3 = -4.$$

   Le sommet de $\mathcal{P}$ est le point $S(-1\,;-4)$.

2.
   a. Un nombre est racine de $g$ si son image par $g$ vaut $0$ :

      - $g(-3) = (-3)^2 + (-3) - 6 = 9 - 3 - 6 = 0$ ;
      - $g(2) = 2^2 + 2 - 6 = 4 + 2 - 6 = 0$.

      Donc $-3$ et $2$ sont racines de $g$.

   b. $g$ est un polynôme du second degré qui a deux racines, $-3$ et $2$, et dont le coefficient de $x^2$ est $a = 1 > 0$. Un trinôme est du signe de $a$ à l'extérieur de ses racines et du signe contraire entre ses racines : $g(x)$ est positif sur $]-\infty\,;-3[$ et sur $]2\,;+\infty[$, négatif sur $]-3\,;2[$.

      ```variation
      variable: x
      domain: -inf, -3, 2, +inf

      sign: g(x)
        -inf,-3: +
        -3: z
        -3,2: -
        2: z
        2,+inf: +
      ```

3. Pour tout réel $x$ :

   $$\begin{align*} f(x) - h(x) &= (x^2 + 2x - 3) - (x + 3) \\ &= x^2 + 2x - 3 - x - 3 \\ &= x^2 + x - 6 \\ &= g(x). \end{align*}$$

   **Attention** au signe « $-$ » devant la parenthèse : il change le signe de **chaque** terme de $h(x)$.

4. **Méthode.** Pour étudier la position relative de deux courbes, on étudie le signe de la différence $f(x) - h(x)$ : là où elle est positive, $f(x) > h(x)$ et $\mathcal{P}$ est au-dessus de $\mathcal{D}$ ; là où elle est négative, $\mathcal{P}$ est en dessous de $\mathcal{D}$ ; là où elle est nulle, les deux courbes se coupent.

   D'après la question 3), $f(x) - h(x) = g(x)$, dont on connaît le signe grâce au tableau de la question 2) b) :

   - sur $]-\infty\,;-3[$ et sur $]2\,;+\infty[$, $g(x) > 0$ : $\mathcal{P}$ est **au-dessus** de $\mathcal{D}$ ;
   - sur $]-3\,;2[$, $g(x) < 0$ : $\mathcal{P}$ est **en dessous** de $\mathcal{D}$ ;
   - en $-3$ et en $2$, $g(x) = 0$ : les courbes se coupent.

   Pour les coordonnées des points d'intersection, on calcule les ordonnées avec $h$ (plus simple que $f$, et l'on trouve la même chose) : $h(-3) = -3 + 3 = 0$ et $h(2) = 2 + 3 = 5$.

   Vérification avec $f$ : $f(-3) = 9 - 6 - 3 = 0$ et $f(2) = 4 + 4 - 3 = 5$.

   Les courbes $\mathcal{P}$ et $\mathcal{D}$ se coupent aux points $A(-3\,;0)$ et $B(2\,;5)$.

5. Sur le schéma figurent le sommet $S(-1\,;-4)$ de la question 1), les points d'intersection $A(-3\,;0)$ et $B(2\,;5)$ de la question 4), et la position de $\mathcal{P}$ (en dessous de $\mathcal{D}$ entre $A$ et $B$, au-dessus ailleurs).

   ```courbe
   x: -5 ; 4
   y: -5 ; 6
   grille: 1 ; 1
   f(x) = x^2+2*x-3   rouge   nom=\mathcal{P}
   h(x) = x+3   bleu pointillé   nom=\mathcal{D}
   points: S(-1 ; -4), A(-3 ; 0), B(2 ; 5)
   taille: grande
   description: La parabole P, en rouge, de sommet S(-1 ; -4), et la droite D, en bleu pointillé, se coupent aux points A(-3 ; 0) et B(2 ; 5) ; entre A et B, la parabole est sous la droite.
   ```

   **Conseil.** Pour une allure, pas besoin de tableau de valeurs complet : on place le sommet, les points d'intersection, et l'on trace la parabole tournée vers le haut ($a = 1 > 0$).
