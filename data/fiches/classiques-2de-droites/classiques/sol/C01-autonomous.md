L'idée est de vérifier si la « diagonale » du rectangle est vraiment une droite.

1. **Les aires.** Le carré a pour aire ~8*8=64~ et le rectangle ~13*5=65~. Un triangle a pour aire $\dfrac{3\times8}{2}=12$ et un trapèze $\dfrac{(3+5)\times5}{2}=20$. Le total des pièces est ~12+12+20+20=64~. Elles ne peuvent donc pas recouvrir tout le rectangle.

   **Les points de la « diagonale ».** L'origine est le coin en bas à gauche. On note $A(0\,;0)$ et $C(13\,;5)$ deux coins du rectangle, $B(5\,;2)$ le sommet commun aux pièces 2 et 4, et $D(8\,;3)$ le sommet commun aux pièces 1 et 3.

   On a $\overrightarrow{AB}\begin{pmatrix}5\\2\end{pmatrix}$ et $\overrightarrow{BC}\begin{pmatrix}8\\3\end{pmatrix}$. Leur déterminant est ~5*3-2*8=-1~. Il n'est pas nul : **$A$, $B$ et $C$ ne sont pas alignés.**

   **La position de $B$ et de $D$.** La droite $(AC)$ a pour équation $y=\dfrac{5}{13}x$.

   - Pour ~x=5~, elle passe à la hauteur $\dfrac{25}{13}$. Or $2-\dfrac{25}{13}=\dfrac{1}{13}$ : $B$ est au-dessus de $(AC)$, de $\dfrac{1}{13}$ de carreau.
   - Pour ~x=8~, elle passe à la hauteur $\dfrac{40}{13}$. Or $\dfrac{40}{13}-3=\dfrac{1}{13}$ : $D$ est au-dessous de $(AC)$, de $\dfrac{1}{13}$ de carreau.

   **La fente.** Les pièces du haut s'arrêtent à la ligne $ABC$, celles du bas à la ligne $ADC$. Il reste entre elles une fente, le quadrilatère $ABCD$.

   ```figure
   fenetre: -0.8 ; 13.8 ; -0.8 ; 5.8
   taille: moyenne
   description: Le rectangle, avec une fente très exagérée entre les pièces du haut et celles du bas. La fente est le parallélogramme ABCD, laissé en blanc. Le segment AC est en tirets : B est au-dessus, D est au-dessous.
   ---
   polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(8, 2.3, visible=faux), couleur="noir", epaisseur=1, remplissage="bleu", opacite_fond=0.35)
   polygone(point(5, 2.7, visible=faux), point(13, 5, visible=faux), point(5, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="orange", opacite_fond=0.35)
   polygone(point(8, 0, visible=faux), point(13, 0, visible=faux), point(13, 5, visible=faux), point(8, 2.3, visible=faux), couleur="noir", epaisseur=1, remplissage="jaune", opacite_fond=0.35)
   polygone(point(0, 0, visible=faux), point(5, 2.7, visible=faux), point(5, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="vert", opacite_fond=0.35)
   segment(point(0, 0, visible=faux), point(13, 5, visible=faux), couleur="noir", epaisseur=1, trait="tirets")
   A = point(0, 0, etiquette="bas-gauche")
   B = point(5, 2.7, etiquette="haut-gauche")
   C = point(13, 5, etiquette="haut-droite")
   D = point(8, 2.3, etiquette="bas-droite")
   texte(5.5, 0.75, "1")
   texte(7.5, 4.25, "2")
   texte(11, 2, "3")
   texte(2.2, 3, "4")
   ```

   Cette figure n'est pas à l'échelle : la fente y est très exagérée.

   Le vecteur $\overrightarrow{DC}$ a pour coordonnées $\begin{pmatrix}13-8\\5-3\end{pmatrix}$, c'est-à-dire $\begin{pmatrix}5\\2\end{pmatrix}$. Ainsi $\overrightarrow{AB}=\overrightarrow{DC}$ : la fente est un parallélogramme. Les pièces ne se chevauchent pas, donc l'aire de la fente est ~65-64=1~.

   **Le carré en trop est une fente en forme de parallélogramme, d'aire ~1~, trop fine pour être vue.**

2. Le carré a pour aire ~13*13=169~ et le rectangle ~21*8=168~ : cette fois, il manque un carré.

   Dans le même repère, les points sont $A(0\,;0)$, $B(8\,;3)$, $C(21\,;8)$ et $D(13\,;5)$. On a $\overrightarrow{AB}\begin{pmatrix}8\\3\end{pmatrix}$ et $\overrightarrow{BC}\begin{pmatrix}13\\5\end{pmatrix}$. Leur déterminant est ~8*5-3*13=1~ : les points $A$, $B$ et $C$ ne sont toujours pas alignés.

   La droite $(AC)$ a pour équation $y=\dfrac{8}{21}x$.

   - Pour ~x=8~, elle passe à la hauteur $\dfrac{64}{21}\approx3.05$ : le point $B$, à la hauteur ~3~, est au-dessous.
   - Pour ~x=13~, elle passe à la hauteur $\dfrac{104}{21}\approx4.95$ : le point $D$, à la hauteur ~5~, est au-dessus.

   Les pièces du haut descendent plus bas que $(AC)$, et celles du bas montent plus haut. Elles recouvrent tout le rectangle, mais une partie est recouverte deux fois. **Les pièces se chevauchent sur le quadrilatère $ABCD$, d'aire ~169-168=1~.** C'est encore un parallélogramme, car $\overrightarrow{AB}$ et $\overrightarrow{DC}$ ont les mêmes coordonnées $\begin{pmatrix}8\\3\end{pmatrix}$.

3.
   a. L'aire du carré est ~c^2~ et celle du rectangle ~u(c+u)~. Elles sont égales quand ~c^2=u(c+u)~. Le nombre ~u~ n'est pas nul. On divise les deux membres par ~u^2~ :

      $$\begin{align*} \dfrac{c^2}{u^2} &= \dfrac{u(c+u)}{u^2} \\ \left(\dfrac{c}{u}\right)^2 &= \dfrac{c}{u}+1 \end{align*}$$

      **Les deux aires sont égales quand ~r^2=r+1~.**

   b. On calcule séparément les deux membres pour $r=\dfrac{1+\sqrt{5}}{2}$ :

      $$\begin{align*} r^2 &= \dfrac{1+2\sqrt{5}+5}{4} \\ &= \dfrac{3+\sqrt{5}}{2} \\ r+1 &= \dfrac{1+\sqrt{5}+2}{2} \\ &= \dfrac{3+\sqrt{5}}{2} \end{align*}$$

      On trouve le même nombre : **le nombre d'or convient.** Il vaut environ ~1.618~.

      Dans les deux puzzles, ~r~ vaut $\dfrac{8}{5}=1.6$ et $\dfrac{13}{8}=1.625$. **Ces valeurs sont très proches du nombre d'or : les deux aires sont presque égales, et la « diagonale » est presque droite.** L'œil ne voit pas la différence.
