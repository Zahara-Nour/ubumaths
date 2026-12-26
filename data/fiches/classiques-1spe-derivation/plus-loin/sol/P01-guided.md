Le trajet le plus court n'est pas le plus rapide : il vaut mieux courir un peu plus, car on court plus vite qu'on ne nage. On exprime la durée en fonction de ~x~, puis on cherche où sa dérivée change de signe.

1.
   a. Le produit $\left(\sqrt{A}-\sqrt{B}\right)\left(\sqrt{A}+\sqrt{B}\right)$ vaut ~A-B~. Avec $A=u(x+h)$ et $B=u(x)$, le numérateur devient ~u(x+h)-u(x)~ :

      $$\begin{align*} &\dfrac{\sqrt{u(x+h)}-\sqrt{u(x)}}{h} \\ &=\dfrac{u(x+h)-u(x)}{h\left(\sqrt{u(x+h)}+\sqrt{u(x)}\right)} \\ &=\dfrac{u(x+h)-u(x)}{h}\times\dfrac{1}{\sqrt{u(x+h)}+\sqrt{u(x)}} \end{align*}$$

      Le nombre par lequel on multiplie n'est pas nul, car ~u~ est strictement positive.

   b. Quand ~h~ se rapproche de ~0~, le premier facteur est le taux de variation de ~u~ : il se rapproche de ~u'(x)~. Le second se rapproche de $\dfrac{1}{\sqrt{u(x)}+\sqrt{u(x)}}=\dfrac{1}{2\sqrt{u(x)}}$. Le taux de variation de $\sqrt{u}$ se rapproche donc du produit de ces deux nombres :

      $$\left(\sqrt{u}\right)'(x)=\dfrac{u'(x)}{2\sqrt{u(x)}}$$

   c. Ici ~u(x)=x^2+1~. Comme ~x^2>=0~, on a ~u(x)>=1~, donc ~u~ est strictement positive. De plus ~u'(x)=2x~, donc :

      $$f'(x)=\dfrac{2x}{2\sqrt{x^2+1}}=\dfrac{x}{\sqrt{x^2+1}}$$

2.
   a. Le triangle $MHE$ est rectangle en $H$, avec $MH=10$ et $HE=x$. Le triangle $NKE$ est rectangle en $K$, avec $NK=36$ et $KE=39-x$. D'après le théorème de Pythagore, et comme ~36^2=1296~ :

      $$\begin{align*} ME &= \sqrt{x^2+100} \\ EN &= \sqrt{(39-x)^2+1296} \end{align*}$$

   b. Une durée est le quotient de la distance par la vitesse. On ajoute la durée de la course, $\dfrac{ME}{4.8}$, et celle de la nage, $\dfrac{EN}{2}$ : on obtient la formule annoncée.

   c. $$\begin{align*} t(39) &= \dfrac{\sqrt{1621}}{4.8}+\dfrac{\sqrt{1296}}{2} \\ &\approx 8.39+18 \\ &\approx 26.39 \end{align*}$$

      Le trajet dure environ **~26.39~ s**.

   d. Les côtés des deux triangles semblables sont proportionnels : $\dfrac{HE}{KE}=\dfrac{MH}{NK}$, c'est-à-dire $\dfrac{x}{39-x}=\dfrac{10}{36}$. Donc ~36x=390-10x~, puis ~46x=390~ et $x=\dfrac{390}{46}\approx8.48$.

      À la calculatrice, $t\left(\dfrac{390}{46}\right)\approx26.33$ : le trajet en ligne droite dure environ **~26.33~ s**.

