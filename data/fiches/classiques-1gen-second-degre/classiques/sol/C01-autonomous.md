L'idée : dans le repère choisi, l'axe de symétrie de la parabole est l'axe des ordonnées. La formule de ~f~ est alors très simple.

1. L'axe de symétrie est l'axe des ordonnées et le sommet est le point le plus bas, $(0\,;5)$. La fonction est donc de la forme $f(x)=ax^2+5$. En haut du pylône de droite, ~x=200~ et la hauteur est ~45~ m. Comme $200^2=40\,000$ :

   $$\begin{align*} 40\,000a+5 &= 45 \\ 40\,000a &= 40 \\ a &= 0.001 \end{align*}$$

   **On obtient ~f(x)=0.001x^2+5~.**

   Le coefficient ~0.001~ est positif : la parabole est tournée vers le haut.

   ```variation
   variable: x
   domain: -200, 0, 200

   variation: f(x)
     -200: 45, top
     0: 5, bottom
     200: 45, top
   ```

2. La longueur d'une suspente est la hauteur du câble à cet endroit :

   $$\begin{align*} f(0) &= 5 \\ f(50) &= 0.001\times2\,500+5=7.5 \\ f(100) &= 0.001\times10\,000+5=15 \\ f(150) &= 0.001\times22\,500+5=27.5 \end{align*}$$

   Par symétrie, les suspentes d'abscisses ~-50~, ~-100~ et ~-150~ ont les mêmes longueurs que celles d'abscisses ~50~, ~100~ et ~150~. La suspente du milieu compte une seule fois :

   $$5+2\times(7.5+15+27.5)=5+2\times50=105$$

   **Il faut ~105~ m de suspentes en tout.**

3. On résout l'équation ~f(x)=30~ :

   $$\begin{align*} 0.001x^2+5 &= 30 \\ 0.001x^2 &= 25 \\ x^2 &= 25\,000 \end{align*}$$

   Il y a deux solutions opposées, $\sqrt{25\,000}$ et $-\sqrt{25\,000}$. À la calculatrice, on trouve ~158~ et ~-158~, à l'unité près. Il y a donc deux projecteurs, un de chaque côté du milieu.

   Les pylônes sont aux abscisses ~-200~ et ~200~, et ~200-158=42~. **Chaque projecteur est à environ ~42~ m du pylône le plus proche.**

4. On cherche deux points du câble qui ont la même hauteur. On résout ~g(x)=45~ :

   $$\begin{align*} 0.001x^2-0.4x+45 &= 45 \\ 0.001x^2-0.4x &= 0 \\ x(0.001x-0.4) &= 0 \end{align*}$$

   Un produit est nul quand l'un de ses facteurs est nul. Donc ~x=0~, ou bien ~0.001x=0.4~, c'est-à-dire ~x=400~. Ce sont les hauts des deux pylônes.

   Ces deux points sont symétriques par rapport à l'axe de la parabole. L'axe passe donc au milieu de ~0~ et ~400~ : c'est la droite d'équation ~x=200~. L'ordonnée du sommet est l'image de ~200~ :

   $$\begin{align*} g(200) &= 0.001\times40\,000-0.4\times200+45 \\ &= 40-80+45 \\ &= 5 \end{align*}$$

   Le coefficient de ~x^2~ est positif : la parabole est tournée vers le haut, et son sommet est bien le point le plus bas. **Le câble est au plus bas à ~200~ m du pylône de gauche, à ~5~ m au-dessus du tablier.** C'est le milieu du pont : on retrouve la donnée de l'énoncé.
