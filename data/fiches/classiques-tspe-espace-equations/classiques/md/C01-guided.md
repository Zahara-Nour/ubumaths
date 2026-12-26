Quelle est la distance d'un point à un plan ? On la calcule sur un exemple, puis on établit une formule. Elle permettra de loger une boule dans un tétraèdre. Le repère est orthonormé.

```figure
fenetre: -3.7 ; 3.7 ; -1.5 ; 3.2
taille: moyenne
description: Un plan P, un point A hors du plan et son projeté orthogonal H. Un autre point M du plan est relié à A et à H. L'angle AHM est droit.
---
polygone(point(-3.4, -1.127, visible=faux), point(2.2, -1.127, visible=faux), point(3.4, 1.127, visible=faux), point(-2.2, 1.127, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.18, epaisseur=1)
A = point(0.6, 2.649, etiquette="haut")
H = point(0.6, 0, etiquette="bas-droite")
M = point(-1.9, -0.282, etiquette="bas-gauche")
segment(A, H, couleur="orange", epaisseur=2)
segment(A, M, couleur="bleu", epaisseur=2)
segment(H, M, couleur="noir", trait="tirets")
segment(point(0.289, -0.035, visible=faux), point(0.289, 0.247, visible=faux), couleur="orange")
segment(point(0.289, 0.247, visible=faux), point(0.6, 0.283, visible=faux), couleur="orange")
texte(2.85, 0.807, "P")
```

1. On donne le plan ~P~ d'équation $2x-y+2z-3=0$ et le point $A(4\,;-1\,;6)$.
   a. Donner une représentation paramétrique de la droite passant par ~A~ et orthogonale à ~P~. En déduire les coordonnées du projeté orthogonal ~H~ de ~A~ sur ~P~, puis la distance ~AH~.
   b. Soit ~M~ un point de ~P~. Montrer que $AM^2=AH^2+HM^2$. Pourquoi appelle-t-on ~AH~ la distance de ~A~ à ~P~ ?
2. Cas général. Le plan ~R~ a pour équation $ax+by+cz+d=0$, où $\vec{n}\begin{pmatrix}a\\b\\c\end{pmatrix}$ n'est pas nul. On note ~G~ le projeté orthogonal d'un point $E(x_0\,;y_0\,;z_0)$ sur ~R~.
   a. Montrer que $\overrightarrow{EG}=t\,\vec{n}$, avec :

      $$t=-\dfrac{ax_0+by_0+cz_0+d}{a^2+b^2+c^2}$$

   b. En déduire la distance de ~E~ à ~R~ :

      $$EG=\dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$$

      Retrouver ainsi le résultat de la question 1) a).
3. De quel côté du plan ? On pose $k(M)=2x-y+2z-3$ pour tout point $M(x\,;y\,;z)$. On donne $B(1\,;3\,;-1)$.
   a. Calculer $k(A)$, $k(B)$ et la distance de ~B~ à ~P~.
   b. Pour tout réel ~s~ de $[0\,;1]$, on note $M_s$ le point tel que $\overrightarrow{AM_s}=s\,\overrightarrow{AB}$. Exprimer $k(M_s)$ en fonction de ~s~. En quel point le segment $[AB]$ traverse-t-il ~P~ ?
   c. Que nous apprend le signe de $k(M)$ ?
4. Des plans parallèles à ~P~.
   a. Le plan $P'$ a pour équation $2x-y+2z+9=0$. Montrer qu'il est parallèle à ~P~. Calculer la distance d'un point quelconque de $P'$ à ~P~.
   b. Déterminer l'ensemble des points situés à la distance ~2~ de ~P~.
5. Le plan ~Q~ a pour équation $2x+2y-z-3=0$.
   a. Montrer qu'un point $M(x\,;y\,;z)$ est à égale distance de ~P~ et de ~Q~ si et seulement si ~y=z~ ou $4x+y+z-6=0$.
   b. Montrer que les deux plans obtenus ont des vecteurs normaux orthogonaux. On dit qu'ils sont **perpendiculaires**.
6. Une boule dans un tétraèdre. On donne $O(0\,;0\,;0)$, $U(12\,;0\,;0)$, $V(0\,;6\,;0)$ et $W(0\,;0\,;6)$. Une boule de rayon ~r~, à l'intérieur du tétraèdre ~OUVW~, touche ses quatre faces : son centre $\Omega$ est à la distance ~r~ de chacun des quatre plans.
   a. Vérifier que le plan $(UVW)$ a pour équation $x+2y+2z-12=0$.
   b. Justifier que $\Omega$ a pour coordonnées $(r\,;r\,;r)$. Calculer ~r~.
   c. Contrôler ce résultat. Calculer le volume du tétraèdre, puis l'aire du triangle ~UVW~ à l'aide de la distance de ~O~ à $(UVW)$. Découper enfin ~OUVW~ en quatre tétraèdres de sommet $\Omega$.
