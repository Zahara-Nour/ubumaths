La puissance s'écrit avec ~x^2+y^2~, quel que soit le cercle. Quand on égale deux puissances, les carrés se simplifient : il reste l'équation d'une droite.

1.
   a. Les nombres $\Omega M$ et ~R~ sont positifs : comparer $\Omega M^2$ et $R^2$ revient à comparer $\Omega M$ et ~R~.

      - $M$ est à l'extérieur de $\mathcal{C}$ si et seulement si $\Omega M>R$, c'est-à-dire $p(M)>0$.
      - $M$ est sur $\mathcal{C}$ si et seulement si $\Omega M=R$, c'est-à-dire $p(M)=0$.
      - $M$ est à l'intérieur de $\mathcal{C}$ si et seulement si $\Omega M<R$, c'est-à-dire $p(M)<0$.

   b. Avec $\Omega M^2=(x-a)^2+(y-b)^2$ :

      $$\begin{align*} p(M) &= (x-a)^2+(y-b)^2-R^2 \\ &= x^2+y^2-2ax-2by+a^2+b^2-R^2 \end{align*}$$

      Le cercle est l'ensemble des points tels que $p(M)=0$. Donc, **quand son équation développée est écrite sous la forme $x^2+y^2+\ldots=0$, $p(M)$ est le premier membre de cette équation**.

      Pour le cercle d'équation ~x^2+y^2-6x+5=0~, la puissance du point $(1\,;4)$ est ~1+16-6+5~, c'est-à-dire **~16~**.

   c. La tangente en $T$ est perpendiculaire au rayon $[\Omega T]$ : le triangle $\Omega TM$ est rectangle en $T$. D'après le théorème de Pythagore, $\Omega M^2=\Omega T^2+MT^2$. Comme $\Omega T=R$, on obtient $MT^2=\Omega M^2-R^2$, c'est-à-dire **$MT^2=p(M)$**.

2.
   a. Le carré du rayon est ~5~ :

      $$\begin{align*} &(x-5)^2+(y-5)^2=5 \\ &\iff x^2-10x+25+y^2-10y+25=5 \\ &\iff x^2+y^2-10x-10y+45=0 \end{align*}$$

   b. D'après la question 1) b), chaque puissance est le premier membre de l'équation développée :

      $$\begin{align*} &p_1(M)=p_2(M) \\ &\iff x^2+y^2-25=x^2+y^2-10x-10y+45 \\ &\iff 10x+10y=70 \\ &\iff x+y=7 \end{align*}$$

   c. Un point commun aux deux cercles vérifie $p_1(M)=0$ et $p_2(M)=0$. Ses deux puissances sont égales : il est donc sur la droite d'équation ~x+y=7~.

      Réciproquement, un point de cette droite a la même puissance par rapport aux deux cercles : s'il est sur $\mathcal{C}_1$, il est aussi sur $\mathcal{C}_2$. Il reste donc à chercher les points de la droite situés sur $\mathcal{C}_1$. On remplace ~y~ par ~7-x~ :

      $$\begin{align*} &x^2+(7-x)^2=25 \\ &\iff 2x^2-14x+24=0 \\ &\iff x^2-7x+12=0 \\ &\iff (x-3)(x-4)=0 \end{align*}$$

      Pour ~x=3~, ~y=4~ ; pour ~x=4~, ~y=3~. Les points communs sont **$(3\,;4)$ et $(4\,;3)$**. L'axe radical est **la droite qui passe par les deux points communs**.

   d. La droite d'équation ~x+y-7=0~ a pour vecteur normal $(1\,;1)$. Les centres sont $O$ et $(5\,;5)$ : la droite des centres est dirigée par le vecteur $(5\,;5)$, colinéaire à $(1\,;1)$. **L'axe radical est donc perpendiculaire à la droite des centres.**

3.
   a. $\mathcal{C}_3$ a pour équation ~x^2+y^2-4=0~. $\mathcal{C}_4$ a pour équation ~(x-8)^2+y^2=16~, c'est-à-dire ~x^2+y^2-16x+48=0~. Donc :

      $$\begin{align*} &p_3(M)=p_4(M) \\ &\iff x^2+y^2-4=x^2+y^2-16x+48 \\ &\iff 16x=52 \\ &\iff x=\dfrac{13}{4} \end{align*}$$

      L'axe radical est **la droite d'équation $x=\dfrac{13}{4}$**.

   b. On remplace ~x~ par $\dfrac{13}{4}$ :

      $$\begin{align*} p_3(M) &= \left(\dfrac{13}{4}\right)^2+y^2-4 \\ &= \dfrac{169}{16}-\dfrac{64}{16}+y^2 \\ &= \dfrac{105}{16}+y^2 \end{align*}$$

      Comme ~y^2>=0~, $p_3(M)>0$ : $M$ est à l'extérieur de $\mathcal{C}_3$. Or $p_4(M)=p_3(M)$, donc $p_4(M)>0$ et $M$ est aussi à l'extérieur de $\mathcal{C}_4$. En particulier, les deux cercles n'ont aucun point commun, car un tel point serait sur l'axe.

   c. D'après la question 1) c), $MT^2=p_3(M)$ et $MU^2=p_4(M)$. Ces deux nombres sont égaux, donc **$MT=MU$** : depuis un point de l'axe, les tangentes aux deux cercles ont la même longueur.