3.
   a. Soit ~v(x)=(39-x)^2+1296~. On développe, puis on dérive :

      $$\begin{align*} v(x) &= x^2-78x+2817 \\ v'(x) &= 2x-78=-2(39-x) \end{align*}$$

      Les fonctions ~x^2+100~ et ~v~ sont strictement positives : on peut appliquer la propriété à leurs racines carrées. La première a pour dérivée $\dfrac{x}{\sqrt{x^2+100}}$ et la seconde :

      $$\dfrac{v'(x)}{2\sqrt{v(x)}}=-\dfrac{39-x}{\sqrt{(39-x)^2+1296}}$$

      On divise la première par ~4.8~, la seconde par ~2~, et on ajoute : on obtient l'expression de $t'(x)$.

   b. Pour ~x>0~, on a $x=\sqrt{x^2}$, donc :

      $$\begin{align*} \dfrac{\sqrt{x^2+100}}{x} &= \sqrt{\dfrac{x^2+100}{x^2}} \\ &= \sqrt{1+\dfrac{100}{x^2}} \end{align*}$$

      En prenant l'inverse, on obtient l'égalité demandée. Quand ~x~ augmente, $\dfrac{100}{x^2}$ diminue, donc $\sqrt{1+\dfrac{100}{x^2}}$ diminue, et son inverse **augmente**. En ~x=0~, le quotient vaut ~0~ ; il est ensuite strictement positif. Il est donc strictement croissant sur $[0\,;39]$.

   c. Posons ~d=39-x~. Le quotient s'écrit $\dfrac{d}{\sqrt{d^2+1296}}$, qui vaut $\dfrac{1}{\sqrt{1+\dfrac{1296}{d^2}}}$ pour ~d>0~. Comme à la question précédente, il augmente quand ~d~ augmente. Or ~d~ diminue quand ~x~ augmente, donc le quotient **diminue** quand ~x~ augmente.

      Dans $t'(x)$, le premier terme augmente ; on lui retranche un terme qui diminue. Donc $t'$ est **strictement croissante** sur $[0\,;39]$.

   d. On a $\sqrt{24^2+100}=\sqrt{676}=26$ et $\sqrt{15^2+1296}=\sqrt{1521}=39$. Donc :

      $$\begin{align*} t'(24) &= \dfrac{24}{4.8\times26}-\dfrac{15}{2\times39} \\ &= \dfrac{5}{26}-\dfrac{5}{26}=0 \end{align*}$$

      Comme $t'$ est strictement croissante, $t'(x)<0$ avant ~24~ et $t'(x)>0$ après.

      ```variation
      variable: x
      domain: 0, 24, 39

      sign: t'(x)
        0,24: -
        24: z
        24,39: +

      variation: t(x)
        0: t(0), top
        24: 299/12, bottom
        39: t(39), top
      ```

      $$t(24)=\dfrac{26}{4.8}+\dfrac{39}{2}=\dfrac{299}{12}\approx24.92$$

      **Le maître-nageur doit entrer dans l'eau à ~24~ m de $H$ ; il met alors environ ~24.92~ s.** Il gagne environ ~1.4~ s sur la ligne droite.

4.
   a. La perpendiculaire au rivage passant par $E$ est parallèle à $(MH)$ et à $(NK)$. Les angles alternes-internes sont donc égaux : ~i~ est aussi l'angle de sommet $M$ du triangle $MHE$, et ~r~ est l'angle de sommet $N$ du triangle $NKE$. Dans ces triangles rectangles, le sinus est le quotient du côté opposé par l'hypoténuse :

      $$\begin{align*} \sin i &= \dfrac{HE}{ME}=\dfrac{x}{\sqrt{x^2+100}} \\ \sin r &= \dfrac{KE}{EN}=\dfrac{39-x}{\sqrt{(39-x)^2+1296}} \end{align*}$$

   b. D'après les questions 3) a) et 4) a), $t'(x)=\dfrac{\sin i}{v_1}-\dfrac{\sin r}{v_2}$. Donc $t'(x)=0$ équivaut à $\dfrac{\sin i}{v_1}=\dfrac{\sin r}{v_2}$. Si ~x=39~, alors $\sin r=0$ mais $\sin i\neq0$ : aucune des deux égalités n'est possible. Sinon $\sin r\neq0$, et on obtient, en multipliant par $v_1$ et en divisant par $\sin r$ :

      $$\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}$$

      Pour ~x=24~, $\sin i=\dfrac{24}{26}=\dfrac{12}{13}$ et $\sin r=\dfrac{15}{39}=\dfrac{5}{13}$. Le quotient vaut $\dfrac{12}{5}=2.4$, et $\dfrac{v_1}{v_2}=\dfrac{4.8}{2}=2.4$ : l'égalité est vérifiée.

   c. L'égalité donne $\sin r\approx\dfrac{\sin30^\circ}{1.33}=\dfrac{0.5}{1.33}\approx0.376$. À la calculatrice, $r\approx22^\circ$. En entrant dans l'eau, le rayon lumineux **se rapproche de la perpendiculaire** à la surface.
