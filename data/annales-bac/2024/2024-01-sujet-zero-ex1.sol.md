**Partie 1**

1. La fonction $u$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Pour tout réel $x$ :

   $$\begin{array}{rcl}u'(x)&=&1\times\mathrm{e}^{-x}+x\times\left(-\mathrm{e}^{-x}\right)\\
   &=&\mathrm{e}^{-x}-x\,\mathrm{e}^{-x}\\
   &=&\mathrm{e}^{-x}-u(x)\end{array}$$

   Donc $u'(x)+u(x)=\mathrm{e}^{-x}$ : la fonction $u$ est une solution de $(E)$.
2. L'équation $(E')$ s'écrit $y'=-y$. Ses solutions sur $\mathbb{R}$ sont les fonctions $x\mapsto K\,\mathrm{e}^{-x}$, où $K$ est un réel.
3. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $u$ aux solutions de $(E')$. Ce sont les fonctions :

   $$x\mapsto(x+K)\,\mathrm{e}^{-x},\quad\text{où }K\in\mathbb{R}.$$
4. La fonction $g$ est une solution de $(E)$, donc $g(x)=(x+K)\,\mathrm{e}^{-x}$ avec $K$ réel. Alors $g(0)=K\,\mathrm{e}^0=K$. La condition $g(0)=2$ donne $K=2$. Donc, pour tout réel $x$ :

   $$g(x)=(x+2)\,\mathrm{e}^{-x}.$$

**Partie 2**

1. Pour tout réel $x$, $\mathrm{e}^{-x}>0$ : la courbe $C$ est toujours au-dessus de l'axe des abscisses. Or la courbe en pointillés passe sous cet axe. La courbe $C$ est donc la courbe **en trait plein**, et la courbe $C_k$ est en pointillés.
2. **Unité sur l'axe des ordonnées.** On a $h(0)=\mathrm{e}^0=1$. La courbe $C$ coupe donc l'axe des ordonnées au point d'ordonnée $1$ : ce point donne l'unité sur cet axe.

   **Valeur de $k$.** On a $f_k(0)=(0+k)\,\mathrm{e}^0=k$. La courbe $C_k$ coupe donc l'axe des ordonnées au point d'ordonnée $k$. Sur le graphique, ce point est deux fois plus haut que le précédent. Donc $k=2$.

   **Unité sur l'axe des abscisses.** Comme $\mathrm{e}^{-x}$ n'est jamais nul, $f_2(x)=0$ équivaut à $x+2=0$, c'est-à-dire à $x=-2$. La courbe $C_k$ coupe donc l'axe des abscisses au point d'abscisse $-2$. La distance entre ce point et l'origine vaut deux unités : la moitié de cette distance donne l'unité, que l'on reporte à droite de l'origine.

   ```figure
   fenetre: -2.6 ; 4.6 ; -0.6 ; 3.1
   taille: grande
   description: Le même graphique, avec les unités. La courbe C, en trait plein, coupe l'axe des ordonnées en 1. La courbe Ck, en pointillés, le coupe en 2, et coupe l'axe des abscisses en −2. Le maximum de Ck est à l'abscisse −1.
   ---
   ax = vecteur(point(-2.5, 0, visible=faux), point(4.5, 0, visible=faux), couleur="noir", epaisseur=1.2)
   ay = vecteur(point(0, -0.5, visible=faux), point(0, 3, visible=faux), couleur="noir", epaisseur=1.2)
   c = polygone(point(-1.3, 3.669, visible=faux), point(-1.153, 3.166, visible=faux), point(-1.005, 2.732, visible=faux), point(-0.858, 2.357, visible=faux), point(-0.71, 2.034, visible=faux), point(-0.563, 1.755, visible=faux), point(-0.415, 1.514, visible=faux), point(-0.268, 1.307, visible=faux), point(-0.12, 1.127, visible=faux), point(0.027, 0.973, visible=faux), point(0.175, 0.839, visible=faux), point(0.322, 0.724, visible=faux), point(0.47, 0.625, visible=faux), point(0.617, 0.539, visible=faux), point(0.765, 0.465, visible=faux), point(0.912, 0.402, visible=faux), point(1.06, 0.346, visible=faux), point(1.207, 0.299, visible=faux), point(1.355, 0.258, visible=faux), point(1.502, 0.223, visible=faux), point(1.65, 0.192, visible=faux), point(1.797, 0.166, visible=faux), point(1.945, 0.143, visible=faux), point(2.092, 0.123, visible=faux), point(2.24, 0.106, visible=faux), point(2.388, 0.092, visible=faux), point(2.535, 0.079, visible=faux), point(2.682, 0.068, visible=faux), point(2.83, 0.059, visible=faux), point(2.978, 0.051, visible=faux), point(3.125, 0.044, visible=faux), point(3.272, 0.038, visible=faux), point(3.42, 0.033, visible=faux), point(3.567, 0.028, visible=faux), point(3.715, 0.024, visible=faux), point(3.862, 0.021, visible=faux), point(4.01, 0.018, visible=faux), point(4.157, 0.016, visible=faux), point(4.305, 0.014, visible=faux), point(4.452, 0.012, visible=faux), point(4.6, 0.01, visible=faux), point(6, 0.002, visible=faux), point(6, 5, visible=faux), point(-1.3, 5, visible=faux), couleur="rouge", epaisseur=2)
   d = polygone(point(-2.2, -1.805, visible=faux), point(-2.064, -0.504, visible=faux), point(-1.928, 0.495, visible=faux), point(-1.792, 1.248, visible=faux), point(-1.656, 1.802, visible=faux), point(-1.52, 2.195, visible=faux), point(-1.384, 2.458, visible=faux), point(-1.248, 2.619, visible=faux), point(-1.112, 2.7, visible=faux), point(-0.976, 2.718, visible=faux), point(-0.84, 2.687, visible=faux), point(-0.704, 2.62, visible=faux), point(-0.568, 2.527, visible=faux), point(-0.432, 2.415, visible=faux), point(-0.296, 2.291, visible=faux), point(-0.16, 2.159, visible=faux), point(-0.024, 2.024, visible=faux), point(0.112, 1.888, visible=faux), point(0.248, 1.754, visible=faux), point(0.384, 1.624, visible=faux), point(0.52, 1.498, visible=faux), point(0.656, 1.378, visible=faux), point(0.792, 1.265, visible=faux), point(0.928, 1.158, visible=faux), point(1.064, 1.057, visible=faux), point(1.2, 0.964, visible=faux), point(1.336, 0.877, visible=faux), point(1.472, 0.797, visible=faux), point(1.608, 0.723, visible=faux), point(1.744, 0.655, visible=faux), point(1.88, 0.592, visible=faux), point(2.016, 0.535, visible=faux), point(2.152, 0.483, visible=faux), point(2.288, 0.435, visible=faux), point(2.424, 0.392, visible=faux), point(2.56, 0.353, visible=faux), point(2.696, 0.317, visible=faux), point(2.832, 0.285, visible=faux), point(2.968, 0.255, visible=faux), point(3.104, 0.229, visible=faux), point(3.24, 0.205, visible=faux), point(3.376, 0.184, visible=faux), point(3.512, 0.164, visible=faux), point(3.648, 0.147, visible=faux), point(3.784, 0.131, visible=faux), point(3.92, 0.117, visible=faux), point(4.056, 0.105, visible=faux), point(4.192, 0.094, visible=faux), point(4.328, 0.083, visible=faux), point(4.464, 0.074, visible=faux), point(4.6, 0.066, visible=faux), point(6, 0.02, visible=faux), point(6, -3, visible=faux), point(-2.2, -3, visible=faux), couleur="vert", epaisseur=2, trait="tirets")
   gx = segment(point(1, -0.07, visible=faux), point(1, 0.07, visible=faux), couleur="noir")
   gy = segment(point(-0.07, 1, visible=faux), point(0.07, 1, visible=faux), couleur="noir")
   gm = segment(point(-1, -0.07, visible=faux), point(-1, 0.07, visible=faux), couleur="noir")
   gn = segment(point(-0.07, 2, visible=faux), point(0.07, 2, visible=faux), couleur="noir")
   texte(1, -0.25, "1")
   texte(-1, -0.25, "−1")
   texte(-1.8, -0.25, "−2")
   texte(-0.2, 0.85, "1")
   texte(-0.2, 1.85, "2")
   texte(0.6, 0.3, "C", couleur="rouge")
   texte(1.55, 1.05, "Cₖ", couleur="vert")
   ```

   *Vérification :* les deux courbes se coupent lorsque $(x+2)\,\mathrm{e}^{-x}=\mathrm{e}^{-x}$, c'est-à-dire lorsque $x+2=1$, donc $x=-1$. C'est bien ce que montre le graphique.
