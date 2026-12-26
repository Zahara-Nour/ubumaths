Chaque renseignement est l'équation d'un plan : résoudre le problème, c'est chercher les points communs à trois plans.

1.
   a. On obtient :

      $$\begin{align*} P_1 &: 3x+2y+z=39 \\ P_2 &: 2x+3y+z=34 \\ P_3 &: x+2y+3z=26 \end{align*}$$

   b. Les vecteurs normaux $\begin{pmatrix}3\\2\\1\end{pmatrix}$ et $\begin{pmatrix}2\\3\\1\end{pmatrix}$ ont la même troisième coordonnée, mais des premières coordonnées différentes : ils ne sont pas colinéaires. **Les plans $P_1$ et $P_2$ ne sont pas parallèles, donc ils sont sécants suivant une droite.**

2.
   a. Les coordonnées d'un point de ~d~ vérifient les deux équations. En soustrayant la deuxième de la première, on obtient $(3x+2y+z)-(2x+3y+z)=39-34$, soit **$x-y=5$**.
   b. Avec ~x=t~, on a **~y=t-5~**. L'équation de $P_1$ donne ensuite :

      $$\begin{align*} z &= 39-3t-2(t-5) \\ &= 49-5t \end{align*}$$

      **On obtient $z=49-5t$.**
   c. On remplace dans les deux équations :

      $$\begin{align*} 3t+2(t-5)+(49-5t) &= 39 \\ 2t+3(t-5)+(49-5t) &= 34 \end{align*}$$

      Les deux égalités sont vraies pour tout réel ~t~ : chaque point obtenu est dans les deux plans. Réciproquement, les questions a) et b) montrent que tout point de ~d~ est de cette forme. Donc ~d~ a pour représentation paramétrique :

      $$\begin{cases} x=t \\ y=-5+t \\ z=49-5t \end{cases}\ (t\in\mathbb{R})$$

      **Un vecteur directeur de ~d~ est $\begin{pmatrix}1\\1\\-5\end{pmatrix}$.**

3. Le point de ~d~ de paramètre ~t~ est dans $P_3$ si et seulement si :

   $$\begin{align*} t+2(t-5)+3(49-5t) &= 26 \\ 137-12t &= 26 \\ t &= \dfrac{111}{12} \\ &= \dfrac{37}{4} \end{align*}$$

   Il y a une seule valeur de ~t~, donc **un seul point commun : $\left(\dfrac{37}{4}\,;\dfrac{17}{4}\,;\dfrac{11}{4}\right)$**.

   **Une bonne gerbe donne ~9.25~ dou, une moyenne ~4.25~ dou et une mauvaise ~2.75~ dou.** Vérification :

   $$\begin{align*} 3\times9.25+2\times4.25+2.75 &= 39 \\ 2\times9.25+3\times4.25+2.75 &= 34 \\ 9.25+2\times4.25+3\times2.75 &= 26 \end{align*}$$

4.
   a. On calcule les deux combinaisons :

      $$\begin{align*} 3L_2-2L_1 &: 5y+z=24 \\ 3L_3-L_1 &: 4y+8z=39 \end{align*}$$

      On fait disparaître ~y~ : ~5~ fois la deuxième équation moins ~4~ fois la première donne $40z-4z=195-96$, soit $36z=99$ et $z=\dfrac{11}{4}$. Alors $5y=24-\dfrac{11}{4}=\dfrac{85}{4}$, donc $y=\dfrac{17}{4}$. Enfin, $L_1$ donne $3x=39-\dfrac{34}{4}-\dfrac{11}{4}=\dfrac{111}{4}$, donc $x=\dfrac{37}{4}$. **On retrouve la solution.** Cette méthode s'appelle aujourd'hui le « pivot de Gauss » : elle était connue en Chine bien avant Gauss.
   b. Pour le point de ~d~ de paramètre ~t~, on a $5(t-5)+(49-5t)=24$. **Le plan d'équation $5y+z=24$ contient donc ~d~.** C'est normal : son équation est une combinaison de $L_1$ et $L_2$, vraies toutes les deux sur ~d~.

      Son vecteur normal $\begin{pmatrix}0\\5\\1\end{pmatrix}$ n'est pas colinéaire à $\begin{pmatrix}3\\2\\1\end{pmatrix}$, donc ce plan coupe $P_1$ suivant une droite : c'est ~d~. On remplace $P_2$ par un autre plan qui coupe $P_1$ suivant la même droite. **Les points communs aux trois plans sont toujours ceux de ~d~ et de $P_3$ : la solution ne change pas.**

