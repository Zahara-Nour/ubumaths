We do not find a formula for ~x~ and ~y~. We use the sign of the derivatives, then a constant quantity, then antiderivatives.

1.
   a. The solutions of $x'=2x$ are **the functions $t\mapsto Ce^{2t}$, where ~C~ is a real number**. Here $C=x(0)>0$, and $e^{2t}$ tends to $+\infty$: with no predators, **the prey multiply without limit**.

   b. With ~x=0~, the second equation becomes $y'=-3y$. Its solutions are **the functions $t\mapsto Ce^{-3t}$, where ~C~ is a real number**. Since $e^{-3t}$ tends to ~0~, with no prey, **the predators gradually die out**.

2.
   a. Constant functions have zero derivatives. So we look for ~x>0~ and ~y>0~ such that ~x(2-y)=0~ and ~y(x-3)=0~. Since $x\neq0$, we have ~2-y=0~; since $y\neq0$, we have ~x-3=0~. The equilibrium is **~x=3~ and ~y=2~**.

   b. Since $x(t)>0$, $x'(t)$ has the sign of $2-y(t)$: the prey increase when ~y<2~ and decrease when ~y>2~. Since $y(t)>0$, $y'(t)$ has the sign of $x(t)-3$: the predators increase when ~x>3~ and decrease when ~x<3~.

      | Zone | Prey | Predators |
      | --- | --- | --- |
      | $x>3$ and $y<2$ | increase | increase |
      | $x>3$ and $y>2$ | decrease | increase |
      | $x<3$ and $y>2$ | decrease | decrease |
      | $x<3$ and $y<2$ | increase | decrease |

   c. In the starting zone, ~x~ and ~y~ increase: ~x~ stays greater than ~3~, and the point can leave only if ~y~ goes above ~2~. The same argument in each zone gives **only one possible order, that of the table**, then a return to the first zone.

      - The prey are plentiful: the predators increase.
      - The predators become numerous: the prey decrease.
      - Prey are scarce: the predators decrease in turn.
      - The predators are rare: the prey increase again, and it all starts over.

