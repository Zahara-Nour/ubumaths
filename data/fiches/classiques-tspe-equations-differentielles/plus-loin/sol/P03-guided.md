On ne trouve pas de formule pour ~x~ et ~y~. On utilise le signe des dérivées, puis une quantité constante, puis des primitives.

1.
   a. Les solutions de $x'=2x$ sont **les fonctions $t\mapsto Ce^{2t}$, où ~C~ est un réel**. Ici $C=x(0)>0$, et $e^{2t}$ tend vers $+\infty$ : sans prédateurs, **les proies se multiplient sans limite**.

   b. Avec ~x=0~, la seconde équation devient $y'=-3y$. Ses solutions sont **les fonctions $t\mapsto Ce^{-3t}$, où ~C~ est un réel**. Comme $e^{-3t}$ tend vers ~0~, sans proies, **les prédateurs disparaissent peu à peu**.

2.
   a. Des fonctions constantes ont des dérivées nulles. On cherche donc ~x>0~ et ~y>0~ tels que ~x(2-y)=0~ et ~y(x-3)=0~. Comme $x\neq0$, on a ~2-y=0~ ; comme $y\neq0$, on a ~x-3=0~. L'équilibre est **~x=3~ et ~y=2~**.

   b. Comme $x(t)>0$, $x'(t)$ a le signe de $2-y(t)$ : les proies augmentent quand ~y<2~ et diminuent quand ~y>2~. Comme $y(t)>0$, $y'(t)$ a le signe de $x(t)-3$ : les prédateurs augmentent quand ~x>3~ et diminuent quand ~x<3~.

      | Zone | Proies | Prédateurs |
      | --- | --- | --- |
      | $x>3$ et $y<2$ | augmentent | augmentent |
      | $x>3$ et $y>2$ | diminuent | augmentent |
      | $x<3$ et $y>2$ | diminuent | diminuent |
      | $x<3$ et $y<2$ | augmentent | diminuent |

   c. Dans la zone de départ, ~x~ et ~y~ augmentent : ~x~ reste supérieur à ~3~, et le point ne peut sortir que si ~y~ dépasse ~2~. En raisonnant de même dans chaque zone, on obtient **un seul ordre possible, celui du tableau**, puis un retour à la première zone.

      - Les proies sont abondantes : les prédateurs augmentent.
      - Les prédateurs deviennent nombreux : les proies diminuent.
      - Les proies manquent : les prédateurs diminuent à leur tour.
      - Les prédateurs sont rares : les proies augmentent de nouveau, et tout recommence.

