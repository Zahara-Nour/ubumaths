De 1792 à 1798, Delambre et Méchain mesurent le méridien entre Dunkerque et Barcelone avec une chaîne de triangles : très peu de longueurs mesurées au sol, et beaucoup d'angles. La **loi des sinus** donne ensuite toutes les autres longueurs.

Source : J.-B. Delambre et P. Méchain, Base du système métrique décimal, 1806-1810.

Dans un triangle ~ABC~, on note ~a=BC~, ~b=CA~, ~c=AB~, ~S~ l'aire, et $\alpha$, $\beta$, $\gamma$ les angles de sommets ~A~, ~B~, ~C~. **Rappel** : $S=\dfrac{1}{2}ab\sin\gamma$.

1. En écrivant l'aire de trois façons, démontrer la loi des sinus :

   $$\dfrac{a}{\sin\alpha}=\dfrac{b}{\sin\beta}=\dfrac{c}{\sin\gamma}$$

2. On a mesuré ~AB=10~ km et les angles marqués sur la figure. Calculer la distance ~AD~, arrondie au centième.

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

3. Combien de triangles ~ABC~, de formes différentes, vérifient $\alpha=30°$, ~b=8~ et ~a=5~ ? Donner pour chacun la valeur exacte de ~c~ et la mesure de l'angle $\beta$, arrondie au dixième de degré.
4. Soit ~O~ le centre du cercle circonscrit à un triangle ~ABC~ quelconque et ~R~ son rayon. Démontrer que $\dfrac{b}{\sin\beta}=2R$. On pourra se placer dans un repère orthonormé d'origine ~B~ tel que $C(a\,;0)$ et $A(c\cos\beta\,;c\sin\beta)$.