5. Le nouveau plan a pour vecteur normal $\begin{pmatrix}5\\5\\2\end{pmatrix}$. Pour le point de ~d~ de paramètre ~t~ :

   $$5t+5(t-5)+2(49-5t)=73$$

   a. L'équation $5x+5y+2z=73$ est vraie pour tous les points de ~d~ : le plan contient ~d~. **Les trois plans ont toute la droite ~d~ en commun : il y a une infinité de solutions.** Le renseignement n'apporte rien de neuf : c'est la somme des deux premiers.

      Les trois volumes sont strictement positifs si et seulement si ~t>0~, $t-5>0$ et $49-5t>0$, c'est-à-dire **$5<t<9.8$**.
   b. Sur ~d~, le premier membre vaut toujours ~73~, jamais ~80~. Le plan d'équation $5x+5y+2z=80$ n'a aucun point commun avec ~d~ : il lui est parallèle. **Les trois plans n'ont aucun point commun : il n'y a pas de solution.** Les renseignements se contredisent.

      Pourtant, les vecteurs normaux $\begin{pmatrix}3\\2\\1\end{pmatrix}$, $\begin{pmatrix}2\\3\\1\end{pmatrix}$ et $\begin{pmatrix}5\\5\\2\end{pmatrix}$ ne sont pas colinéaires deux à deux : **les plans sont sécants deux à deux**. Les trois droites d'intersection n'ont aucun point commun. Prises deux à deux, elles sont dans un même plan : elles sont donc parallèles. Les trois plans forment un prisme. Le schéma montre les plans vus dans la direction de ~d~, sans respecter les angles : a) avec ~73~ dou, b) avec ~80~ dou.

      ```figure
      fenetre: -3.7 ; 3.7 ; -1.35 ; 1.75
      taille: grande
      description: Les trois plans vus dans la direction de la droite d : chaque plan apparaît comme une droite. Le troisième plan est en orange. a) Avec 73 dou, il passe par d. b) Avec 80 dou, les trois droites forment un triangle. Les angles ne sont pas respectés.
      ---
      segment(point(-1.022, -0.714, visible=faux), point(-3.621, 1.286, visible=faux), couleur="bleu", epaisseur=2)
      texte(-3.621, 1.466, "P₁")
      segment(point(-2.878, -0.714, visible=faux), point(-0.279, 1.286, visible=faux), couleur="bleu", epaisseur=2)
      texte(-0.279, 1.466, "P₂")
      segment(point(-3.6, 0, visible=faux), point(-0.3, 0, visible=faux), couleur="orange", epaisseur=2)
      point(-1.95, 0, etiquette="aucune")
      texte(-1.95, -0.27, "d")
      texte(-1.95, -1.15, "a)")
      segment(point(2.878, -0.714, visible=faux), point(0.279, 1.286, visible=faux), couleur="bleu", epaisseur=2)
      texte(0.279, 1.466, "P₁")
      segment(point(1.022, -0.714, visible=faux), point(3.621, 1.286, visible=faux), couleur="bleu", epaisseur=2)
      texte(3.621, 1.466, "P₂")
      segment(point(0.3, 0.953, visible=faux), point(3.6, 0.953, visible=faux), couleur="orange", epaisseur=2)
      point(1.95, 0, etiquette="aucune")
      texte(1.95, -0.27, "d")
      texte(1.95, -1.15, "b)")
      ```

6. Pour le point de ~d~ de paramètre ~t~ :

   $$\begin{align*} t+2(t-5)+m(49-5t) &= 26 \\ (3-5m)t &= 36-49m \end{align*}$$

   - Si $m\neq\dfrac{3}{5}$, le nombre $3-5m$ n'est pas nul : il y a une seule valeur de ~t~. **Les trois plans ont un seul point commun.**
   - Si $m=\dfrac{3}{5}$, le premier membre vaut ~0~ et le second $36-\dfrac{147}{5}=\dfrac{33}{5}$ : l'équation n'a pas de solution. **Les trois plans n'ont alors aucun point commun**, et le troisième est parallèle à ~d~.
