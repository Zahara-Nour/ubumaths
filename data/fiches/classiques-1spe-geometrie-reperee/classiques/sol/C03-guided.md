À chaque triplet correspond un point du cercle de rayon ~1~. Les droites passant par ~A~ permettent d'atteindre tous les points du cercle, et une pente rationnelle donne un triplet.

1.
   a. Comme $c\neq0$, on peut diviser ~a^2+b^2=c^2~ par ~c^2~ : $\left(\dfrac{a}{c}\right)^2+\left(\dfrac{b}{c}\right)^2=1$. Le point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$ est à la distance ~1~ de ~O~ : **il appartient à $\mathcal{C}$**.
   b. Le triplet $(3\,;4\,;5)$ donne $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$. Le triplet $(6\,;8\,;10)$ donne $\left(\dfrac{6}{10}\,;\dfrac{8}{10}\right)$ : **c'est le même point**.

2.
   a. La droite ~d_t~ a pour pente ~t~ et passe par $A(-1\,;0)$ : son équation est **~y=t(x+1)~**.
   b. Le cercle $\mathcal{C}$ a pour équation ~x^2+y^2=1~. Le point ~M~ a pour ordonnée ~t(x+1)~. Il appartient à $\mathcal{C}$ si et seulement si ~x^2-1+t^2 (x+1)^2=0~. Or ~x^2-1=(x-1)(x+1)~, donc on peut factoriser par ~x+1~ : cette équation équivaut à $(x+1)\left(x-1+t^2(x+1)\right)=0$.
   c. Un produit est nul si et seulement si l'un de ses facteurs est nul. Le premier facteur donne ~x=-1~ : c'est le point ~A~. Le second donne ~(1+t^2)x=1-t^2~ et, comme $1+t^2\neq0$, $x=\dfrac{1-t^2}{1+t^2}$. On calcule alors :

      $$\begin{align*} x+1 &= \dfrac{1-t^2+1+t^2}{1+t^2}=\dfrac{2}{1+t^2} \\ y &= t(x+1)=\dfrac{2t}{1+t^2} \end{align*}$$

      Comme $x+1\neq0$, ce point est différent de ~A~. C'est le second point d'intersection : **$M_t\left(\dfrac{1-t^2}{1+t^2}\,;\dfrac{2t}{1+t^2}\right)$**.

3.
   a. Pour $t=\dfrac{1}{2}$, on a $1-t^2=\dfrac{3}{4}$ et $1+t^2=\dfrac{5}{4}$ :

      $$x=\dfrac{3}{4}\times\dfrac{4}{5}=\dfrac{3}{5} \text{ et } y=1\times\dfrac{4}{5}=\dfrac{4}{5}$$

      On lit le triplet **$(3\,;4\,;5)$**.

      Pour $t=\dfrac{2}{3}$, on a $1-t^2=\dfrac{5}{9}$ et $1+t^2=\dfrac{13}{9}$ :

      $$x=\dfrac{5}{9}\times\dfrac{9}{13}=\dfrac{5}{13} \text{ et } y=\dfrac{4}{3}\times\dfrac{9}{13}=\dfrac{12}{13}$$

      On lit le triplet **$(5\,;12\,;13)$**.

      Pour $t=\dfrac{1}{4}$, on a $1-t^2=\dfrac{15}{16}$ et $1+t^2=\dfrac{17}{16}$ :

      $$x=\dfrac{15}{16}\times\dfrac{16}{17}=\dfrac{15}{17} \text{ et } y=\dfrac{1}{2}\times\dfrac{16}{17}=\dfrac{8}{17}$$

      On lit le triplet **$(15\,;8\,;17)$**.

   b. On développe :

      $$\begin{align*} &(q^2-p^2)^2+(2pq)^2 \\ &= q^4-2p^2q^2+p^4+4p^2q^2 \\ &= q^4+2p^2q^2+p^4 \\ &= (q^2+p^2)^2 \end{align*}$$

      Comme ~0<p<q~, les nombres ~q^2-p^2~, ~2pq~ et ~q^2+p^2~ sont des entiers strictement positifs. Donc **$(q^2-p^2\,;2pq\,;q^2+p^2)$ est un triplet pythagoricien**.

   c. On remplace ~t~ par $\dfrac{p}{q}$, puis on multiplie le numérateur et le dénominateur par ~q^2~ :

      $$\begin{align*} \dfrac{1-t^2}{1+t^2} &= \dfrac{1-\frac{p^2}{q^2}}{1+\frac{p^2}{q^2}}=\dfrac{q^2-p^2}{q^2+p^2} \\ \dfrac{2t}{1+t^2} &= \dfrac{\frac{2p}{q}}{1+\frac{p^2}{q^2}}=\dfrac{2pq}{q^2+p^2} \end{align*}$$

      Ce sont bien les coordonnées du point associé au triplet de la question b).

   d. On prend ~p=1~ et ~q=2~, ~3~, ~4~, etc. Les pentes $\dfrac{1}{2}$, $\dfrac{1}{3}$, $\dfrac{1}{4}$, etc. sont toutes différentes. Les droites correspondantes passent toutes par ~A~ et sont distinctes, donc leurs seconds points d'intersection avec $\mathcal{C}$ sont tous différents. Or deux triplets proportionnels donnent le même point : **ces triplets, en nombre infini, ne sont donc jamais proportionnels entre eux**.

