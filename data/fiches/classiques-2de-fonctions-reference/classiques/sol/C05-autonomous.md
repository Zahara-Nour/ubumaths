L'idée est que le produit pression × volume est constant : la pression est donc l'inverse du volume, multiplié par un nombre fixe.

1. On multiplie chaque volume par la pression :

   - $60\times1\,002=60\,120$
   - $50\times1\,199=59\,950$
   - $40\times1\,502=60\,080$
   - $30\times1\,995=59\,850$
   - $24\times2\,504=60\,096$
   - $20\times3\,003=60\,060$

   Le plus éloigné de $60\,000$ est $59\,850$. L'écart est $60\,000-59\,850=150$, et $\dfrac{150}{60\,000}=0.0025$, soit ~0.25~ %. **Tous les produits sont à moins de ~0.3~ % de $60\,000$ : les mesures sont en accord avec la loi.**

2. Soit ~a~ et ~b~ deux volumes tels que ~20<=a<b<=60~. La fonction inverse est décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{a}>\dfrac{1}{b}$. On multiplie par $60\,000$, qui est positif : ~P(a)>P(b)~. **La fonction ~P~ est décroissante sur $[20\,;60]$.**

   $P(v)=1\,500$ pour $v=\dfrac{60\,000}{1\,500}=40$. Comme ~P~ est décroissante, $P(v)\leqslant P(40)$ équivaut à ~v>=40~. **La pression est inférieure ou égale à $1\,500$ hPa pour les volumes de $[40\,;60]$.**

   $P(60)=1\,000$ et $P(50)=1\,200$ : la hausse est de ~200~ hPa. $P(30)=2\,000$ et $P(20)=3\,000$ : la hausse est de $1\,000$ hPa. **L'air est de plus en plus dur à comprimer.**

   ```courbe
   x: 0 ; 70
   y: 0 ; 3200
   grille: 10 ; 500
   axes: x = v (mL) ; y = P(v) (hPa)
   P(x) = 60000/x sur [20 ; 60]   bleu
   r(x) = 2000 sur [0 ; 30]   orange
   s(x) = 1000 sur [0 ; 60]   vert
   aire: r ; 0 ; 30
   aire: s ; 0 ; 60
   points: M(30 ; 2000), N(60 ; 1000)
   taille: moyenne
   description: Courbe décroissante de la fonction P sur l'intervalle [20 ; 60], avec deux rectangles qui ont l'origine pour sommet. Le sommet opposé est M(30 ; 2000) pour l'un, N(60 ; 1000) pour l'autre.
   ```

   Pour le point d'abscisse ~v~, le rectangle a pour largeur ~v~ et pour hauteur ~P(v)~. Son aire est $v\times\dfrac{60\,000}{v}$, c'est-à-dire $60\,000$. **Tous ces rectangles ont la même aire.** C'est la loi, lue sur la courbe. On l'a dessinée pour ~M~ et ~N~ : $30\times2\,000=60\,000$ et $60\times1\,000=60\,000$.

3. À la surface, la pression est de ~1~ bar et le produit est ~1*6=6~. À ~x~ mètres, il vaut encore ~6~, donc $\left(1+\dfrac{x}{10}\right)\times B(x)=6$. Alors :

   $$B(x)=\dfrac{6}{1+\dfrac{x}{10}}$$

   On multiplie le numérateur et le dénominateur par ~10~ : **$B(x)=\dfrac{60}{10+x}$**.

   Soit ~0<=a<b<=40~. Alors ~0<10+a<10+b~. La fonction inverse est décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{10+a}>\dfrac{1}{10+b}$. On multiplie par ~60~, qui est positif : ~B(a)>B(b)~. **La fonction ~B~ est décroissante sur $[0\,;40]$.**

   $\dfrac{60}{10+x}=4$ équivaut à ~60=4(10+x)~, donc ~10+x=15~ et ~x=5~. **Le volume est de ~4~ L à ~5~ m de profondeur.**

   ~B(0)=6~, ~B(10)=3~, ~B(30)=1.5~ et ~B(40)=1.2~. **Le ballon perd ~3~ L sur les dix premiers mètres, et seulement ~0.3~ L entre ~30~ et ~40~ m.**

4. À ~10~ m, la pression est ~1+10/10=2~ bars. Le produit est ~2*5=10~. Pour un volume de ~6~ L à ~x~ mètres :

   $$6\left(1+\dfrac{x}{10}\right)=10$$

   On multiplie par ~10~ : ~6(10+x)=100~, donc ~60+6x=100~ et $x=\dfrac{40}{6}=\dfrac{20}{3}$. Le volume de ~6~ L est atteint à environ ~6.7~ m de profondeur. On est parti de ~10~ m, et $10-\dfrac{20}{3}=\dfrac{10}{3}$. **Le danger commence après environ ~3.3~ m de remontée.** À la surface, l'air occuperait ~10~ L.

   **Il ne faut jamais bloquer sa respiration : on souffle en remontant.**
