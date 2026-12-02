On étudie les variations de ~B~, puis on applique le corollaire du théorème des valeurs intermédiaires sur chaque intervalle où ~B~ est strictement monotone : on obtient une solution par intervalle, qu'on encadre à la calculatrice.

1.
   a. ~B'(x)=-3x^2+6x+9~. On développe la forme proposée :

      $$\begin{align*} -3(x-3)(x+1) &= -3(x^2+x-3x-3) \\ &= -3(x^2-2x-3) \\ &= -3x^2+6x+9 \end{align*}$$

      On a bien ~B'(x)=-3(x-3)(x+1)~.

   b. Sur $[0\,;5]$, ~x+1>0~ : ~B'(x)~ est du signe de ~-3(x-3)~, c'est-à-dire positif pour ~x<3~, nul en ~3~, négatif pour ~x>3~.

      ~B(0)=-21~, ~B(3)=-27+27+27-21=6~ et ~B(5)=-125+75+45-21=-26~.

      ```variation
      variable: x
      domain: 0, 3, 5

      sign: B'(x)
        0,3: +
        3: z
        3,5: -

      variation: B(x)
        0: -21, bottom
        3: 6, top
        5: -26, bottom
      ```

2. **Sur $[0\,;3]$** :

   - ~B~ est continue sur $[0\,;3]$ ;
   - ~B~ est strictement croissante sur $[0\,;3]$ ;
   - ~0~ est compris entre ~B(0)=-21~ et ~B(3)=6~.

   D'après le corollaire du théorème des valeurs intermédiaires, l'équation ~B(x)=0~ admet une unique solution ~\alpha~ dans $[0\,;3]$.

   **Sur $[3\,;5]$** :

   - ~B~ est continue sur $[3\,;5]$ ;
   - ~B~ est strictement décroissante sur $[3\,;5]$ ;
   - ~0~ est compris entre ~B(3)=6~ et ~B(5)=-26~.

   De même, l'équation ~B(x)=0~ admet une unique solution ~\beta~ dans $[3\,;5]$.

   Comme ~B(3)=6~ n'est pas nul, ~\alpha~ et ~\beta~ sont distinctes : l'équation ~B(x)=0~ admet exactement deux solutions dans $[0\,;5]$.

3. À la calculatrice (tableau de valeurs de pas ~0.01~) :

   - $B(1.89)\approx-0.025$ est négatif et $B(1.90)\approx0.071$ est positif, donc ~1.89<\alpha<1.90~ ;
   - $B(3.93)\approx0.006$ est positif et $B(3.94)\approx-0.132$ est négatif, donc ~3.93<\beta<3.94~.

4.
   a. Sur $[0\,;3]$, ~B~ est strictement croissante et s'annule en ~\alpha~ : ~B(x)<0~ pour ~x<\alpha~ et ~B(x)>0~ pour ~\alpha<x<=3~. Sur $[3\,;5]$, ~B~ est strictement décroissante et s'annule en ~\beta~ : ~B(x)>0~ pour ~3<=x<\beta~ et ~B(x)<0~ pour ~x>\beta~.

      Donc ~B(x)>0~ si et seulement si $x\in\,]\alpha\,;\beta[$.

   b. ~x~ est un nombre de centaines d'objets : ~100x~ objets. On a ~189<100\alpha<190~ et ~393<100\beta<394~ ; plus précisément, $100\alpha\approx189.3$ et $100\beta\approx393.05$. L'entreprise est rentable lorsqu'elle fabrique **de ~190~ à ~393~ objets par jour**.

   ```courbe
   x: -0.5 ; 5.5
   y: -28 ; 10
   grille: 1 ; 4
   B(x) = -x^3+3*x^2+9*x-21 sur [0 ; 5]   bleu   nom=C_B
   points: S(3 ; 6)
   description: Courbe de B sur [0 ; 5] : elle monte de -21 à 6 en x = 3, puis descend jusqu'à -26 ; elle coupe l'axe des abscisses vers 1.89 et vers 3.93.
   ```