4.
   a. L'entier ~p~ va de ~1~ à ~q-1~ : en Python, `range(1, q)`.

      ```python
      def triplets(n):
          liste = []
          for q in range(2, n + 1):
              for p in range(1, q):
                  a = q**2 - p**2
                  b = 2 * p * q
                  c = q**2 + p**2
                  liste.append((a, b, c))
          return liste
      ```

   b. Les couples $(p\,;q)$ sont, dans l'ordre, $(1\,;2)$, $(1\,;3)$, $(2\,;3)$, $(1\,;4)$, $(2\,;4)$ et $(3\,;4)$. La liste contient six triplets :

      $$\begin{align*} &(3\,;4\,;5),\ (8\,;6\,;10), \\ &(5\,;12\,;13),\ (15\,;8\,;17), \\ &(12\,;16\,;20),\ (7\,;24\,;25) \end{align*}$$

5.
   a. Si on avait ~x=-1~, l'égalité ~x^2+y^2=1~ donnerait ~y=0~, et ~M~ serait le point ~A~. Donc $x\neq-1$ et on peut poser $t=\dfrac{y}{x+1}$. Alors ~y=t(x+1)~ : ~M~ est sur la droite ~d_t~ et sur $\mathcal{C}$, et il est différent de ~A~. **C'est donc ~M_t~.** De plus, ~y~ et ~x+1~ sont rationnels et $x+1\neq0$ : leur quotient ~t~ est **rationnel**.
   b. On calcule, en multipliant le numérateur et le dénominateur par ~c~ :

      $$t=\dfrac{\frac{b}{c}}{\frac{a}{c}+1}=\dfrac{b}{a+c}$$

      Les nombres ~a~, ~b~ et ~c~ sont strictement positifs, donc ~t>0~. De plus ~b^2=c^2-a^2<c^2~, donc ~b<c<a+c~ et ~t<1~.

   c. Soit $(a\,;b\,;c)$ un triplet pythagoricien. D'après les questions a) et b), le point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$ est le point ~M_t~, où ~t~ est rationnel et ~0<t<1~. On écrit $t=\dfrac{p}{q}$, avec ~p~ et ~q~ entiers et ~0<p<q~. D'après la question 3) c) :

      $$\dfrac{a}{c}=\dfrac{q^2-p^2}{q^2+p^2} \text{ et } \dfrac{b}{c}=\dfrac{2pq}{q^2+p^2}$$

      On pose $r=\dfrac{c}{q^2+p^2}$. Alors ~a=r(q^2-p^2)~, $b=r\times2pq$ et ~c=r(q^2+p^2)~ : **le triplet $(a\,;b\,;c)$ est proportionnel au triplet $(q^2-p^2\,;2pq\,;q^2+p^2)$**.

   d. Pour $(21\,;20\,;29)$ : $t=\dfrac{20}{21+29}=\dfrac{20}{50}=\dfrac{2}{5}$. On prend **~p=2~ et ~q=5~** et on retrouve ~25-4=21~, $2\times2\times5=20$ et ~25+4=29~.

      Pour $(119\,;120\,;169)$ : $t=\dfrac{120}{119+169}=\dfrac{120}{288}=\dfrac{5}{12}$. On prend **~p=5~ et ~q=12~** et on retrouve ~144-25=119~, $2\times5\times12=120$ et ~144+25=169~.
