*Pour chacune des affirmations suivantes, indiquer si elle est vraie ou fausse. Chaque réponse doit être justifiée. Une réponse non justifiée ne rapporte aucun point.*

1. Soient $E$ et $F$ les ensembles $E=\{1\,;\,2\,;\,3\,;\,4\,;\,5\,;\,6\,;\,7\}$ et

   $F=\{0\,;\,1\,;\,2\,;\,3\,;\,4\,;\,5\,;\,6\,;\,7\,;\,8\,;\,9\}$.

   **Affirmation n° 1 :** Il y a davantage de 3-uplets d'éléments distincts de $E$ que de combinaisons à 4 éléments de $F$.
2. Dans le repère orthonormé ci-dessous, on a représenté la fonction carré, notée $f$, ainsi que le carré $ABCD$ de côté 3.

   ```figure
   fenetre: -4.5 ; 4.5 ; -1 ; 10
   axes: oui
   graduations: 1
   description: Parabole de la fonction carré, en rouge, et carré ABCD de côté 3, en bleu : A est à l'origine, B sur l'axe des abscisses, D sur l'axe des ordonnées. La zone comprise entre la parabole, l'axe des abscisses et la droite x = 3 est hachurée.
   ---
   h1 = segment(point(0.5, 0.25, visible=faux), point(0.75, 0, visible=faux), couleur="noir", epaisseur=1)
   h2 = segment(point(0.823, 0.677, visible=faux), point(1.5, 0, visible=faux), couleur="noir", epaisseur=1)
   h3 = segment(point(1.081, 1.169, visible=faux), point(2.25, 0, visible=faux), couleur="noir", epaisseur=1)
   h4 = segment(point(1.303, 1.697, visible=faux), point(3.0, 0, visible=faux), couleur="noir", epaisseur=1)
   h5 = segment(point(1.5, 2.25, visible=faux), point(3, 0.75, visible=faux), couleur="noir", epaisseur=1)
   h6 = segment(point(1.679, 2.821, visible=faux), point(3, 1.5, visible=faux), couleur="noir", epaisseur=1)
   h7 = segment(point(1.845, 3.405, visible=faux), point(3, 2.25, visible=faux), couleur="noir", epaisseur=1)
   h8 = segment(point(2.0, 4.0, visible=faux), point(3, 3.0, visible=faux), couleur="noir", epaisseur=1)
   h9 = segment(point(2.146, 4.604, visible=faux), point(3, 3.75, visible=faux), couleur="noir", epaisseur=1)
   h10 = segment(point(2.284, 5.216, visible=faux), point(3, 4.5, visible=faux), couleur="noir", epaisseur=1)
   h11 = segment(point(2.415, 5.835, visible=faux), point(3, 5.25, visible=faux), couleur="noir", epaisseur=1)
   h12 = segment(point(2.541, 6.459, visible=faux), point(3, 6.0, visible=faux), couleur="noir", epaisseur=1)
   h13 = segment(point(2.662, 7.088, visible=faux), point(3, 6.75, visible=faux), couleur="noir", epaisseur=1)
   h14 = segment(point(2.779, 7.721, visible=faux), point(3, 7.5, visible=faux), couleur="noir", epaisseur=1)
   h15 = segment(point(2.891, 8.359, visible=faux), point(3, 8.25, visible=faux), couleur="noir", epaisseur=1)
   bord = segment(point(3, 0, visible=faux), point(3, 9, visible=faux), couleur="noir", epaisseur=1.5)
   carre1 = polygone(point(0, 0, visible=faux), point(3, 0, visible=faux), point(3, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
   pour i de 0 a 61:
     segment(point(-3.1 + i*0.1, (-3.1 + i*0.1)^2, visible=faux), point(-3 + i*0.1, (-3 + i*0.1)^2, visible=faux), couleur="rouge", epaisseur=2)
   A = point(0, 0, couleur="bleu", etiquette="bas-gauche")
   B = point(3, 0, couleur="bleu", etiquette="bas-droite")
   C = point(3, 3, couleur="bleu", etiquette="droite")
   D = point(0, 3, couleur="bleu", etiquette="haut-gauche")
   ```

   **Affirmation n° 2 :** La zone hachurée et le carré $ABCD$ ont la même aire.
3. On considère l'intégrale $J$ ci-dessous :

   $$J=\displaystyle\int_1^2x\ln(x)\,\mathrm{d}x.$$

   **Affirmation n° 3 :** Une intégration par parties permet d'obtenir : $J=\dfrac{7}{11}$.
4. Sur $\mathbb{R}$, on considère l'équation différentielle

   $$(E):\quad y'=2y-\mathrm{e}^{x}.$$

   **Affirmation n° 4 :** La fonction $f$ définie sur $\mathbb{R}$ par $f(x)=\mathrm{e}^{x}+\mathrm{e}^{2x}$ est solution de l'équation différentielle $(E)$.
5. Soit $x$ donné dans $[0\,;\,1[$. On considère la suite $(u_n)$ définie pour tout entier naturel $n$ par :

   $$u_n=(x-1)\,\mathrm{e}^{n}+\cos(n).$$

   **Affirmation n° 5 :** La suite $(u_n)$ diverge vers $-\infty$.
