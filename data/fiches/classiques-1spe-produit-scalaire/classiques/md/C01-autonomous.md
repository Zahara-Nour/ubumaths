Au Ier siècle, Héron d'Alexandrie démontre une formule qui donne l'aire d'un triangle à partir de ses trois côtés, sans mesurer ni hauteur ni angle. Dans un triangle ~ABC~, on note ~a=BC~, ~b=CA~, ~c=AB~, ~S~ l'aire et $p=\dfrac{a+b+c}{2}$ le demi-périmètre.

Source : Héron d'Alexandrie, Métriques, livre I.

**Rappel** : $S=\dfrac{1}{2}ab\sin\gamma$, où $\gamma$ est l'angle de sommet ~C~.

1. Dans cette question, ~a=13~, ~b=14~ et ~c=15~. Calculer $\cos\gamma$, puis la valeur exacte de ~S~.
2. Démontrer la **formule de Héron**, vraie dans tout triangle : $S=\sqrt{p(p-a)(p-b)(p-c)}$. On pourra exprimer ~16S^2~ en fonction de ~a~, ~b~ et ~c~, puis factoriser des différences de deux carrés.
3. Un arpenteur a mesuré à la chaîne les côtés d'un champ ~ABCD~ et sa diagonale $[AC]$. Calculer l'aire de ce champ en hectares (~1~ ha = ~10000~ m²).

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

4. Parmi tous les triangles dont un côté mesure ~6~ et dont le périmètre est ~16~, lequel a la plus grande aire ? Que vaut-elle ?
