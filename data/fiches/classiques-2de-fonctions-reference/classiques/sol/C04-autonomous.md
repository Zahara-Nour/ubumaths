L'idée est que la durée d'un tour et la distance ne sont pas proportionnelles : c'est le carré de l'une qui est égal au cube de l'autre.

1. Pour la Terre, $\dfrac{T}{a}=1$. Pour Jupiter, $\dfrac{T}{a}=\dfrac{11.86}{5.203}$, soit $\dfrac{T}{a}\approx2.28$. **La durée n'est pas proportionnelle à la distance.**

   | | Mercure | Vénus | Terre |
   | --- | --- | --- | --- |
   | $a^3$ | $0.0580$ | $0.378$ | $1$ |
   | $T^2$ | $0.0581$ | $0.378$ | $1$ |

   | | Mars | Jupiter | Saturne |
   | --- | --- | --- | --- |
   | $a^3$ | $3.54$ | $141$ | $867$ |
   | $T^2$ | $3.54$ | $141$ | $867$ |

   **On conjecture que ~T^2=a^3~.** Comme ~T~ et ~a~ sont positifs :

   $$\begin{align*} T &= \sqrt{a^3} \\ &= \sqrt{a^2\times a} \\ &= a\sqrt{a} \end{align*}$$

   **$T=a\sqrt{a}$.**

2. Soit deux planètes aux distances ~a~ et ~b~, avec ~0<a<b~. La fonction cube est croissante, donc ~a^3<b^3~. La fonction racine carrée est croissante, donc $\sqrt{a^3}<\sqrt{b^3}$. **Le tour de la planète la plus éloignée dure plus longtemps.**

   On remplace ~a~ par ~4a~ : $4a\sqrt{4a}=4a\times2\sqrt{a}$, c'est-à-dire $8a\sqrt{a}$. **Quand la distance est multipliée par ~4~, la durée est multipliée par ~8~.**

   Pour Uranus, $19.2\sqrt{19.2}\approx84$. **Un tour dure ~84~ ans environ.**

   Pour la comète, $76^2=5\,776$, donc $a^3=5\,776$. À la calculatrice, $17.94^3\approx5\,773.9$ et $17.95^3\approx5\,783.5$. Donc ~17.94^3<a^3<17.95^3~. La fonction cube est croissante, donc **~17.94<a<17.95~**.

3. Un tour est un cercle de longueur $2\pi a$ ua, parcouru en $a\sqrt{a}$ années. La vitesse moyenne, en ua par an, est donc :

   $$\dfrac{2\pi a}{a\sqrt{a}}=\dfrac{2\pi}{\sqrt{a}}$$

   Pour la Terre, ~a=1~ : cette vitesse est $2\pi$ ua par an, c'est-à-dire environ ~29.8~ km/s. Pour une autre planète, elle est divisée par $\sqrt{a}$. **Donc $w(a)=\dfrac{29.8}{\sqrt{a}}$.**

   Soit ~0<a<b~. La fonction racine carrée est croissante, donc $0<\sqrt{a}<\sqrt{b}$. La fonction inverse est décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{\sqrt{a}}>\dfrac{1}{\sqrt{b}}$. On multiplie par ~29.8~, qui est positif : ~w(a)>w(b)~. **Plus une planète est loin du Soleil, plus elle est lente.**

   Pour Mercure, $\dfrac{29.8}{\sqrt{0.387}}\approx47.9$. Pour Jupiter, $\dfrac{29.8}{\sqrt{5.203}}\approx13.1$. **La vitesse de Mercure est d'environ ~47.9~ km/s, celle de Jupiter d'environ ~13.1~ km/s.**

4. Pour la Lune, ~27.3^2=c*r^3~, avec $r=384\,400$. Le satellite est à la distance $\dfrac{r}{x}$ et fait un tour en ~1~ jour, donc :

   $$1^2=c\times\left(\dfrac{r}{x}\right)^3$$

   C'est-à-dire $1=\dfrac{c\times r^3}{x^3}$, donc $x^3=c\times r^3$. Or $c\times r^3=27.3^2$, donc ~x^3=27.3^2=745.29~.

   À la calculatrice, $9.06^3\approx743.7$ et $9.07^3\approx746.1$. La fonction cube est croissante, donc **~9.06<x<9.07~**.

   $\dfrac{384\,400}{9.06}\approx42\,428$ et $\dfrac{384\,400}{9.07}\approx42\,381$. Le satellite est à environ $42\,400$ km du centre de la Terre. Or $42\,400-6\,371=36\,029$. **Son altitude est d'environ $36\,000$ km.**
