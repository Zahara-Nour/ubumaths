Dans un triangle, les trois hauteurs se coupent toujours en un même point. Dans un tétraèdre ~ABCD~, la **hauteur** issue de ~A~ est la droite qui passe par ~A~ et qui est orthogonale au plan $(BCD)$. Les quatre hauteurs se coupent-elles ?

```figure
fenetre: -3.7 ; 4.1 ; -2.2 ; 4.5
taille: moyenne
description: Un tétraèdre ABCD et sa hauteur issue de A, en orange. Elle coupe le plan BCD à angle droit au point A'.
---
A = point(0.4, 3.734, etiquette="haut")
B = point(-3, -0.254, etiquette="gauche")
C = point(1.8, -1.479, etiquette="bas")
D = point(3.4, 0.592, etiquette="droite")
A' = point(0.4, -0.254, etiquette="bas")
segment(A, B, couleur="bleu", epaisseur=2)
segment(A, C, couleur="bleu", epaisseur=2)
segment(A, D, couleur="bleu", epaisseur=2)
segment(B, C, couleur="bleu", epaisseur=2)
segment(C, D, couleur="bleu", epaisseur=2)
segment(B, D, couleur="bleu", trait="tirets")
segment(B, A', couleur="gris", trait="tirets")
segment(A, A', couleur="orange", epaisseur=2, trait="tirets")
segment(point(0.1, -0.254, visible=faux), point(0.1, 0.018, visible=faux), couleur="orange")
segment(point(0.1, 0.018, visible=faux), point(0.4, 0.018, visible=faux), couleur="orange")
```

Deux arêtes sont **opposées** si elles n'ont aucun sommet commun, comme $[AB]$ et $[CD]$.

1. Une identité. On pose $\vec{b}=\overrightarrow{AB}$, $\vec{c}=\overrightarrow{AC}$ et $\vec{d}=\overrightarrow{AD}$.
   a. Montrer que $\overrightarrow{AB}\cdot\overrightarrow{CD}+\overrightarrow{AC}\cdot\overrightarrow{DB}+\overrightarrow{AD}\cdot\overrightarrow{BC}=0$.
   b. Deux couples d'arêtes opposées sont orthogonales. Que dire du troisième couple ?
2. On suppose que les hauteurs issues de ~A~ et de ~B~ ont un point commun ~H~. Calculer $\overrightarrow{AH}\cdot\overrightarrow{CD}$ et $\overrightarrow{BH}\cdot\overrightarrow{CD}$. En déduire que $(AB)$ et $(CD)$ sont orthogonales.
3. Réciproquement, on suppose que $(AB)$ et $(CD)$ sont orthogonales. On note ~P~ le plan passant par ~A~ et de vecteur normal $\overrightarrow{CD}$.
   a. Montrer que ~P~ contient ~B~, puis les hauteurs issues de ~A~ et de ~B~.
   b. Montrer que ces deux hauteurs ne sont pas parallèles. Conclure.
4. On suppose que les arêtes opposées sont orthogonales deux à deux.
   a. Les hauteurs issues de ~A~ et de ~B~ se coupent en ~H~. Montrer que $\overrightarrow{CH}\cdot\overrightarrow{BD}=0$ et $\overrightarrow{CH}\cdot\overrightarrow{AD}=0$. En déduire que ~H~ est sur la hauteur issue de ~C~.
   b. Montrer que ~H~ est aussi sur la hauteur issue de ~D~. Énoncer la condition pour que les quatre hauteurs aient un point commun. Le tétraèdre est alors dit **orthocentrique**.
5. Deux exemples, dans un repère orthonormé.
   a. On donne $A(-2\,;0\,;0)$, $B(3\,;0\,;0)$, $C(0\,;3\,;0)$ et $D(0\,;2\,;2)$. Montrer que ~ABCD~ est orthocentrique et vérifier que $H(0\,;2\,;1)$ est sur les quatre hauteurs.
   b. On donne $E(0\,;0\,;0)$, $F(1\,;0\,;0)$, $G(1\,;1\,;0)$ et $K(1\,;1\,;1)$, sommets d'un cube. Quelles hauteurs du tétraèdre ~EFGK~ coupent celle issue de ~E~ ?
6. Un test au mètre ruban.
   a. Montrer l'égalité suivante :

      $$AC^2+BD^2-AD^2-BC^2=-2\,\overrightarrow{AB}\cdot\overrightarrow{CD}$$

   b. En déduire que ~ABCD~ est orthocentrique si et seulement si :

      $$AB^2+CD^2=AC^2+BD^2=AD^2+BC^2$$

      Le vérifier sur l'exemple de la question 5) a). Un tétraèdre régulier est-il orthocentrique ?
