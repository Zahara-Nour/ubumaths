Les droites passant par ~A~ permettent d'atteindre tous les points du cercle de rayon ~1~, et une pente rationnelle donne un triplet.

1. La droite ~d_t~ a pour équation ~y=t(x+1)~ et le cercle $\mathcal{C}$ a pour équation ~x^2+y^2=1~. Le point de ~d_t~ d'abscisse ~x~ appartient à $\mathcal{C}$ si et seulement si ~x^2-1+t^2 (x+1)^2=0~. Comme ~x^2-1=(x-1)(x+1)~, cette équation équivaut à :

   $$(x+1)\left(x-1+t^2(x+1)\right)=0$$

   La solution ~x=-1~ correspond au point ~A~. L'autre facteur est nul lorsque ~(1+t^2)x=1-t^2~, c'est-à-dire $x=\dfrac{1-t^2}{1+t^2}$, car $1+t^2\neq0$. On calcule alors :

   $$\begin{align*} x+1 &= \dfrac{1-t^2+1+t^2}{1+t^2}=\dfrac{2}{1+t^2} \\ y &= t(x+1)=\dfrac{2t}{1+t^2} \end{align*}$$

   Comme $x+1\neq0$, ce point est différent de ~A~. Donc **$M_t\left(\dfrac{1-t^2}{1+t^2}\,;\dfrac{2t}{1+t^2}\right)$**.

2. On remplace ~t~ par $\dfrac{p}{q}$, puis on multiplie le numérateur et le dénominateur par ~q^2~ :

   $$\begin{align*} \dfrac{1-t^2}{1+t^2} &= \dfrac{1-\frac{p^2}{q^2}}{1+\frac{p^2}{q^2}}=\dfrac{q^2-p^2}{q^2+p^2} \\ \dfrac{2t}{1+t^2} &= \dfrac{\frac{2p}{q}}{1+\frac{p^2}{q^2}}=\dfrac{2pq}{q^2+p^2} \end{align*}$$

   Comme ~M_t~ est sur $\mathcal{C}$, la somme des carrés de ses coordonnées vaut ~1~. En multipliant par ~(q^2+p^2)^2~ :

   $$(q^2-p^2)^2+(2pq)^2=(q^2+p^2)^2$$

   Ces trois nombres sont des entiers strictement positifs, car ~0<p<q~. On lit donc le triplet **$(q^2-p^2\,;2pq\,;q^2+p^2)$**.

   Prenons ~p=1~ et ~q=2~, ~3~, ~4~, etc. Les pentes sont toutes différentes, donc les droites, qui passent toutes par ~A~, sont distinctes et les points ~M_t~ sont tous différents. Or deux triplets proportionnels donnent le même point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$. **On obtient donc une infinité de triplets dont aucun n'est proportionnel à un autre.**

3. Pour chaque entier ~q~ de ~2~ à ~n~, l'entier ~p~ va de ~1~ à ~q-1~.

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

   `triplets(4)` renvoie une liste de six triplets :

   $$\begin{align*} &(3\,;4\,;5),\ (8\,;6\,;10), \\ &(5\,;12\,;13),\ (15\,;8\,;17), \\ &(12\,;16\,;20),\ (7\,;24\,;25) \end{align*}$$

4.
   a. On divise ~a^2+b^2=c^2~ par ~c^2~ : $\left(\dfrac{a}{c}\right)^2+\left(\dfrac{b}{c}\right)^2=1$, donc ~M~ est sur $\mathcal{C}$. Son abscisse est strictement positive, donc ~M~ est différent de ~A~. La droite ~(AM)~ a pour pente :

      $$t=\dfrac{\frac{b}{c}}{\frac{a}{c}+1}=\dfrac{b}{a+c}$$

      Donc **~M=M_t~** et ~t~ est un nombre **rationnel** strictement positif. De plus ~b^2=c^2-a^2<c^2~, donc ~b<c<a+c~ et **~t<1~**.

      On écrit $t=\dfrac{p}{q}$, avec ~p~ et ~q~ entiers et ~0<p<q~. D'après la question 2) :

      $$\dfrac{a}{c}=\dfrac{q^2-p^2}{q^2+p^2} \text{ et } \dfrac{b}{c}=\dfrac{2pq}{q^2+p^2}$$

      On pose $r=\dfrac{c}{q^2+p^2}$. Alors ~a=r(q^2-p^2)~, $b=r\times2pq$ et ~c=r(q^2+p^2)~ : **le triplet $(a\,;b\,;c)$ est proportionnel au triplet $(q^2-p^2\,;2pq\,;q^2+p^2)$**.

   b. Pour $(21\,;20\,;29)$ : $t=\dfrac{20}{21+29}=\dfrac{20}{50}=\dfrac{2}{5}$. On prend **~p=2~ et ~q=5~** et on retrouve ~25-4=21~, $2\times2\times5=20$ et ~25+4=29~.

      Pour $(119\,;120\,;169)$ : $t=\dfrac{120}{119+169}=\dfrac{120}{288}=\dfrac{5}{12}$. On prend **~p=5~ et ~q=12~** et on retrouve ~144-25=119~, $2\times5\times12=120$ et ~144+25=169~.
