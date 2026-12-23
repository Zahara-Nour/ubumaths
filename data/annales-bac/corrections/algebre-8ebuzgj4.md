1. L'abscisse est comprise entre ~1~ et ~4~, l'ordonnée entre ~5~ et ~6~ : l'ensemble est l'intérieur d'un rectangle. Les côtés horizontaux sont compris (~5<=y<=6~), sans leurs extrémités ; les côtés verticaux, en tirets, sont exclus (~1<x<4~).

   ```figure
   fenetre: -1 ; 6 ; -1 ; 7
   axes: oui
   grille: 1
   description: Rectangle colorié, d'abscisses entre 1 et 4 et d'ordonnées entre 5 et 6, côtés verticaux en tirets.
   ---
   A = point(1, 5, visible=faux)
   B = point(4, 5, visible=faux)
   C = point(4, 6, visible=faux)
   D = point(1, 6, visible=faux)
   polygone(A, B, C, D, remplissage="bleu", couleur="bleu", trait="tirets", opacite_fond=0.2)
   segment(A, B, couleur="bleu")
   segment(D, C, couleur="bleu")
   ```
2. On résout d'abord les deux encadrements.

   $$\begin{align*}1\leqslant 2x+1\leqslant 4 &\iff 0\leqslant 2x\leqslant 3\\
   &\iff 0\leqslant x\leqslant \dfrac{3}{2}\end{align*}$$

   Pour ~y~, on divise par ~-5~, qui est négatif : les inégalités changent de sens.

   $$\begin{align*}5<2-5y<6 &\iff 3<-5y<4\\
   &\iff -\dfrac{4}{5}<y<-\dfrac{3}{5}\end{align*}$$

   L'ensemble est encore l'intérieur d'un rectangle. Cette fois, les côtés verticaux sont compris, sans leurs extrémités, et les côtés horizontaux, en tirets, sont exclus.

   ```figure
   fenetre: -0.6 ; 2 ; -1.2 ; 0.6
   axes: oui
   grille: 0.2
   graduations: 1
   description: Rectangle d'abscisses entre 0 et 1,5 et d'ordonnées entre -0,8 et -0,6, côtés horizontaux en tirets.
   ---
   A = point(0, -0.8, visible=faux)
   B = point(1.5, -0.8, visible=faux)
   C = point(1.5, -0.6, visible=faux)
   D = point(0, -0.6, visible=faux)
   polygone(A, B, C, D, remplissage="bleu", couleur="bleu", trait="tirets", opacite_fond=0.2)
   segment(A, D, couleur="bleu")
   segment(B, C, couleur="bleu")
   ```
