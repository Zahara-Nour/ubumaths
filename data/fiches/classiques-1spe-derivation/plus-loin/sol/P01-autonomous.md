Le trajet le plus court n'est pas le plus rapide : il vaut mieux courir un peu plus, car on court plus vite qu'on ne nage. On exprime la durée en fonction de ~x~, puis on cherche où sa dérivée change de signe.

1. Soit ~x~ et ~x+h~ deux nombres de l'intervalle, avec $h\neq0$. Comme ~u~ est strictement positive, $\sqrt{u(x+h)}+\sqrt{u(x)}$ n'est pas nul. On multiplie par ce nombre et on utilise $\left(\sqrt{A}-\sqrt{B}\right)\left(\sqrt{A}+\sqrt{B}\right)=A-B$ :

   $$\begin{align*} &\dfrac{\sqrt{u(x+h)}-\sqrt{u(x)}}{h} \\ &=\dfrac{u(x+h)-u(x)}{h}\times\dfrac{1}{\sqrt{u(x+h)}+\sqrt{u(x)}} \end{align*}$$

   Quand ~h~ se rapproche de ~0~, le premier facteur se rapproche de ~u'(x)~ et le second de $\dfrac{1}{2\sqrt{u(x)}}$. Donc $\sqrt{u}$ est dérivable et $\left(\sqrt{u}\right)'=\dfrac{u'}{2\sqrt{u}}$.

2. Les triangles $MHE$ et $NKE$ sont rectangles en $H$ et en $K$. D'après le théorème de Pythagore, $ME=\sqrt{x^2+100}$ et $EN=\sqrt{(39-x)^2+1296}$. Chaque durée est le quotient de la distance par la vitesse :

   $$t(x)=\dfrac{\sqrt{x^2+100}}{4.8}+\dfrac{\sqrt{(39-x)^2+1296}}{2}$$

   **Ligne droite.** Si $E$ est sur $[MN]$, les triangles $MHE$ et $NKE$ sont semblables : $\dfrac{x}{39-x}=\dfrac{10}{36}$, donc ~46x=390~ et $x=\dfrac{390}{46}\approx8.48$. La durée est $t\left(\dfrac{390}{46}\right)\approx26.33$, soit environ **~26.33~ s**.

   **Nage la plus courte.** On a ~x=39~ et $t(39)=\dfrac{\sqrt{1621}}{4.8}+18\approx26.39$, soit environ **~26.39~ s**.

3. **Dérivée.** On a ~(39-x)^2+1296=x^2-78x+2817~, de dérivée ~2x-78=-2(39-x)~. Les deux expressions sous les racines sont strictement positives, donc :

   $$t'(x)=\dfrac{x}{4.8\sqrt{x^2+100}}-\dfrac{39-x}{2\sqrt{(39-x)^2+1296}}$$

   Comme $\sqrt{24^2+100}=26$ et $\sqrt{15^2+1296}=39$ :

   $$t'(24)=\dfrac{24}{4.8\times26}-\dfrac{15}{2\times39}=\dfrac{5}{26}-\dfrac{5}{26}=0$$

   **Variations de $t'$.** Pour ~x>0~, $x=\sqrt{x^2}$, donc $\dfrac{x}{\sqrt{x^2+100}}=\sqrt{\dfrac{x^2}{x^2+100}}=\dfrac{1}{\sqrt{1+\dfrac{100}{x^2}}}$. Quand ~x~ augmente, $\dfrac{100}{x^2}$ diminue, donc ce quotient augmente. Il vaut ~0~ en ~0~ et il est strictement positif ensuite : il est strictement croissant sur $[0\,;39]$.

   Avec ~d=39-x~, le second quotient s'écrit $\dfrac{d}{\sqrt{d^2+1296}}$. Pour la même raison, il augmente avec ~d~. Or ~d~ diminue quand ~x~ augmente : ce quotient diminue donc quand ~x~ augmente.

   Le premier terme de $t'(x)$ augmente et on lui retranche un terme qui diminue : $t'$ est **strictement croissante** sur $[0\,;39]$. Comme $t'(24)=0$, on obtient le signe de $t'(x)$ :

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

   **Le maître-nageur doit entrer dans l'eau à ~24~ m de $H$ ; il met alors environ ~24.92~ s.**

4. La perpendiculaire au rivage passant par $E$ est parallèle à $(MH)$ et à $(NK)$, donc les angles alternes-internes sont égaux : ~i~ est aussi l'angle de sommet $M$ du triangle rectangle $MHE$, et ~r~ l'angle de sommet $N$ du triangle rectangle $NKE$. Donc :

   $$\begin{align*} \sin i &= \dfrac{x}{\sqrt{x^2+100}} \\ \sin r &= \dfrac{39-x}{\sqrt{(39-x)^2+1296}} \end{align*}$$

   Ainsi $t'(x)=\dfrac{\sin i}{v_1}-\dfrac{\sin r}{v_2}$, et $t'(x)=0$ équivaut à $\dfrac{\sin i}{v_1}=\dfrac{\sin r}{v_2}$. Pour ~x=39~, $\sin r=0$ et $\sin i\neq0$ : aucune des deux égalités n'est possible. Sinon, on peut diviser par $\sin r$ :

   $$\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}$$

   Pour la lumière, $\sin r\approx\dfrac{\sin30^\circ}{1.33}\approx0.376$. À la calculatrice, **$r\approx22^\circ$** : en entrant dans l'eau, le rayon se rapproche de la perpendiculaire à la surface.
