On considère la fonction $f$ définie sur l'intervalle $]0\,;\,+\infty[$ par :

$$f(x)=\dfrac{\ln(x)}{x^2}+1.$$

On note $\mathcal{C}_f$ la courbe représentative de la fonction $f$ dans un repère orthonormé.

On admet que la fonction $f$ est dérivable sur l'intervalle $]0\,;\,+\infty[$ et on note $f'$ sa fonction dérivée.

1. Déterminer les limites de la fonction $f$ en $0$ et en $+\infty$.

   En déduire les éventuelles asymptotes à la courbe $\mathcal{C}_f$.
2. Montrer que, pour tout réel $x$ de l'intervalle $]0\,;\,+\infty[$, on a :

   $$f'(x)=\dfrac{1-2\ln(x)}{x^3}.$$
3. En déduire le tableau de variation de la fonction $f$ sur l'intervalle $]0\,;\,+\infty[$.
4.
   1. Montrer que l'équation $f(x)=0$ possède une unique solution, notée $\alpha$, sur l'intervalle $]0\,;\,+\infty[$.
   2. Donner un encadrement du réel $\alpha$ d'amplitude $0{,}01$.
   3. En déduire le signe de la fonction $f$ sur l'intervalle $]0\,;\,+\infty[$.
5. On considère la fonction $g$ définie sur l'intervalle $]0\,;\,+\infty[$ par :

   $$g(x)=\ln(x).$$

   On note $\mathcal{C}_g$ la courbe représentative de la fonction $g$ dans un repère orthonormé d'origine $O$. On considère un réel $x$ strictement positif et le point $M$ de la courbe $\mathcal{C}_g$ d'abscisse $x$. On note $OM$ la distance entre les points $O$ et $M$.

   ```figure
   fenetre: -0.7 ; 5.1 ; -1.7 ; 2
   taille: moyenne
   description: Repère d'origine O, sans graduation. La courbe de g monte de gauche à droite et coupe l'axe des abscisses. Le point M est sur la courbe, au-dessus de l'axe ; le segment [OM] est tracé. Des tirets relient M à son abscisse x sur l'axe.
   ---
   X1 = point(-0.65, 0, visible=faux)
   X2 = point(4.8, 0, visible=faux)
   Y1 = point(0, -1.65, visible=faux)
   Y2 = point(0, 1.95, visible=faux)
   ax = segment(X1, X2, couleur="gris")
   ay = segment(Y1, Y2, couleur="gris")
   C0 = point(0.19, -1.6607, visible=faux)
   C1 = point(0.22, -1.5141, visible=faux)
   C2 = point(0.26, -1.3471, visible=faux)
   C3 = point(0.31, -1.1712, visible=faux)
   C4 = point(0.37, -0.9943, visible=faux)
   C5 = point(0.44, -0.8210, visible=faux)
   C6 = point(0.52, -0.6539, visible=faux)
   C7 = point(0.61, -0.4943, visible=faux)
   C8 = point(0.72, -0.3285, visible=faux)
   C9 = point(0.85, -0.1625, visible=faux)
   C10 = point(1, 0.0000, visible=faux)
   C11 = point(1.17, 0.1570, visible=faux)
   C12 = point(1.36, 0.3075, visible=faux)
   C13 = point(1.57, 0.4511, visible=faux)
   C14 = point(1.8, 0.5878, visible=faux)
   C15 = point(2.05, 0.7178, visible=faux)
   C16 = point(2.35, 0.8544, visible=faux)
   C17 = point(2.7, 0.9933, visible=faux)
   C18 = point(3.1, 1.1314, visible=faux)
   C19 = point(3.5, 1.2528, visible=faux)
   C20 = point(4, 1.3863, visible=faux)
   C21 = point(4.6, 1.5261, visible=faux)
   c0 = segment(C0, C1)
   c1 = segment(C1, C2)
   c2 = segment(C2, C3)
   c3 = segment(C3, C4)
   c4 = segment(C4, C5)
   c5 = segment(C5, C6)
   c6 = segment(C6, C7)
   c7 = segment(C7, C8)
   c8 = segment(C8, C9)
   c9 = segment(C9, C10)
   c10 = segment(C10, C11)
   c11 = segment(C11, C12)
   c12 = segment(C12, C13)
   c13 = segment(C13, C14)
   c14 = segment(C14, C15)
   c15 = segment(C15, C16)
   c16 = segment(C16, C17)
   c17 = segment(C17, C18)
   c18 = segment(C18, C19)
   c19 = segment(C19, C20)
   c20 = segment(C20, C21)
   O = point(0, 0, etiquette="bas-gauche", forme="croix")
   M = point(2, 0.6931, etiquette="haut-gauche", forme="croix")
   N = point(2, 0, visible=faux)
   s1 = segment(O, M)
   s2 = segment(M, N, trait="tirets")
   mx = texte(2, -0.25, "x")
   n1 = texte(4.72, 1.52, "C")
   n2 = texte(4.86, 1.43, "g")
   ```

   1. Exprimer la quantité $OM^2$ en fonction du réel $x$.
   2. Montrer que, lorsque le réel $x$ parcourt l'intervalle $]0\,;\,+\infty[$, la quantité $OM^2$ admet un minimum en $\alpha$.
   3. La valeur minimale de la distance $OM$, lorsque le réel $x$ parcourt l'intervalle $]0\,;\,+\infty[$, est appelée *distance du point* $O$ *à la courbe* $\mathcal{C}_g$. On note $d$ cette distance.

      Exprimer $d$ à l'aide de $\alpha$.
