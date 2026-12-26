**Partie I**

1. **En $-\infty$.** Quand $x$ tend vers $-\infty$, $-2x$ tend vers $+\infty$, donc $\mathrm{e}^{-2x}$ tend vers $+\infty$ et $-\mathrm{e}^{-2x}$ tend vers $-\infty$. Par somme :

   $$\lim\limits_{x\to-\infty}f(x)=-\infty.$$

   **En $+\infty$.** Quand $x$ tend vers $+\infty$, $-2x$ tend vers $-\infty$, donc $\mathrm{e}^{-2x}$ tend vers $0$. Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
2. La fonction $f$ est dérivable sur $\mathbb{R}$. Pour tout réel $x$ :

   $$f'(x)=1-\left(-2\,\mathrm{e}^{-2x}\right)=1+2\,\mathrm{e}^{-2x}$$

   Une exponentielle est strictement positive, donc $f'(x)>0$. La fonction $f$ est strictement croissante sur $\mathbb{R}$.

   ```variation
   variable: x
   domain: -inf, +inf

   sign: f'(x)
     -inf,+inf: +

   variation: f(x)
     -inf: -inf, bottom
     +inf: +inf, top
   ```
3. La fonction $f$ est dérivable, donc continue, sur $\mathbb{R}$. Elle y est strictement croissante, de limite $-\infty$ en $-\infty$ et $+\infty$ en $+\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution $\alpha$ sur $\mathbb{R}$.

   À la calculatrice, $f(0{,}42)\approx-0{,}012$ et $f(0{,}43)\approx0{,}007$. Donc $0{,}42<\alpha<0{,}43$. Une valeur approchée de $\alpha$ à $10^{-2}$ près est $0{,}43.$
4. La fonction $f$ est strictement croissante sur $\mathbb{R}$ et $f(\alpha)=0$. Donc :

   - si $x<\alpha$, alors $f(x)<0$ ;
   - si $x=\alpha$, alors $f(x)=0$ ;
   - si $x>\alpha$, alors $f(x)>0$.

**Partie II**

1.
   1. On pose $u(t)=t^2+\mathrm{e}^{-2t}$. Pour tout réel $t,$ $t^2\geqslant0$ et $\mathrm{e}^{-2t}>0$, donc $u(t)>0$. La fonction $h=\sqrt{u}$ est donc dérivable sur $\mathbb{R}$, et $h'=\dfrac{u'}{2\sqrt{u}}$.

      Or $u'(t)=2t-2\,\mathrm{e}^{-2t}=2f(t)$. Donc :

      $$h'(t)=\dfrac{2f(t)}{2\sqrt{t^2+\mathrm{e}^{-2t}}}=\dfrac{f(t)}{\sqrt{t^2+\mathrm{e}^{-2t}}}.$$
   2. La racine carrée au dénominateur est strictement positive, donc $h'(t)$ a le signe de $f(t)$, trouvé à la question 4 de la partie I.

      ```variation
      variable: t
      domain: -inf, \alpha, +inf

      sign: h'(t)
        -inf,\alpha: -
        \alpha: z
        \alpha,+inf: +

      variation: h(t)
        -inf: \;, top
        \alpha: h(\alpha), bottom
        +inf: \;, top
      ```

      La fonction $h$ est strictement décroissante sur $]{-}\infty\,;\,\alpha]$, puis strictement croissante sur $[\alpha\,;\,+\infty[$. Elle admet donc un minimum, atteint seulement en $\alpha$.

      Comme $h(t)=OM$, la longueur $OM$ est minimale pour $t=\alpha$, c'est-à-dire quand $M$ est le point $A\left(\alpha\,;\,\mathrm{e}^{-\alpha}\right)$.

      **Placement.** Le point $A$ est le point de $\mathcal{C}$ d'abscisse $\alpha$. Or $\alpha$ est l'abscisse du point où $\Gamma$ coupe l'axe des abscisses : on trace la verticale passant par ce point, et $A$ est son intersection avec $\mathcal{C}$. On lit environ $A(0{,}43\,;\,0{,}65)$. La figure est à la question 2.
2.
   1. Le coefficient directeur de $T$ est $g'(\alpha)$. Pour tout réel $x$, $g'(x)=-\mathrm{e}^{-x}$. Le coefficient directeur de $T$ est donc $-\mathrm{e}^{-\alpha}$.
   2. Le nombre $\alpha$ n'est pas nul, car $f(0)=-1$. On multiplie les coefficients directeurs de $T$ et de $(OA)$ :

      $$-\mathrm{e}^{-\alpha}\times\dfrac{\mathrm{e}^{-\alpha}}{\alpha}=-\dfrac{\mathrm{e}^{-2\alpha}}{\alpha}$$

      Or $f(\alpha)=0$, c'est-à-dire $\alpha-\mathrm{e}^{-2\alpha}=0$, donc $\mathrm{e}^{-2\alpha}=\alpha$. Le produit vaut $-\dfrac{\alpha}{\alpha}=-1$.

      Le repère est orthonormé : la droite $(OA)$ et la tangente $T$ sont donc perpendiculaires.

      **Tracé.** On trace la droite $(OA)$, puis la perpendiculaire à $(OA)$ passant par $A$ : c'est la tangente $T$.

      ```figure
      fenetre: -1 ; 3.25 ; -0.75 ; 2.6
      taille: grande
      axes: oui
      grille: 0.5 ; 0.5
      graduations: oui
      description: Dans un repère orthonormé gradué de 0,5 en 0,5, la courbe C, en bleu, descend, coupe l'axe des ordonnées en 1 et se rapproche de l'axe des abscisses. La courbe Γ, en rouge, monte et coupe l'axe des abscisses entre 0 et 0,5. Les deux courbes se croisent pour une abscisse proche de 0,7. Le point A est sur C, à la verticale du point où Γ coupe l'axe des abscisses. La droite (OA), en vert, et la tangente T, en orange, se coupent en A à angle droit.
      ---
      pour k de 0 a 39:
          a = -1 + 0.107 * k
          b = -1 + 0.107 * (k + 1)
          U = point(a, exp(-a), visible=faux)
          V = point(b, exp(-b), visible=faux)
          c = segment(U, V, couleur="bleu")
      pour k de 0 a 36:
          a = 0.08 + 0.07 * k
          b = 0.08 + 0.07 * (k + 1)
          U = point(a, (a - exp(-2 * a)), visible=faux)
          V = point(b, (b - exp(-2 * b)), visible=faux)
          c = segment(U, V, couleur="rouge")
      texte(-0.55, 2.05, "𝒞", couleur="bleu")
      texte(1.35, 1.6, "Γ", couleur="rouge")
      A = point(0.4263, 0.6529, etiquette="aucune")
      O = point(0, 0, visible=faux)
      N = point(0.4263, 0, visible=faux)
      B = point(1.4263, 0, visible=faux)
      d1 = droite(O, A, couleur="vert")
      d2 = droite(A, B, couleur="orange")
      v = segment(N, A, trait="tirets")
      texte(0.44, 0.88, "A")
      texte(1.1, 2.3, "(OA)", couleur="vert")
      texte(1.72, -0.48, "T", couleur="orange")
      ```
