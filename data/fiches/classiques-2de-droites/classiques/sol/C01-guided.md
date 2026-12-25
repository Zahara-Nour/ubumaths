L'idée est de vérifier si la « diagonale » du rectangle est vraiment une droite, en comparant des pentes.

1.
   a. L'aire du carré est ~8*8=64~. Celle du rectangle est ~13*5=65~.
   b. Un triangle a pour aire $\dfrac{3\times8}{2}=12$. Un trapèze a pour aire $\dfrac{(3+5)\times5}{2}=20$. **Le total est ~12+12+20+20=64~.**
   c. L'aire des pièces est celle du carré. Avec une aire totale de ~64~, elles ne peuvent pas recouvrir un rectangle d'aire ~65~. **Il doit y avoir un trou quelque part.**

2.
   a. On soustrait les coordonnées : $\overrightarrow{AB}\begin{pmatrix}5\\2\end{pmatrix}$ et $\overrightarrow{BC}\begin{pmatrix}8\\3\end{pmatrix}$.
   b. Le déterminant est ~5*3-2*8=-1~. Il n'est pas nul : les vecteurs ne sont pas colinéaires. **Les points $A$, $B$ et $C$ ne sont pas alignés.** La « diagonale » qui passe par $B$ n'est pas une droite.

3.
   a. La pente est le quotient de l'écart des ordonnées par l'écart des abscisses.

      - $(AB)$ : $\dfrac{2}{5}=0.4$.
      - $(BC)$ : $\dfrac{3}{8}=0.375$.
      - $(AC)$ : $\dfrac{5}{13}\approx0.385$.

      Ces pentes sont différentes, mais très proches.

   b. Les droites $(AB)$ et $(AC)$ passent par l'origine. Leurs équations sont **$y=\dfrac{2}{5}x$** et **$y=\dfrac{5}{13}x$**.

      Pour $(BC)$, on écrit $y=\dfrac{3}{8}x+p$. Le point $B(5\,;2)$ donne $p=2-\dfrac{15}{8}=\dfrac{1}{8}$. L'équation de $(BC)$ est **$y=\dfrac{3}{8}x+\dfrac{1}{8}$**.

   c. Pour ~x=5~, le point de $(AC)$ a pour ordonnée $\dfrac{25}{13}\approx1.92$. Or $B$ a pour ordonnée ~2~, et $2-\dfrac{25}{13}=\dfrac{1}{13}\approx0.08$.

      **Le point $B$ est au-dessus de $(AC)$, de $\dfrac{1}{13}$ de carreau seulement.** L'œil ne voit pas un si petit écart, et le trait épais du dessin le cache.

4.
   a. Pour ~x=8~, le point de $(AC)$ a pour ordonnée $\dfrac{40}{13}\approx3.08$. Or $D$ a pour ordonnée ~3~, et $\dfrac{40}{13}-3=\dfrac{1}{13}$. **Le point $D$ est au-dessous de $(AC)$, de $\dfrac{1}{13}$ de carreau.**
   b. On a $\overrightarrow{AB}\begin{pmatrix}5\\2\end{pmatrix}$ et $\overrightarrow{DC}\begin{pmatrix}13-8\\5-3\end{pmatrix}$, c'est-à-dire $\overrightarrow{DC}\begin{pmatrix}5\\2\end{pmatrix}$. Ainsi $\overrightarrow{AB}=\overrightarrow{DC}$ : **$ABCD$ est un parallélogramme.**
   c. Les pièces du haut s'arrêtent à la ligne $ABC$, qui passe au-dessus de $(AC)$. Les pièces du bas s'arrêtent à la ligne $ADC$, qui passe au-dessous. **Le parallélogramme $ABCD$ est la fente qui reste entre les deux.**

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

      Les pièces ne se chevauchent pas. L'aire de la fente est donc ~65-64=1~. **Non, ~64~ n'est pas égal à ~65~ : le carré en trop est cette fente longue et très fine, d'aire ~1~.**

5.
   a. L'aire du carré est ~13*13=169~. Celle du rectangle est ~21*8=168~. **Cette fois, il manque un carré.**
   b. On a $\overrightarrow{AB}\begin{pmatrix}8\\3\end{pmatrix}$ et $\overrightarrow{BC}\begin{pmatrix}13\\5\end{pmatrix}$. Le déterminant est ~8*5-3*13=1~. Il n'est pas nul : **$A$, $B$ et $C$ ne sont pas alignés.**

      La droite $(AC)$ a pour équation $y=\dfrac{8}{21}x$.

      - Pour ~x=8~, elle passe à la hauteur $\dfrac{64}{21}\approx3.05$. **Le point $B$, à la hauteur ~3~, est au-dessous.**
      - Pour ~x=13~, elle passe à la hauteur $\dfrac{104}{21}\approx4.95$. **Le point $D$, à la hauteur ~5~, est au-dessus.**

   c. Les pièces du haut descendent maintenant plus bas que $(AC)$, et celles du bas montent plus haut. **Les pièces se chevauchent sur le parallélogramme $ABCD$.** Elles recouvrent tout le rectangle, et la partie commune est comptée deux fois. Son aire est donc ~169-168=1~.

6.
   a. L'aire du carré est ~c^2~. Celle du rectangle est ~u(c+u)~. **Les deux aires sont égales quand ~c^2=u(c+u)~.** Par exemple, pour ~c=8~ et ~u=5~, on trouve ~64~ et ~65~ : l'égalité est fausse.
   b. Le nombre ~u~ n'est pas nul. On divise les deux membres par ~u^2~ :

      $$\begin{align*} \dfrac{c^2}{u^2} &= \dfrac{u(c+u)}{u^2} \\ \left(\dfrac{c}{u}\right)^2 &= \dfrac{c}{u}+1 \end{align*}$$

      **La condition s'écrit donc ~r^2=r+1~.**

   c. On calcule séparément les deux membres pour $r=\dfrac{1+\sqrt{5}}{2}$ :

      $$\begin{align*} r^2 &= \dfrac{1+2\sqrt{5}+5}{4} \\ &= \dfrac{3+\sqrt{5}}{2} \\ r+1 &= \dfrac{1+\sqrt{5}+2}{2} \\ &= \dfrac{3+\sqrt{5}}{2} \end{align*}$$

      On trouve le même nombre : **le nombre d'or convient.** Il vaut environ ~1.618~.

      Dans les deux puzzles, ~r~ vaut $\dfrac{8}{5}=1.6$ et $\dfrac{13}{8}=1.625$. **Ces valeurs sont très proches du nombre d'or, sans lui être égales : le puzzle est presque honnête.** C'est pourquoi l'erreur est si difficile à voir.
