On applique le principe à une couche de plus en plus mince : on obtient une équation différentielle de la forme $y'=ay$. Ses solutions sont des exponentielles, et le logarithme donne les profondeurs cherchées.

1. La couche reçoit ~L(x)~ et absorbe environ $0.1\,h\,L(x)$. La lumière diminue de cette quantité :

   $$L(x+h)-L(x)\approx-0.1\,h\,L(x)$$

   On divise par ~h~, qui est strictement positif :

   $$\dfrac{L(x+h)-L(x)}{h}\approx-0.1\,L(x)$$

   Plus la couche est mince, meilleure est l'approximation. Quand ~h~ tend vers ~0~, le quotient tend vers $L'(x)$. **Donc $L'(x)=-0.1\,L(x)$.**

   Cette équation est de la forme $y'=ay$, avec ~a=-0.1~. Ses solutions sont les fonctions $x\mapsto C e^{-0.1x}$, où ~C~ est un réel. Or ~L(0)=100~, donc ~C=100~. **Pour tout ~x>=0~, $L(x)=100\,e^{-0.1x}$.**

2. On résout ~L(x)=50~ :

   $$\begin{align*} e^{-0.1x} &= \dfrac{1}{2} \\ -0.1x &= -\ln(2) \\ x &= 10\ln(2) \end{align*}$$

   **Il reste la moitié de la lumière à $10\ln(2)\approx6.93$ m.** À une profondeur deux fois plus grande :

   $$L(20\ln(2))=100\,e^{-2\ln(2)}=100\times\dfrac{1}{4}=25$$

   **Il reste ~25~ %, et non ~0~** : chaque tranche de ~6.93~ m divise la lumière par ~2~.

   Les algues peuvent vivre si ~L(x)>=1~. La fonction logarithme népérien est strictement croissante, donc :

   $$\begin{align*} e^{-0.1x} &\geqslant \dfrac{1}{100} \\ -0.1x &\geqslant -\ln(100) \\ x &\leqslant 10\ln(100) \end{align*}$$

   **Dans ce lac, les algues peuvent vivre jusqu'à $10\ln(100)\approx46.05$ m de profondeur.**

   Une exponentielle est toujours strictement positive. **Dans ce modèle, la lumière n'est jamais nulle** : elle se rapproche de ~0~ quand la profondeur augmente.

3. Dans une eau de coefficient ~k~, le même raisonnement donne la lumière $100\,e^{-kx}$ à la profondeur ~x~. Elle est supérieure ou égale à ~1~ quand $-kx\geqslant-\ln(100)$. Comme ~k>0~, cela équivaut à $x\leqslant\dfrac{\ln(100)}{k}$. On remplace ~k~ par $\dfrac{1.7}{s}$ :

   $$\dfrac{\ln(100)}{k}=\dfrac{\ln(100)}{1.7}\times s\approx2.7\,s$$

   **La profondeur limite est environ ~2.7~ fois celle où le disque disparaît.** Pour ~s=2~, elle vaut $\dfrac{2\ln(100)}{1.7}\approx5.42$. **Dans l'étang, les algues peuvent vivre jusqu'à environ ~5.42~ m.**

   À la profondeur ~s~, on a ~k s=1.7~. Il reste donc $100\,e^{-1.7}\approx18.3$. **Quelle que soit l'eau, il reste environ ~18.3~ % de la lumière là où le disque disparaît.**

4. Sur $[0\,;3]$, ~k=0.5~ et ~T(0)=100~, donc **$T(x)=100\,e^{-0.5x}$**. En particulier, $T(3)=100\,e^{-1.5}\approx22.3$.

   Pour ~x>=3~, l'eau est claire : $T'(x)=-0.1\,T(x)$, donc $T(x)=C e^{-0.1x}$, où ~C~ est un réel. La condition initiale est la valeur en ~3~ :

   $$\begin{align*} C e^{-0.3} &= 100\,e^{-1.5} \\ C &= 100\,e^{-1.2} \end{align*}$$

   **Pour tout ~x>=3~, $T(x)=100\,e^{-1.2-0.1x}$.** On résout ~T(x)>=1~ :

   $$\begin{align*} -1.2-0.1x &\geqslant -\ln(100) \\ x &\leqslant 10\ln(100)-12 \end{align*}$$

   La nouvelle limite est $10\ln(100)-12\approx34.05$ m, au lieu de $10\ln(100)$. **Les algues ont perdu ~12~ m.**

   Dans l'eau claire, il reste $100\,e^{-1.5}$ quand ~0.1x=1.5~, donc à ~15~ m. **Les ~3~ m d'eau trouble absorbent autant que ~15~ m d'eau claire.** C'est comme si l'on avait ajouté ~15-3=12~ m d'eau claire au-dessus des algues.

   ```courbe
   x: 0 ; 50
   y: 0 ; 100
   grille: 5 ; 10
   axes: x = Profondeur (m) ; y = Lumière (%)
   f(x) = 100*e^(-0.1*x) sur [0 ; 50]   bleu nom=L
   g(x) = 100*e^(-0.5*x) sur [0 ; 3]   orange
   h(x) = 100*e^(-1.2-0.1*x) sur [3 ; 50]   orange nom=T
   taille: grande
   description: Deux courbes partent du point (0 ; 100) et descendent vers l'axe des abscisses. En bleu, la lumière L dans le lac clair. En orange, la lumière T après l'orage : elle chute très vite jusqu'à la profondeur 3, où elle vaut environ 22.3, puis descend plus doucement, toujours sous la courbe bleue.
   ```

5. La loi donne $R(x)=100\,e^{-0.35x}$ et $B(x)=100\,e^{-0.02x}$. On calcule le quotient :

   $$\dfrac{B(x)}{R(x)}=e^{-0.02x+0.35x}=e^{0.33x}$$

   Il est supérieur ou égal à ~100~ quand $x\geqslant\dfrac{\ln(100)}{0.33}$. **C'est le cas à partir d'environ ~13.96~ m.**

   ```courbe
   x: 0 ; 25
   y: 0 ; 100
   grille: 5 ; 10
   axes: x = Profondeur (m) ; y = Lumière (%)
   f(x) = 100*e^(-0.35*x) sur [0 ; 25]   rouge pointillé nom=R
   g(x) = 100*e^(-0.02*x) sur [0 ; 25]   bleu nom=B
   taille: grande
   description: Deux courbes partent du point (0 ; 100). Celle du rouge, R, en pointillé, chute très vite et touche presque l'axe des abscisses à partir de la profondeur 15. Celle du bleu, B, en trait plein, descend lentement et vaut encore environ 61 à la profondeur 25.
   ```

   À ~20~ m, $R(20)=100\,e^{-7}\approx0.09$ : il reste moins de ~0.1~ % du rouge, alors qu'il reste environ ~67.0~ % du bleu. **Le poisson ne renvoie que le rouge, et il n'en reçoit presque plus : il paraît presque noir.**

   La lumière de la lampe fait ~2~ m dans l'eau, ~1~ m à l'aller et ~1~ m au retour. La fraction de rouge qui reste est $e^{-0.35\times2}=e^{-0.7}\approx0.497$. **Il reste environ ~49.7~ % du rouge de la lampe : le plongeur voit réapparaître la couleur rouge du poisson.**
