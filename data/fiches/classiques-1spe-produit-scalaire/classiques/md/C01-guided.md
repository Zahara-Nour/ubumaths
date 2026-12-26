Au Ier siècle, Héron d'Alexandrie démontre une formule qui donne l'aire d'un triangle à partir de ses trois côtés, sans mesurer ni hauteur ni angle. Dans un triangle ~ABC~, on note ~a=BC~, ~b=CA~, ~c=AB~ et ~S~ l'aire.

Source : Héron d'Alexandrie, Métriques, livre I.

**Rappel** : $S=\dfrac{1}{2}ab\sin\gamma$, où $\gamma$ est l'angle de sommet ~C~.

1. Un exemple : ~a=13~, ~b=14~ et ~c=15~.
   a. À l'aide de la formule d'Al-Kashi, calculer $\cos\gamma$.
   b. En déduire la valeur exacte de $\sin\gamma$, puis celle de ~S~.
2. Le cas général : ~a~, ~b~ et ~c~ sont les côtés d'un triangle quelconque.
   a. Exprimer $\cos\gamma$ en fonction de ~a~, ~b~ et ~c~.
   b. Montrer que $4S^2=a^2b^2-a^2b^2\cos^2\gamma$.
   c. En déduire que $16S^2=4a^2b^2-(a^2+b^2-c^2)^2$.
   d. Le membre de droite est une différence de deux carrés. Montrer que $16S^2=\left((a+b)^2-c^2\right)\left(c^2-(a-b)^2\right)$.
   e. En factorisant de nouveau, montrer que ~16S^2~ est égal à $(a+b+c)(a+b-c)(c+a-b)(c-a+b)$.
3. La formule de Héron. On note ~p~ le demi-périmètre du triangle : $p=\dfrac{a+b+c}{2}$.
   a. Montrer que ~a+b-c=2(p-c)~. Écrire de même ~c+a-b~ et ~c-a+b~.
   b. En déduire que $S=\sqrt{p(p-a)(p-b)(p-c)}$.
   c. Retrouver ainsi l'aire du triangle de la question 1), puis calculer l'aire exacte d'un triangle de côtés ~7~, ~8~ et ~9~ et son arrondi au centième.
4. La fonction `aire(a, b, c)` doit renvoyer l'aire du triangle de côtés ~a~, ~b~ et ~c~. Compléter les pointillés.

   ```python
   from math import sqrt

   def aire(a, b, c):
       p = .........
       return sqrt(.........)
   ```

5. Un arpenteur a mesuré à la chaîne les côtés d'un champ ~ABCD~ et sa diagonale $[AC]$.

   ```figure
   fenetre: -1.5 ; 18 ; -5 ; 12.8
   taille: moyenne
   description: Un champ à quatre côtés ABCD et sa diagonale AC. AB mesure 130 m, BC 140 m, CD 40 m, DA 130 m et AC 150 m.
   ---
   A = point(0, 0, etiquette="gauche")
   B = point(6.6, 11.2, etiquette="haut")
   C = point(15, 0, etiquette="droite")
   D = point(12.6, -3.2, etiquette="bas")
   polygone(A, B, C, D, couleur="vert", remplissage="vert", opacite_fond=0.15, epaisseur=2)
   segment(A, C, couleur="noir", trait="tirets")
   texte(2.8, 6.1, "130 m", ancre="droite")
   texte(11.3, 6.1, "140 m", ancre="gauche")
   texte(14.4, -1.9, "40 m", ancre="gauche")
   texte(5.8, -2.1, "130 m", ancre="haut")
   texte(7, 0.5, "150 m", ancre="bas")
   ```

   a. Calculer l'aire de chacun des triangles ~ABC~ et ~ACD~.
   b. En déduire l'aire du champ, en mètres carrés puis en hectares (~1~ ha = ~10000~ m²).
6. Un problème de maximum. On considère les triangles dont un côté mesure ~a=6~ et dont le périmètre est ~16~.
   a. Montrer que ~b+c=10~, puis que ~S^2=16(bc-16)~.
   b. Exprimer ~bc~ en fonction de ~b~ seulement. Pour quelle valeur de ~b~ ce produit est-il maximal ?
   c. Quel est le triangle d'aire maximale, et que vaut cette aire ?