3. Les fonctions ~x~ et ~y~ sont dérivables et strictement positives, donc ~H~ est dérivable. La dérivée de $\ln(x)$ est $\dfrac{x'}{x}=2-y$ et celle de $\ln(y)$ est $\dfrac{y'}{y}=x-3$. Donc :

   $$\begin{align*} H' &= x'-3(2-y)+y'-2(x-3) \\ &= x(2-y)-3(2-y) \\ &+y(x-3)-2(x-3) \\ &= (x-3)(2-y)+(y-2)(x-3) \\ &= 0 \end{align*}$$

   car $y-2=-(2-y)$. **La fonction ~H~ est donc constante sur $[0\,;+\infty[$.**

4.
   a. La fonction ~H~ est constante. Pour tout $t\geqslant0$, comme $\ln(1)=0$ :

      $$H(t)=H(0)=3-3\ln(3)+1$$

      Donc **$H(t)=4-3\ln(3)$**, soit environ ~0.704~.

   b. Pour tout ~u>0~, $g'(u)=1-\dfrac{3}{u}=\dfrac{u-3}{u}$, du signe de ~u-3~. La fonction ~g~ est strictement décroissante sur $]0\,;3]$, puis strictement croissante sur $[3\,;+\infty[$. **Son minimum est $g(3)=3-3\ln(3)$, atteint en ~3~.**

      Pour tout $t\geqslant0$, on a donc $g(x(t))\geqslant3-3\ln(3)$. Or $h(y(t))=H(t)-g(x(t))$, donc :

      $$\begin{align*} h(y(t)) &\leqslant 4-3\ln(3)-(3-3\ln(3)) \\ &= 1 \end{align*}$$

   c. Pour tout ~u>0~, $h'(u)=1-\dfrac{2}{u}=\dfrac{u-2}{u}$, du signe de ~u-2~. La fonction ~h~ est **strictement décroissante sur $]0\,;2]$, puis strictement croissante sur $[2\,;+\infty[$**.

      - Sur $]0\,;2]$, on a $h(1)=1-2\ln(1)=1$. Comme ~h~ est strictement décroissante, ~1~ est la seule solution.
      - Sur $[2\,;+\infty[$, ~h~ est continue et strictement croissante, avec $h(2)=2-2\ln(2)\approx0.61$ et $h(4)=4-2\ln(4)\approx1.23$. Comme ~1~ est compris entre ces deux valeurs, le théorème des valeurs intermédiaires donne une solution $\beta$ unique dans $[2\,;4]$. Après ~4~, ~h~ dépasse $h(4)>1$ : il n'y en a pas d'autre.

      La calculatrice donne $h(3.51)\approx0.999$ et $h(3.52)\approx1.003$, donc **$3.51<\beta<3.52$**.

      D'après les variations de ~h~, on a ~h(u)>1~ si ~u<1~ ou si $u>\beta$. Comme $h(y(t))\leqslant1$, on obtient $1\leqslant y(t)\leqslant\beta$, donc **$1\leqslant y(t)\leqslant3.52$**.

   d. D'après la question c), le minimum de ~h~ est $h(2)=2-2\ln(2)$. Pour tout $t\geqslant0$ :

      $$\begin{align*} g(x(t)) &= H(t)-h(y(t)) \\ &\leqslant 4-3\ln(3)-(2-2\ln(2)) \\ &= 2+2\ln(2)-3\ln(3) \end{align*}$$

      La fonction ~g~ décroît jusqu'à ~3~, puis croît. L'inégalité n'est donc vraie qu'entre les deux solutions données : **$1.72\leqslant x(t)\leqslant4.80$**.

      Les proies ne descendent jamais au-dessous de ~1.72~ millier de tonnes, ni les prédateurs au-dessous de ~1~ millier de tonnes : **aucune des deux espèces ne disparaît**.

      La figure montre tous les points pour lesquels la quantité vaut $4-3\ln(3)$. Le point $\left(x(t)\,;y(t)\right)$ parcourt cette courbe fermée dans le sens des flèches, autour de l'équilibre ~E~.

      ```figure
      fenetre: -0.75 ; 6 ; -0.75 ; 4.6
      taille: grande
      description: Une courbe fermée, en forme d'œuf, entoure le point E(3 ; 2). Elle part du point A(3 ; 1), en bas, et se parcourt dans le sens inverse des aiguilles d'une montre : à droite, en haut, puis à gauche. Les droites d'équations x = 3 et y = 2, en pointillé, passent par E.
      ---
      segment(point(-0.2000, 0.0000, visible=faux), point(5.7000, 0.0000, visible=faux), couleur="gris")
      segment(point(5.5559, -0.0696, visible=faux), point(5.7000, 0.0000, visible=faux), couleur="gris")
      segment(point(5.5559, 0.0696, visible=faux), point(5.7000, 0.0000, visible=faux), couleur="gris")
      segment(point(0.0000, -0.2000, visible=faux), point(0.0000, 4.3000, visible=faux), couleur="gris")
      segment(point(0.0696, 4.1559, visible=faux), point(0.0000, 4.3000, visible=faux), couleur="gris")
      segment(point(-0.0696, 4.1559, visible=faux), point(0.0000, 4.3000, visible=faux), couleur="gris")
      segment(point(1, -0.06, visible=faux), point(1, 0.06, visible=faux), couleur="gris")
      texte(1, -0.3, "1", couleur="noir")
      segment(point(2, -0.06, visible=faux), point(2, 0.06, visible=faux), couleur="gris")
      texte(2, -0.3, "2", couleur="noir")
      segment(point(3, -0.06, visible=faux), point(3, 0.06, visible=faux), couleur="gris")
      texte(3, -0.3, "3", couleur="noir")
      segment(point(4, -0.06, visible=faux), point(4, 0.06, visible=faux), couleur="gris")
      texte(4, -0.3, "4", couleur="noir")
      segment(point(5, -0.06, visible=faux), point(5, 0.06, visible=faux), couleur="gris")
      texte(5, -0.3, "5", couleur="noir")
      segment(point(-0.06, 1, visible=faux), point(0.06, 1, visible=faux), couleur="gris")
      texte(-0.3, 1, "1", couleur="noir")
      segment(point(-0.06, 2, visible=faux), point(0.06, 2, visible=faux), couleur="gris")
      texte(-0.3, 2, "2", couleur="noir")
      segment(point(-0.06, 3, visible=faux), point(0.06, 3, visible=faux), couleur="gris")
      texte(-0.3, 3, "3", couleur="noir")
      segment(point(-0.06, 4, visible=faux), point(0.06, 4, visible=faux), couleur="gris")
      texte(-0.3, 4, "4", couleur="noir")
      segment(point(3, 0, visible=faux), point(3, 4.1, visible=faux), couleur="gris", trait="pointilles")
      segment(point(0, 2, visible=faux), point(5.5, 2, visible=faux), couleur="gris", trait="pointilles")
      C0 = point(3.0000, 1.0000, visible=faux)
      C1 = point(3.1049, 1.0018, visible=faux)
      C2 = point(3.2110, 1.0071, visible=faux)
      C3 = point(3.3197, 1.0162, visible=faux)
      C4 = point(3.4322, 1.0293, visible=faux)
      C5 = point(3.5501, 1.0472, visible=faux)
      C6 = point(3.6750, 1.0710, visible=faux)
      C7 = point(3.8082, 1.1024, visible=faux)
      C8 = point(3.9509, 1.1438, visible=faux)
      C9 = point(4.1031, 1.1986, visible=faux)
      C10 = point(4.2623, 1.2712, visible=faux)
      C11 = point(4.4222, 1.3668, visible=faux)
      C12 = point(4.5705, 1.4897, visible=faux)
      C13 = point(4.6901, 1.6408, visible=faux)
      C14 = point(4.7655, 1.8144, visible=faux)
      C15 = point(4.7901, 2.0000, visible=faux)
      C16 = point(4.7683, 2.1859, visible=faux)
      C17 = point(4.7100, 2.3635, visible=faux)
      C18 = point(4.6261, 2.5283, visible=faux)
      C19 = point(4.5248, 2.6789, visible=faux)
      C20 = point(4.4120, 2.8152, visible=faux)
      C21 = point(4.2914, 2.9382, visible=faux)
      C22 = point(4.1649, 3.0489, visible=faux)
      C23 = point(4.0338, 3.1481, visible=faux)
      C24 = point(3.8983, 3.2364, visible=faux)
      C25 = point(3.7586, 3.3140, visible=faux)
      C26 = point(3.6147, 3.3806, visible=faux)
      C27 = point(3.4664, 3.4354, visible=faux)
      C28 = point(3.3139, 3.4769, visible=faux)
      C29 = point(3.1580, 3.5035, visible=faux)
      C30 = point(3.0000, 3.5129, visible=faux)
      C31 = point(2.8420, 3.5028, visible=faux)
      C32 = point(2.6872, 3.4718, visible=faux)
      C33 = point(2.5388, 3.4193, visible=faux)
      C34 = point(2.4005, 3.3465, visible=faux)
      C35 = point(2.2748, 3.2561, visible=faux)
      C36 = point(2.1633, 3.1516, visible=faux)
      C37 = point(2.0664, 3.0368, visible=faux)
      C38 = point(1.9836, 2.9152, visible=faux)
      C39 = point(1.9139, 2.7891, visible=faux)
      C40 = point(1.8560, 2.6605, visible=faux)
      C41 = point(1.8092, 2.5302, visible=faux)
      C42 = point(1.7725, 2.3988, visible=faux)
      C43 = point(1.7458, 2.2666, visible=faux)
      C44 = point(1.7292, 2.1336, visible=faux)
      C45 = point(1.7235, 2.0000, visible=faux)
      C46 = point(1.7298, 1.8665, visible=faux)
      C47 = point(1.7501, 1.7343, visible=faux)
      C48 = point(1.7867, 1.6058, visible=faux)
      C49 = point(1.8416, 1.4842, visible=faux)
      C50 = point(1.9155, 1.3739, visible=faux)
      C51 = point(2.0070, 1.2786, visible=faux)
      C52 = point(2.1120, 1.2004, visible=faux)
      C53 = point(2.2250, 1.1393, visible=faux)
      C54 = point(2.3412, 1.0932, visible=faux)
      C55 = point(2.4570, 1.0594, visible=faux)
      C56 = point(2.5705, 1.0353, visible=faux)
      C57 = point(2.6811, 1.0186, visible=faux)
      C58 = point(2.7891, 1.0078, visible=faux)
      C59 = point(2.8951, 1.0019, visible=faux)
      segment(C0, C1, couleur="bleu", epaisseur=2)
      segment(C1, C2, couleur="bleu", epaisseur=2)
      segment(C2, C3, couleur="bleu", epaisseur=2)
      segment(C3, C4, couleur="bleu", epaisseur=2)
      segment(C4, C5, couleur="bleu", epaisseur=2)
      segment(C5, C6, couleur="bleu", epaisseur=2)
      segment(C6, C7, couleur="bleu", epaisseur=2)
      segment(C7, C8, couleur="bleu", epaisseur=2)
      segment(C8, C9, couleur="bleu", epaisseur=2)
      segment(point(3.9631, 1.0557, visible=faux), point(4.1031, 1.1986, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3.9041, 1.2194, visible=faux), point(4.1031, 1.1986, visible=faux), couleur="bleu", epaisseur=2)
      segment(C9, C10, couleur="bleu", epaisseur=2)
      segment(C10, C11, couleur="bleu", epaisseur=2)
      segment(C11, C12, couleur="bleu", epaisseur=2)
      segment(C12, C13, couleur="bleu", epaisseur=2)
      segment(C13, C14, couleur="bleu", epaisseur=2)
      segment(C14, C15, couleur="bleu", epaisseur=2)
      segment(C15, C16, couleur="bleu", epaisseur=2)
      segment(C16, C17, couleur="bleu", epaisseur=2)
      segment(C17, C18, couleur="bleu", epaisseur=2)
      segment(C18, C19, couleur="bleu", epaisseur=2)
      segment(C19, C20, couleur="bleu", epaisseur=2)
      segment(C20, C21, couleur="bleu", epaisseur=2)
      segment(C21, C22, couleur="bleu", epaisseur=2)
      segment(C22, C23, couleur="bleu", epaisseur=2)
      segment(C23, C24, couleur="bleu", epaisseur=2)
      segment(point(4.0967, 3.2109, visible=faux), point(3.8983, 3.2364, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(4.0016, 3.0652, visible=faux), point(3.8983, 3.2364, visible=faux), couleur="bleu", epaisseur=2)
      segment(C24, C25, couleur="bleu", epaisseur=2)
      segment(C25, C26, couleur="bleu", epaisseur=2)
      segment(C26, C27, couleur="bleu", epaisseur=2)
      segment(C27, C28, couleur="bleu", epaisseur=2)
      segment(C28, C29, couleur="bleu", epaisseur=2)
      segment(C29, C30, couleur="bleu", epaisseur=2)
      segment(C30, C31, couleur="bleu", epaisseur=2)
      segment(C31, C32, couleur="bleu", epaisseur=2)
      segment(C32, C33, couleur="bleu", epaisseur=2)
      segment(C33, C34, couleur="bleu", epaisseur=2)
      segment(C34, C35, couleur="bleu", epaisseur=2)
      segment(C35, C36, couleur="bleu", epaisseur=2)
      segment(C36, C37, couleur="bleu", epaisseur=2)
      segment(C37, C38, couleur="bleu", epaisseur=2)
      segment(C38, C39, couleur="bleu", epaisseur=2)
      segment(point(1.9250, 2.9888, visible=faux), point(1.9139, 2.7891, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.0772, 2.9046, visible=faux), point(1.9139, 2.7891, visible=faux), couleur="bleu", epaisseur=2)
      segment(C39, C40, couleur="bleu", epaisseur=2)
      segment(C40, C41, couleur="bleu", epaisseur=2)
      segment(C41, C42, couleur="bleu", epaisseur=2)
      segment(C42, C43, couleur="bleu", epaisseur=2)
      segment(C43, C44, couleur="bleu", epaisseur=2)
      segment(C44, C45, couleur="bleu", epaisseur=2)
      segment(C45, C46, couleur="bleu", epaisseur=2)
      segment(C46, C47, couleur="bleu", epaisseur=2)
      segment(C47, C48, couleur="bleu", epaisseur=2)
      segment(C48, C49, couleur="bleu", epaisseur=2)
      segment(C49, C50, couleur="bleu", epaisseur=2)
      segment(C50, C51, couleur="bleu", epaisseur=2)
      segment(C51, C52, couleur="bleu", epaisseur=2)
      segment(C52, C53, couleur="bleu", epaisseur=2)
      segment(C53, C54, couleur="bleu", epaisseur=2)
      segment(point(2.1417, 1.0788, visible=faux), point(2.3412, 1.0932, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.2059, 1.2405, visible=faux), point(2.3412, 1.0932, visible=faux), couleur="bleu", epaisseur=2)
      segment(C54, C55, couleur="bleu", epaisseur=2)
      segment(C55, C56, couleur="bleu", epaisseur=2)
      segment(C56, C57, couleur="bleu", epaisseur=2)
      segment(C57, C58, couleur="bleu", epaisseur=2)
      segment(C58, C59, couleur="bleu", epaisseur=2)
      segment(C59, C0, couleur="bleu", epaisseur=2)
      E = point(3, 2, couleur="orange", etiquette="haut-droite")
      A = point(3, 1, couleur="bleu", etiquette="bas-droite")
      texte(5.4, 0.35, "proies", couleur="noir")
      texte(0.8, 4.3, "prédateurs", couleur="noir")
      ```

5.
   a. La dérivée de $t\mapsto\ln(x(t))$ est $\dfrac{x'(t)}{x(t)}=2-y(t)$. Comme $Y'=y$, la fonction $t\mapsto\ln(x(t))-2t+Y(t)$ a pour dérivée :

      $$2-y(t)-2+y(t)=0$$

      Elle est donc **constante** sur $[0\,;+\infty[$.

   b. Cette fonction prend la même valeur en ~0~ et en ~T~ :

      $$\ln(x(T))-2T+Y(T)=\ln(x(0))+Y(0)$$

      Or $x(T)=x(0)$, donc les deux logarithmes sont égaux. Il reste $Y(T)-Y(0)=2T$. On divise par ~T~ :

      $$\dfrac{Y(T)-Y(0)}{T}=2$$

      **La moyenne des prédateurs est ~2~ milliers de tonnes.**

   c. La dérivée de $t\mapsto\ln(y(t))$ est $\dfrac{y'(t)}{y(t)}=x(t)-3$. La fonction $t\mapsto\ln(y(t))+3t-X(t)$ a donc une dérivée nulle : elle est constante. Comme $y(T)=y(0)$, on obtient $3T-X(T)=-X(0)$, puis :

      $$\dfrac{X(T)-X(0)}{T}=3$$

      **La moyenne des proies est ~3~ milliers de tonnes.** Les deux moyennes sont **les valeurs de l'équilibre**, quelles que soient les populations de départ.

6.
   a. On met ~x~ en facteur dans la première équation et ~y~ dans la seconde :

      $$x'=x\left((2-p)-y\right)$$

      $$y'=y\left(x-(3+p)\right)$$

      C'est le même système, où ~2~ est remplacé par ~2-p~, qui est strictement positif, et ~3~ par ~3+p~. Le calcul de la question 5 donne donc **une moyenne de ~3+p~ pour les proies et de ~2-p~ pour les prédateurs**.

   b. Sans pêche, les moyennes sont ~3~ et ~2~. Pour ~p=1~, elles sont **~4~ pour les proies et ~1~ pour les prédateurs**. La pêche augmente donc la moyenne des proies et diminue celle des prédateurs.

      Quand on pêche moins, c'est l'inverse : les prédateurs sont en moyenne plus nombreux et les proies moins nombreuses. **C'est ce qu'on a observé pendant la guerre.** Les prises sont proportionnelles aux populations : la part des prédateurs dans les prises passe de $\dfrac{1}{4+1}=20\,\%$ quand ~p=1~ à presque $\dfrac{2}{3+2}=40\,\%$ quand ~p~ est très petit.

   c. L'insecticide joue le rôle de la pêche. Les pucerons sont les proies : leur moyenne passe de ~3~ à ~3+p~. **Le modèle prévoit donc plus de pucerons en moyenne**, et moins de coccinelles : le traitement peut produire l'effet contraire de celui qu'on cherche.
