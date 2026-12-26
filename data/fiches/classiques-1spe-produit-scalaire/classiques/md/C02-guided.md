De 1792 à 1798, Delambre et Méchain mesurent le méridien entre Dunkerque et Barcelone avec une chaîne de triangles : très peu de longueurs mesurées au sol, et beaucoup d'angles. La **loi des sinus** donne ensuite toutes les autres longueurs.

Source : J.-B. Delambre et P. Méchain, Base du système métrique décimal, 1806-1810.

Dans un triangle ~ABC~, on note ~a=BC~, ~b=CA~, ~c=AB~, ~S~ l'aire, et $\alpha$, $\beta$, $\gamma$ les angles de sommets ~A~, ~B~, ~C~. **Rappel** : $S=\dfrac{1}{2}ab\sin\gamma$.

1. Démonstration de la loi des sinus.
   a. Écrire l'aire ~S~ de deux autres façons : avec $\sin\alpha$, puis avec $\sin\beta$.
   b. En déduire que $\dfrac{\sin\alpha}{a}=\dfrac{\sin\beta}{b}=\dfrac{\sin\gamma}{c}$, puis que :

      $$\dfrac{a}{\sin\alpha}=\dfrac{b}{\sin\beta}=\dfrac{c}{\sin\gamma}$$

2. Une chaîne de deux triangles. On a mesuré ~AB=10~ km et les angles marqués sur la figure. Garder les valeurs non arrondies dans la calculatrice et donner les longueurs arrondies au centième.

   ```figure
   fenetre: -1.5 ; 21 ; -2 ; 12
   taille: grande
   description: Deux triangles ABC et BCD, de part et d'autre du côté commun BC. AB mesure 10 km. Dans le triangle ABC, l'angle en A mesure 58° et l'angle en B 71°. Dans le triangle BCD, l'angle en B mesure 64° et l'angle en C 67°.
   ---
   A = point(0, 0, etiquette="bas-gauche")
   B = point(10, 0, etiquette="bas")
   C = point(6.447, 10.318, etiquette="haut")
   D = point(19.411, 9.411, etiquette="droite")
   polygone(A, B, C, couleur="bleu", epaisseur=2)
   segment(B, D, couleur="orange", epaisseur=2)
   segment(D, C, couleur="orange", epaisseur=2)
   angle(B, A, C, couleur="bleu")
   angle(C, B, A, couleur="bleu")
   angle(D, B, C, couleur="orange")
   angle(B, C, D, couleur="orange")
   texte(2.7, 1.4, "58°")
   texte(7.7, 1.5, "71°")
   texte(10.6, 2.7, "64°")
   texte(8.7, 8.6, "67°")
   texte(5, -0.5, "10 km", ancre="haut")
   ```

   a. Dans le triangle ~ABC~, calculer l'angle de sommet ~C~, puis les longueurs ~BC~ et ~AC~.
   b. Dans le triangle ~BCD~, calculer l'angle de sommet ~D~, puis la longueur ~BD~.
   c. Dans le triangle ~ABD~, calculer l'angle de sommet ~B~, puis la distance ~AD~ avec la formule d'Al-Kashi.
3. Un piège. On cherche les triangles ~ABC~ tels que $\alpha=30°$, ~b=8~ et ~a=5~.
   a. Montrer que $\sin\beta=0.8$. Donner les deux valeurs possibles de $\beta$, arrondies au dixième de degré.
   b. À l'aide de la formule d'Al-Kashi, montrer que $c^2-8\sqrt{3}\,c+39=0$, puis résoudre cette équation.
   c. Combien de triangles, de formes différentes, correspondent à ces données ?
4. Que vaut le rapport $\dfrac{b}{\sin\beta}$ ? Soit ~O~ le centre du cercle circonscrit à un triangle ~ABC~ quelconque et ~R~ son rayon. On choisit un repère orthonormé d'origine ~B~ tel que $C(a\,;0)$ et $A(c\cos\beta\,;c\sin\beta)$.
   a. Expliquer pourquoi l'abscisse de ~O~ est $\dfrac{a}{2}$. On note ~y~ son ordonnée.
   b. En écrivant que ~OA^2=OB^2~, montrer que :

      $$y=\dfrac{c-a\cos\beta}{2\sin\beta}$$

   c. En déduire que $R^2=\dfrac{a^2+c^2-2ac\cos\beta}{4\sin^2\beta}$.
   d. Conclure : montrer que $\dfrac{b}{\sin\beta}=2R$.
