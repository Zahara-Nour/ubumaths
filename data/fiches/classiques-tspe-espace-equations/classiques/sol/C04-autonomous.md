Chaque renseignement est l'équation d'un plan : résoudre le problème, c'est chercher les points communs à trois plans.

1. Les plans ont pour équations $3x+2y+z=39$ et $2x+3y+z=34$. Leurs vecteurs normaux $\begin{pmatrix}3\\2\\1\end{pmatrix}$ et $\begin{pmatrix}2\\3\\1\end{pmatrix}$ ne sont pas colinéaires : ils ont la même troisième coordonnée, mais des premières coordonnées différentes. **Les plans $P_1$ et $P_2$ sont donc sécants suivant une droite.**

   Un point commun aux deux plans vérifie la différence des deux équations : $x-y=5$. Avec ~x=t~, on a donc ~y=t-5~, puis :

   $$\begin{align*} z &= 39-3t-2(t-5) \\ &= 49-5t \end{align*}$$

   Réciproquement, pour tout réel ~t~ :

   $$\begin{align*} 3t+2(t-5)+(49-5t) &= 39 \\ 2t+3(t-5)+(49-5t) &= 34 \end{align*}$$

   **La droite ~d~ a donc pour représentation paramétrique :**

   $$\begin{cases} x=t \\ y=-5+t \\ z=49-5t \end{cases}\ (t\in\mathbb{R})$$

2. Le troisième renseignement donne le plan $P_3$, d'équation $x+2y+3z=26$. Le point de ~d~ de paramètre ~t~ est dans $P_3$ si et seulement si :

   $$\begin{align*} t+2(t-5)+3(49-5t) &= 26 \\ 137-12t &= 26 \\ t &= \dfrac{37}{4} \end{align*}$$

   Alors $y=\dfrac{17}{4}$ et $z=\dfrac{11}{4}$. **Une bonne gerbe donne ~9.25~ dou, une moyenne ~4.25~ dou et une mauvaise ~2.75~ dou.** Vérification :

   $$\begin{align*} 3\times9.25+2\times4.25+2.75 &= 39 \\ 2\times9.25+3\times4.25+2.75 &= 34 \\ 9.25+2\times4.25+3\times2.75 &= 26 \end{align*}$$

   **La droite ~d~ coupe $P_3$ en un seul point** : c'est l'unique point commun aux trois plans.

3. Pour le point de ~d~ de paramètre ~t~ :

   $$5t+5(t-5)+2(49-5t)=73$$

   **Avec ~73~ dou**, l'équation $5x+5y+2z=73$ est vraie sur toute la droite ~d~. Les trois plans ont la droite ~d~ en commun : **le système a une infinité de solutions**. Le renseignement est la somme des deux premiers. Pour des gerbes réelles, les volumes sont positifs : il faut $t-5\geqslant0$ et $49-5t\geqslant0$, c'est-à-dire $5\leqslant t\leqslant9.8$. Il reste une infinité de solutions.

   **Avec ~80~ dou**, l'équation n'est vraie pour aucun point de ~d~ : **il n'y a pas de solution**. Les renseignements se contredisent. Le troisième plan est parallèle à ~d~ sans la contenir. Son vecteur normal $\begin{pmatrix}5\\5\\2\end{pmatrix}$ n'est colinéaire ni à $\begin{pmatrix}3\\2\\1\end{pmatrix}$, ni à $\begin{pmatrix}2\\3\\1\end{pmatrix}$ : les plans sont sécants deux à deux. Les trois droites d'intersection sont parallèles, car elles n'ont aucun point commun et sont deux à deux dans un même plan. Les trois plans forment un prisme. Le schéma montre les plans vus dans la direction de ~d~, sans respecter les angles : a) avec ~73~ dou, b) avec ~80~ dou.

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

4. Pour le point de ~d~ de paramètre ~t~ :

   $$\begin{align*} t+2(t-5)+m(49-5t) &= 26 \\ (3-5m)t &= 36-49m \end{align*}$$

   - Si $m\neq\dfrac{3}{5}$, le nombre $3-5m$ n'est pas nul : il y a une seule valeur de ~t~. **Les trois plans ont un seul point commun.**
   - Si $m=\dfrac{3}{5}$, le premier membre vaut ~0~ et le second $36-\dfrac{147}{5}=\dfrac{33}{5}$ : l'équation n'a pas de solution. **Les trois plans n'ont aucun point commun**, et le troisième est parallèle à ~d~.