3. The functions ~x~ and ~y~ are differentiable and strictly positive, so ~H~ is differentiable. The derivative of $\ln(x)$ is $\dfrac{x'}{x}=2-y$ and that of $\ln(y)$ is $\dfrac{y'}{y}=x-3$. So:

   $$\begin{align*} H' &= x'-3(2-y)+y'-2(x-3) \\ &= x(2-y)-3(2-y) \\ &+y(x-3)-2(x-3) \\ &= (x-3)(2-y)+(y-2)(x-3) \\ &= 0 \end{align*}$$

   because $y-2=-(2-y)$. **So the function ~H~ is constant on $[0\,;+\infty[$.**

4.
   a. The function ~H~ is constant. For every $t\geqslant0$, since $\ln(1)=0$:

      $$H(t)=H(0)=3-3\ln(3)+1$$

      So **$H(t)=4-3\ln(3)$**, which is approximately ~0.704~.

   b. For every ~u>0~, $g'(u)=1-\dfrac{3}{u}=\dfrac{u-3}{u}$, which has the sign of ~u-3~. The function ~g~ is strictly decreasing on $]0\,;3]$, then strictly increasing on $[3\,;+\infty[$. **Its minimum is $g(3)=3-3\ln(3)$, reached at ~3~.**

      So, for every $t\geqslant0$, we have $g(x(t))\geqslant3-3\ln(3)$. Now $h(y(t))=H(t)-g(x(t))$, so:

      $$\begin{align*} h(y(t)) &\leqslant 4-3\ln(3)-(3-3\ln(3)) \\ &= 1 \end{align*}$$

   c. For every ~u>0~, $h'(u)=1-\dfrac{2}{u}=\dfrac{u-2}{u}$, which has the sign of ~u-2~. The function ~h~ is **strictly decreasing on $]0\,;2]$, then strictly increasing on $[2\,;+\infty[$**.

      - On $]0\,;2]$, we have $h(1)=1-2\ln(1)=1$. Since ~h~ is strictly decreasing, ~1~ is the only solution.
      - On $[2\,;+\infty[$, ~h~ is continuous and strictly increasing, with $h(2)=2-2\ln(2)\approx0.61$ and $h(4)=4-2\ln(4)\approx1.23$. Since ~1~ lies between these two values, the intermediate value theorem gives a unique solution $\beta$ in $[2\,;4]$. After ~4~, ~h~ is above $h(4)>1$: there is no other solution.

      A calculator gives $h(3.51)\approx0.999$ and $h(3.52)\approx1.003$, so **$3.51<\beta<3.52$**.

      From the variations of ~h~, we have ~h(u)>1~ if ~u<1~ or if $u>\beta$. Since $h(y(t))\leqslant1$, we get $1\leqslant y(t)\leqslant\beta$, so **$1\leqslant y(t)\leqslant3.52$**.

   d. By question c), the minimum of ~h~ is $h(2)=2-2\ln(2)$. For every $t\geqslant0$:

      $$\begin{align*} g(x(t)) &= H(t)-h(y(t)) \\ &\leqslant 4-3\ln(3)-(2-2\ln(2)) \\ &= 2+2\ln(2)-3\ln(3) \end{align*}$$

      The function ~g~ decreases up to ~3~, then increases. So the inequality is true only between the two solutions given: **$1.72\leqslant x(t)\leqslant4.80$**.

      The prey never fall below ~1.72~ thousand tonnes, nor the predators below ~1~ thousand tonnes: **neither species dies out**.

      The figure shows all the points for which the quantity is equal to $4-3\ln(3)$. The point $\left(x(t)\,;y(t)\right)$ travels along this closed curve in the direction of the arrows, around the equilibrium ~E~.

      ```figure
      fenetre: -0.75 ; 6 ; -0.75 ; 4.6
      taille: grande
      description: A closed, egg-shaped curve goes around the point E(3 ; 2). It starts at the point A(3 ; 1), at the bottom, and is travelled anticlockwise: to the right, to the top, then to the left. The lines with equations x = 3 and y = 2, dotted, pass through E.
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
      texte(5.4, 0.35, "prey", couleur="noir")
      texte(0.8, 4.3, "predators", couleur="noir")
      ```

5.
   a. The derivative of $t\mapsto\ln(x(t))$ is $\dfrac{x'(t)}{x(t)}=2-y(t)$. Since $Y'=y$, the derivative of the function $t\mapsto\ln(x(t))-2t+Y(t)$ is:

      $$2-y(t)-2+y(t)=0$$

      So it is **constant** on $[0\,;+\infty[$.

   b. This function takes the same value at ~0~ and at ~T~:

      $$\ln(x(T))-2T+Y(T)=\ln(x(0))+Y(0)$$

      Now $x(T)=x(0)$, so the two logarithms are equal. This leaves $Y(T)-Y(0)=2T$. Divide by ~T~:

      $$\dfrac{Y(T)-Y(0)}{T}=2$$

      **The average mass of the predators is ~2~ thousand tonnes.**

   c. The derivative of $t\mapsto\ln(y(t))$ is $\dfrac{y'(t)}{y(t)}=x(t)-3$. So the function $t\mapsto\ln(y(t))+3t-X(t)$ has a zero derivative: it is constant. Since $y(T)=y(0)$, we get $3T-X(T)=-X(0)$, then:

      $$\dfrac{X(T)-X(0)}{T}=3$$

      **The average mass of the prey is ~3~ thousand tonnes.** The two averages are **the equilibrium values**, whatever the initial populations.

6.
   a. Factor out ~x~ in the first equation and ~y~ in the second:

      $$x'=x\left((2-p)-y\right)$$

      $$y'=y\left(x-(3+p)\right)$$

      This is the same system, where ~2~ is replaced with ~2-p~, which is strictly positive, and ~3~ with ~3+p~. So the calculation in question 5 gives **an average of ~3+p~ for the prey and ~2-p~ for the predators**.

   b. With no fishing, the averages are ~3~ and ~2~. For ~p=1~, they are **~4~ for the prey and ~1~ for the predators**. So fishing increases the average of the prey and decreases that of the predators.

      When there is less fishing, the opposite happens: on average, there are more predators and fewer prey. **This is what was observed during the war.** The catches are proportional to the populations: the share of predators in the catches goes from $\dfrac{1}{4+1}=20\,\%$ when ~p=1~ to almost $\dfrac{2}{3+2}=40\,\%$ when ~p~ is very small.

   c. The insecticide plays the role of fishing. The aphids are the prey: their average goes from ~3~ to ~3+p~. **So the model predicts more aphids on average**, and fewer ladybirds: the treatment can have the opposite effect to the one intended.
