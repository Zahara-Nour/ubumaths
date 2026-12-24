1.
   1. **Affirmation 1 : vraie.**

      D'après son équation, le plan $(P)$ a pour vecteur normal $\vec{n}\,(-1\,;\,1\,;\,-5)$. Or $\overrightarrow{AB}\,$ a pour coordonnées $(2-3\,;\,1-0\,;\,-3-2)$, c'est-à-dire $(-1\,;\,1\,;\,-5)$. Donc $\overrightarrow{AB}\,=\,\vec{n}$, et la droite $(AB)$ est orthogonale au plan $(P)$.

      Le milieu $M$ de $[AB]$ a pour coordonnées :

      $$\left(\dfrac{3+2}{2}\,;\,\dfrac{0+1}{2}\,;\,\dfrac{2-3}{2}\right)$$

      donc $M(2{,}5\,;\,0{,}5\,;\,-0{,}5)$. On remplace dans l'équation de $(P)$ :

      $$-2{,}5+0{,}5-5\times(-0{,}5)-0{,}5=0$$

      Donc $M$ appartient à $(P)$. L'affirmation est vraie.
   2. **Affirmation 2 : fausse.**

      La droite $(AB)$ passe par $A(3\,;\,0\,;\,2)$ et a pour vecteur directeur $\overrightarrow{AB}\,(-1\,;\,1\,;\,-5)$. Une représentation paramétrique est :

      $$\begin{cases}x=3-s\\
      y=s\\
      z=2-5s\end{cases}\quad\text{où }s\in\mathbb{R}$$

      Pour tout point de $(AB)$, on a donc $x+y=3-s+s=3$.

      Pour tout point de $(d)$, on a $x+y=t-1{,}5-t=-1{,}5$.

      Un point commun aux deux droites vérifierait à la fois $x+y=3$ et $x+y=-1{,}5$ : c'est impossible. Les droites $(d)$ et $(AB)$ n'ont aucun point commun, elles ne sont pas sécantes.
   3. **Affirmation 3 : vraie.**

      On calcule d'abord $\overrightarrow{CA}\,(1{,}5\,;\,3\,;\,3)$ et $\overrightarrow{CB}\,(0{,}5\,;\,4\,;\,-2)$.

      Leur produit scalaire est, dans un repère orthonormé :

      $$\begin{array}{rcl}\overrightarrow{CA}\,\cdot\,\overrightarrow{CB}&=&1{,}5\times0{,}5+3\times4\\
      &&+3\times(-2)\\
      &=&6{,}75\end{array}$$

      Les longueurs sont :

      $$CA=\sqrt{1{,}5^2+3^2+3^2}=\sqrt{20{,}25}=4{,}5$$

      et

      $$CB=\sqrt{0{,}5^2+4^2+(-2)^2}=\sqrt{20{,}25}=4{,}5.$$

      Or $\overrightarrow{CA}\,\cdot\,\overrightarrow{CB}\,=CA\times CB\times\cos\widehat{ACB}$. On en déduit :

      $$\cos\widehat{ACB}=\dfrac{6{,}75}{4{,}5\times4{,}5}=\dfrac{1}{3}$$

      À la calculatrice, l'angle $\widehat{ACB}$ mesure environ $70{,}53\text{°}$, soit $70{,}5\text{°}$ en arrondissant à $10^{-1}$.
2. **Affirmation 4 : vraie.**

   **Porte A.** L'ordre compte et les symboles sont différents. Un code est donc un triplet d'éléments distincts d'un ensemble à 8 éléments. Il y en a $8\times7\times6=336$.

   **Porte B.** L'ordre ne compte pas et les symboles sont différents. Un code est donc une combinaison de 4 éléments d'un ensemble à 8 éléments. Le nombre de ces combinaisons est :

   $$\dfrac{8\times7\times6\times5}{4\times3\times2\times1}=70$$

   Les choix sont équiprobables. Clotilde ouvre donc la porte A avec la probabilité $\dfrac{1}{336}$, et Titouan ouvre la porte B avec la probabilité $\dfrac{1}{70}$.

   Comme $70<336$, on a $\dfrac{1}{70}>\dfrac{1}{336}$ : Titouan a plus de chances d'ouvrir sa porte que Clotilde.