4.
   a. D'après la question 1) b) :

      $$\begin{align*} p(M) &= x^2+y^2-2ax-2by+a^2+b^2-R^2 \\ p'(M) &= x^2+y^2-2cx-2dy+c^2+d^2-R'^2 \end{align*}$$

      En soustrayant, ~x^2+y^2~ disparaît. Il reste $(2c-2a)x+(2d-2b)y+k$, c'est-à-dire l'expression annoncée, avec :

      $$k=a^2+b^2-R^2-c^2-d^2+R'^2$$

   b. L'égalité $p(M)=p'(M)$ équivaut à $2(c-a)x+2(d-b)y+k=0$. Les centres sont distincts, donc ~c-a~ et ~d-b~ ne sont pas tous les deux nuls : c'est une équation de droite.

      Cette droite a pour vecteur normal $(2(c-a)\,;2(d-b))$, qui est égal à $2\,\overrightarrow{\Omega\Omega'}$. **C'est donc une droite perpendiculaire à $(\Omega\Omega')$.**

   c. Si les centres sont confondus, alors $p(M)-p'(M)=-R^2+R'^2$ pour tout point $M$. Les rayons sont positifs et différents, donc ce nombre n'est pas nul : **aucun point** n'a la même puissance par rapport aux deux cercles, il n'y a pas d'axe radical.

5.
   a. $\mathcal{C}_5$ a pour équation ~(x-2)^2+(y-6)^2=1~, c'est-à-dire ~x^2+y^2-4x-12y+39=0~. Donc :

      $$\begin{align*} &p_3(M)=p_5(M) \\ &\iff x^2+y^2-4=x^2+y^2-4x-12y+39 \\ &\iff 4x+12y-43=0 \end{align*}$$

   b. L'axe radical de $\mathcal{C}_3$ et $\mathcal{C}_4$ a pour équation $x=\dfrac{13}{4}$. On remplace dans ~4x+12y-43=0~ : on obtient ~13+12y-43=0~, donc ~12y=30~ et $y=\dfrac{5}{2}$. Ainsi **$I\left(\dfrac{13}{4}\,;\dfrac{5}{2}\right)$**.

   c. Le point $I$ est sur les deux premiers axes, donc $p_3(I)=p_4(I)$ et $p_3(I)=p_5(I)$. On en déduit $p_4(I)=p_5(I)$ : **$I$ est sur l'axe radical de $\mathcal{C}_4$ et $\mathcal{C}_5$**. Les trois axes radicaux passent par $I$.

   d. On calcule :

      $$\begin{align*} p_3(I) &= \left(\dfrac{13}{4}\right)^2+\left(\dfrac{5}{2}\right)^2-4 \\ &= \dfrac{169}{16}+\dfrac{100}{16}-\dfrac{64}{16} \\ &= \dfrac{205}{16} \end{align*}$$

      Les trois puissances de $I$ sont égales à $\dfrac{205}{16}$, qui est strictement positif : $I$ est à l'extérieur des trois cercles. Si $T$ est le point de contact d'une des six tangentes, alors, d'après la question 1) c), $IT^2=\dfrac{205}{16}$. La distance $IT$ est donc la même pour les six points de contact :

      $$\sqrt{\dfrac{205}{16}}=\dfrac{\sqrt{205}}{4}\approx3.58$$

      **Les six points de contact sont sur le cercle de centre $I$ et de rayon $\dfrac{\sqrt{205}}{4}$**, en pointillés sur la figure. Les trois axes radicaux sont en tirets.

      ```figure
      fenetre: -3 ; 13 ; -5 ; 8
      taille: grande
      axes: oui
      graduations: non
      description: Les trois cercles, leurs trois axes radicaux en tirets, concourants en I, et le cercle de centre I en pointillés, qui passe par les six points de contact des tangentes issues de I.
      ---
      O3 = point(0, 0, couleur="bleu", etiquette="aucune")
      O4 = point(8, 0, couleur="orange", etiquette="aucune")
      O5 = point(2, 6, couleur="vert", etiquette="aucune")
      c3 = cercle(O3, rayon=2, couleur="bleu")
      c4 = cercle(O4, rayon=4, couleur="orange")
      c5 = cercle(O5, rayon=1, couleur="vert")
      I = point(3.25, 2.5, etiquette="aucune")
      A1 = point(3.25, 0, visible=faux)
      droite(I, A1, couleur="noir", trait="tirets")
      A2 = point(-0.5, 3.75, visible=faux)
      droite(I, A2, couleur="noir", trait="tirets")
      A3 = point(0.75, 0, visible=faux)
      droite(I, A3, couleur="noir", trait="tirets")
      g = cercle(I, rayon=sqrt(205)/4, couleur="noir", trait="pointilles")
      T1 = intersection(g, c3, 1)
      T2 = intersection(g, c3, 2)
      T3 = intersection(g, c4, 1)
      T4 = intersection(g, c4, 2)
      T5 = intersection(g, c5, 1)
      T6 = intersection(g, c5, 2)
      style(T1, etiquette="aucune", couleur="bleu")
      style(T2, etiquette="aucune", couleur="bleu")
      style(T3, etiquette="aucune", couleur="orange")
      style(T4, etiquette="aucune", couleur="orange")
      style(T5, etiquette="aucune", couleur="vert")
      style(T6, etiquette="aucune", couleur="vert")
      texte(-1.9, 1.9, "C₃", couleur="bleu")
      texte(11.6, 3.5, "C₄", couleur="orange")
      texte(4.1, 7, "C₅", couleur="vert")
      texte(4.5, 2.9, "I", couleur="noir")
      ```
