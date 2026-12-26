Dans l'espace rapporté à un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$, on considère :

- le plan $\mathcal{P}_1$ dont une équation cartésienne est $2x+y-z+2=0$ ;
- le plan $\mathcal{P}_2$ passant par le point $B(1\,;\,1\,;\,2)$ et dont un vecteur normal est $\vec{n}_2\,(1\,;\,-1\,;\,1)$.

1.
   1. Donner les coordonnées d'un vecteur $\vec{n}_1$ normal au plan $\mathcal{P}_1$.
   2. On rappelle que deux plans sont perpendiculaires si un vecteur normal à l'un des plans est orthogonal à un vecteur normal à l'autre plan.

      Montrer que les plans $\mathcal{P}_1$ et $\mathcal{P}_2$ sont perpendiculaires.
2.
   1. Déterminer une équation cartésienne du plan $\mathcal{P}_2$.
   2. On note $\Delta$ la droite dont une représentation paramétrique est :

      $$\begin{cases}x=0\\
      y=-2+t\\
      z=t\end{cases},\ t\in\mathbb{R}.$$

      Montrer que la droite $\Delta$ est l'intersection des plans $\mathcal{P}_1$ et $\mathcal{P}_2$.

On considère le point $A(1\,;\,1\,;\,1)$ et on admet que le point $A$ n'appartient ni à $\mathcal{P}_1$ ni à $\mathcal{P}_2$.

On note $H$ le projeté orthogonal du point $A$ sur la droite $\Delta$.

3. On rappelle que, d'après la question **2.b**, la droite $\Delta$ est l'ensemble des points $M_t$ de coordonnées $(0\,;\,-2+t\,;\,t)$, où $t$ désigne un nombre réel quelconque.
   1. Montrer que, pour tout réel $t$, $AM_t=\sqrt{2t^2-8t+11}$.
   2. En déduire que $AH=\sqrt{3}$.
4. On note $\mathcal{D}_1$ la droite orthogonale au plan $\mathcal{P}_1$ passant par le point $A$ et $H_1$ le projeté orthogonal du point $A$ sur le plan $\mathcal{P}_1$.
   1. Déterminer une représentation paramétrique de la droite $\mathcal{D}_1$.
   2. En déduire que le point $H_1$ a pour coordonnées $\left(-\dfrac{1}{3}\,;\,\dfrac{1}{3}\,;\,\dfrac{5}{3}\right)$.
5. Soit $H_2$ le projeté orthogonal de $A$ sur le plan $\mathcal{P}_2$.

   On admet que $H_2$ a pour coordonnées $\left(\dfrac{4}{3}\,;\,\dfrac{2}{3}\,;\,\dfrac{4}{3}\right)$ et que $H$ a pour coordonnées $(0\,;\,0\,;\,2)$.

   Sur le schéma ci-dessous, les plans $\mathcal{P}_1$ et $\mathcal{P}_2$ sont représentés, ainsi que les points $A,$ $H_1,$ $H_2,$ $H.$

   ```figure
   fenetre: -0.3 ; 7.5 ; -0.1 ; 9.2
   taille: moyenne
   description: Deux plans perpendiculaires P1 et P2, dessinés en perspective, se coupent suivant la droite Δ. Le point H est sur Δ, le point H1 dans le plan P1 et le point H2 dans le plan P2. Le quadrilatère AH1HH2 est tracé, avec A en face de H. Les parties cachées sont en tirets.
   ---
   U = point(2.5, 1.7, visible=faux)
   V = point(4.2, 5.5, visible=faux)
   W = point(3.012, 5.975, visible=faux)
   H = point(3.03, 2.885, visible=faux)
   K = point(3.478, 3.887, visible=faux)
   A = point(4.54, 3.465, visible=faux)
   L = point(3.03, 4.065, visible=faux)
   N = point(4.54, 2.285, visible=faux)
   S = point(4.2, 8.63, visible=faux)
   Q = point(4.062, 1.075, visible=faux)
   R = point(4.2, 1.385, visible=faux)
   a1 = segment(W, point(1.7, 6.5, visible=faux))
   a2 = segment(point(1.7, 6.5, visible=faux), point(0, 2.7, visible=faux))
   a3 = segment(point(0, 2.7, visible=faux), point(5.5, 0.5, visible=faux))
   a4 = segment(point(5.5, 0.5, visible=faux), point(7.2, 4.3, visible=faux))
   a5 = segment(point(7.2, 4.3, visible=faux), V)
   a6 = segment(V, W, trait="tirets")
   b1 = segment(point(2.5, 0, visible=faux), point(2.5, 4.83, visible=faux))
   b2 = segment(point(2.5, 4.83, visible=faux), S)
   b3 = segment(S, V)
   b4 = segment(V, R, trait="tirets")
   b5 = segment(R, Q, trait="tirets")
   b6 = segment(Q, point(3.581, 0, visible=faux))
   d1 = segment(point(1.739, 0, visible=faux), H)
   d2 = segment(H, K, trait="tirets")
   d3 = segment(K, point(5.8, 9.076, visible=faux))
   r1 = segment(A, L)
   r2 = segment(L, H)
   r3 = segment(H, N)
   r4 = segment(N, A)
   texte(2.86, 2.95, "H", ancre="droite")
   texte(2.9, 4.25, "H₁", ancre="droite")
   texte(4.72, 2.15, "H₂", ancre="gauche")
   texte(4.7, 3.55, "A", ancre="gauche")
   texte(0.42, 2.95, "P₂")
   texte(3.98, 7.55, "P₁")
   texte(1.7, 0.75, "Δ")
   ```

   Montrer que $AH_1HH_2$ est un rectangle.
