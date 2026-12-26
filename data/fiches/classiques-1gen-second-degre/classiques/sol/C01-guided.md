L'idée : on choisit un repère bien placé pour que la parabole ait une formule simple. Cette formule donne ensuite toutes les hauteurs du câble.

1.
   a. Le câble est symétrique par rapport à la verticale qui passe par le milieu du pont : l'axe de symétrie est l'axe des ordonnées. Le sommet est le point le plus bas, de coordonnées $(0\,;5)$.

      - $ax^2$ ne convient pas : le sommet serait l'origine $O$.
      - $a(x-x_1)(x-x_2)$ ne convient pas : il y aurait des racines, donc des points où le câble touche le tablier.
      - $ax^2+c$ convient : l'axe de symétrie est l'axe des ordonnées et le sommet est $(0\,;c)$.

      **La bonne forme est $f(x)=ax^2+c$, avec ~c=5~.**

   b. En ~x=200~, le câble est en haut du pylône de droite : ~f(200)=45~. Or $200^2=40\,000$. Donc :

      $$\begin{align*} 40\,000a+5 &= 45 \\ 40\,000a &= 40 \\ a &= 0.001 \end{align*}$$

      **On obtient ~f(x)=0.001x^2+5~.**

   c. Le coefficient ~a=0.001~ est positif : la parabole est tournée vers le haut. Son sommet est $(0\,;5)$. De plus, ~f(-200)=f(200)=45~.

      ```variation
      variable: x
      domain: -200, 0, 200

      variation: f(x)
        -200: 45, top
        0: 5, bottom
        200: 45, top
      ```

2.
   a. On remplace ~x~ par chaque valeur :

      $$\begin{align*} f(0) &= 5 \\ f(50) &= 0.001\times2\,500+5=7.5 \\ f(100) &= 0.001\times10\,000+5=15 \\ f(150) &= 0.001\times22\,500+5=27.5 \end{align*}$$

   b. L'axe des ordonnées est l'axe de symétrie : deux points d'abscisses opposées ont la même hauteur. Donc ~f(-50)=7.5~, ~f(-100)=15~ et ~f(-150)=27.5~. La suspente du milieu compte une seule fois, les autres vont par deux :

      $$5+2\times(7.5+15+27.5)=5+2\times50=105$$

      **Il faut ~105~ m de suspentes en tout.**

   c. À mi-chemin, ~x=100~ et la hauteur est ~15~ m. Or ~15-5=10~. **Non : le câble n'est monté que de ~10~ m, le quart de ~40~ m.**

      En effet, le câble monte de ~0.001x^2~ mètres quand on s'éloigne de ~x~ mètres du milieu. Si la distance est deux fois plus petite, son carré est quatre fois plus petit.

3.
   a. On isole ~x^2~ :

      $$\begin{align*} 0.001x^2+5 &= 30 \\ 0.001x^2 &= 25 \\ x^2 &= 25\,000 \end{align*}$$

      Il y a deux solutions opposées, $\sqrt{25\,000}$ et $-\sqrt{25\,000}$. **À la calculatrice, on trouve ~158~ et ~-158~, à l'unité près.** Ces deux nombres sont bien dans $[-200\,;200]$.

   b. Les pylônes sont aux abscisses ~-200~ et ~200~. Or ~200-158=42~. **Chaque projecteur est à environ ~42~ m du pylône le plus proche.**

4.
   a. On enlève ~45~ aux deux membres, puis on met ~x~ en facteur :

      $$\begin{align*} 0.001x^2-0.4x+45 &= 45 \\ 0.001x^2-0.4x &= 0 \\ x(0.001x-0.4) &= 0 \end{align*}$$

      Un produit est nul quand l'un de ses facteurs est nul. Donc ~x=0~, ou bien ~0.001x=0.4~, c'est-à-dire ~x=400~.

      **Les solutions sont ~0~ et ~400~. Ce sont les hauts des deux pylônes**, où le câble est à ~45~ m.

   b. Ces deux points ont la même hauteur : ils sont symétriques par rapport à l'axe de la parabole. L'axe passe donc au milieu de ~0~ et ~400~ : **c'est la droite d'équation ~x=200~**. L'ordonnée du sommet est l'image de ~200~ :

      $$\begin{align*} g(200) &= 0.001\times40\,000-0.4\times200+45 \\ &= 40-80+45 \\ &= 5 \end{align*}$$

      **Le sommet est le point $(200\,;5)$.** Le coefficient de ~x^2~ est ~0.001~, positif : la parabole est tournée vers le haut.

      ```variation
      variable: x
      domain: 0, 200, 400

      variation: g(x)
        0: 45, top
        200: 5, bottom
        400: 45, top
      ```

   c. On développe :

      $$\begin{align*} f(x-200) &= 0.001(x-200)^2+5 \\ &= 0.001(x^2-400x+40\,000)+5 \\ &= 0.001x^2-0.4x+40+5 \\ &= 0.001x^2-0.4x+45 \end{align*}$$

      On retrouve ~g(x)~. **Oui, les deux fonctions décrivent le même câble.** Seule l'origine du repère a changé. La formule est plus simple quand l'origine est sous le sommet.
