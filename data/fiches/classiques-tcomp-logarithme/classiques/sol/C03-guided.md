On remarque un ajout quand il représente une part assez grande de la masse. Les masses que l'on distingue forment donc une suite géométrique, et le logarithme compte les échelons.

1.
   a. On a ~0.05*100=5~ et $0.05\times1\,000=50$. **À partir de ~100~ g, le seuil est ~5~ g ; à partir de ~1~ kg, il est ~50~ g.**
   b. Pour ~2~ kg, le seuil est $0.05\times2\,000=100$ g. Or ~60<100~ : **on ne remarque rien**. Pour ~500~ g, le seuil est ~0.05*500=25~ g. Or ~60>=25~ : **on remarque l'ajout**. Le même ajout se sent ou non selon la masse de départ.

2.
   a. Le plus petit ajout que l'on remarque à partir de $m_n$ est $0.05\,m_n$. Donc :

      $$m_{n+1}=m_n+0.05\,m_n=1.05\,m_n$$

      **La suite $(m_n)$ est géométrique, de raison ~1.05~ et de premier terme ~100~ : $m_n=100\times1.05^n$.**

   b. On cherche le plus petit ~n~ tel que $100\times1.05^n\geqslant200$, c'est-à-dire $1.05^n\geqslant2$. La fonction $\ln$ est strictement croissante et les nombres sont strictement positifs :

      $$\begin{align*} 1.05^n\geqslant2 &\iff n\ln(1.05)\geqslant\ln(2) \\ &\iff n\geqslant\dfrac{\ln(2)}{\ln(1.05)} \end{align*}$$

      On a divisé par $\ln(1.05)$, strictement positif car ~1.05>1~. Or $\dfrac{\ln(2)}{\ln(1.05)}\approx14.21$. **C'est l'échelon ~15~.**

   c. On a $\dfrac{m_n}{100}=1.05^n$, donc :

      $$E(m_n)=\dfrac{\ln(1.05^n)}{\ln(1.05)}=\dfrac{n\ln(1.05)}{\ln(1.05)}=n$$

      Le nombre d'échelons entre deux masses est la différence de leurs niveaux. De ~100~ g à ~200~ g :

      $$E(200)-E(100)=\dfrac{\ln(2)}{\ln(1.05)}\approx14.2$$

      De ~200~ g à ~400~ g :

      $$\begin{align*} E(400)-E(200) &= \dfrac{\ln(4)-\ln(2)}{\ln(1.05)} \\ &= \dfrac{\ln(2)}{\ln(1.05)}\approx14.2 \end{align*}$$

      De ~100~ g à ~1~ kg :

      $$E(1\,000)-E(100)=\dfrac{\ln(10)}{\ln(1.05)}\approx47.2$$

      **Il y a environ ~14.2~ échelons dans les deux premiers cas, et environ ~47.2~ dans le troisième.** Passer de ~200~ g à ~400~ g fait le même effet que passer de ~100~ g à ~200~ g, alors que l'on ajoute deux fois plus.

3.
   a. On a $\ln(1)=0$, donc **~E(100)=0~**. Soit ~c>=1~ et ~x>=100~. Alors :

      $$\begin{align*} E(cx) &= \dfrac{\ln(c)+\ln\left(\frac{x}{100}\right)}{\ln(1.05)} \\ &= \dfrac{\ln(c)}{\ln(1.05)}+E(x) \end{align*}$$

      Donc **$E(cx)-E(x)=\dfrac{\ln(c)}{\ln(1.05)}$, qui ne dépend que de ~c~**. Pour ~c=1.05~, ce nombre est ~1~ : **$E(1.05x)=E(x)+1$**. Ajouter ~5~ % fait monter d'un échelon.

      **« Quand le stimulus est multiplié par un même nombre, la sensation augmente d'une même quantité. »** C'est la loi de Fechner.

   b. On écrit $E(x)=\dfrac{1}{\ln(1.05)}\left(\ln(x)-\ln(100)\right)$. Donc :

      $$E'(x)=\dfrac{1}{x\ln(1.05)}\text{ et }E''(x)=-\dfrac{1}{x^2\ln(1.05)}$$

      Comme $\ln(1.05)>0$, on a $E'(x)>0$ et $E''(x)<0$. **La fonction ~E~ est strictement croissante et concave sur $[100\,;+\infty[$.** La sensation augmente avec la masse, mais de plus en plus lentement : **la même quantité ajoutée se remarque de moins en moins**.

      Sur la figure, les masses de ~A~, ~B~, ~C~ et ~D~ doublent d'un point au suivant. Leurs niveaux de sensation sont régulièrement espacés.

      ```courbe
      x: 0 ; 1000
      y: 0 ; 50
      grille: 100 ; 10
      axes: x = Masse (g) ; y = Niveau de sensation
      E(x) = ln(x/100)/ln(1.05) sur [100 ; 1000]   bleu
      points: A(100 ; 0), B(200 ; 14.21), C(400 ; 28.41), D(800 ; 42.62)
      taille: grande
      description: La courbe bleue de E, sur l'intervalle de 100 à 1000, monte de moins en moins vite. Les points A, B, C et D ont pour abscisses 100, 200, 400 et 800 ; leurs hauteurs, 0, 14.2, 28.4 et 42.6 environ, sont régulièrement espacées.
      ```

   c. On calcule :

      $$E'(100)=\dfrac{1}{100\ln(1.05)}\approx0.205$$

      $$E'(1\,000)=\dfrac{1}{1\,000\ln(1.05)}\approx0.0205$$

      À partir de ~100~ g, un gramme de plus fait monter d'environ ~0.205~ échelon. À partir de ~1~ kg, il fait monter d'environ ~0.0205~ échelon. **La sensation augmente dix fois moins vite à ~1~ kg qu'à ~100~ g.**

   d. On cherche ~x~ tel que ~E(x)=60~ :

      $$\begin{align*} E(x)=60 &\iff \ln\left(\dfrac{x}{100}\right)=60\ln(1.05) \\ &\iff x=100\,\mathrm{e}^{60\ln(1.05)} \end{align*}$$

      C'est $100\times1.05^{60}$, soit **environ $1\,868$ g**. À l'échelon ~60~, la masse est presque ~19~ fois plus grande qu'à l'échelon ~0~.

4.
   a. On remplace ~y~ par $\dfrac{y}{100}$ :

      $$\begin{align*} M\left(\dfrac{y}{100}\right) &= -\dfrac{5}{\ln(100)}\left(\ln\left(\dfrac{y}{y_0}\right)-\ln(100)\right) \\ &= M(y)+5 \end{align*}$$

      **La magnitude augmente de ~5~.** Comme $\ln$ est strictement croissante, le signe « moins » rend la fonction ~M~ strictement décroissante : **plus un astre est éclatant, plus sa magnitude est petite**.

   b. Soit $y_1$ et $y_2$ les éclats de deux astres. On a :

      $$M(y_2)-M(y_1)=\dfrac{5}{\ln(100)}\ln\left(\dfrac{y_1}{y_2}\right)$$

      On note ~d~ cette différence. Alors $\ln\left(\dfrac{y_1}{y_2}\right)=\dfrac{d\ln(100)}{5}$, donc :

      $$\dfrac{y_1}{y_2}=\mathrm{e}^{\frac{d\ln(100)}{5}}$$

      Pour ~d=1~, on trouve $\mathrm{e}^{\frac{\ln(100)}{5}}\approx2.51$. **Une magnitude de moins, c'est un éclat environ ~2.51~ fois plus grand.**

   c. L'écart de magnitude est ~d=6-(-1.46)=7.46~. On calcule :

      $$\mathrm{e}^{\frac{7.46\ln(100)}{5}}\approx964$$

      **Sirius est environ ~964~ fois plus éclatante qu'une étoile à peine visible.**

   d. L'écart de magnitude est ~d=-12.7-(-26.7)=14~. On calcule :

      $$\mathrm{e}^{\frac{14\ln(100)}{5}}\approx398\,000$$

      **Le Soleil est environ $400\,000$ fois plus éclatant que la pleine Lune.** L'échelle des magnitudes résume cet écart énorme par le nombre ~14~.

   e. Soit ~y~ l'éclat d'une des deux étoiles : ~M(y)=3~. L'éclat de l'ensemble est ~2y~. Donc :

      $$M(2y)=M(y)-\dfrac{5\ln(2)}{\ln(100)}\approx2.25$$

      **L'élève a tort : la magnitude est environ ~2.25~.** Ce sont les éclats qui s'ajoutent, pas les magnitudes. L'ensemble est plus éclatant qu'une seule étoile, donc sa magnitude est plus petite que ~3~.

5.
   a. On a $\ln(2x)=\ln(2)+\ln(x)$. Donc :

      $$\begin{align*} F(2x) &= k\,\mathrm{e}^{a\ln(2)+a\ln(x)} \\ &= \mathrm{e}^{a\ln(2)}\times F(x) \end{align*}$$

      **Le quotient est $\mathrm{e}^{a\ln(2)}$, c'est-à-dire $2^a$ : il ne dépend pas de ~x~.** Pour Stevens, quand le stimulus double, c'est le quotient des sensations qui est constant. Pour Fechner, c'est leur différence.

   b. On compare chaque sensation à la précédente :

      | Stimulus | Différence | Quotient |
      | --- | --- | --- |
      | de $1$ à $2$ | $3.2$ | $1.32$ |
      | de $2$ à $4$ | $4.2$ | $1.32$ |
      | de $4$ à $8$ | $5.6$ | $1.32$ |
      | de $8$ à $16$ | $7.3$ | $1.32$ |

      Le stimulus double à chaque ligne. Les différences ne sont pas constantes : la loi de Fechner ne convient pas. Les quotients, arrondis au centième, sont tous égaux. **La loi de Stevens convient le mieux.**

   c. On a $F(1)=k\,\mathrm{e}^{a\ln(1)}=k$, donc **~k=10~**. De plus, $\mathrm{e}^{a\ln(2)}\approx1.32$, donc $a\ln(2)\approx\ln(1.32)$ et :

      $$a\approx\dfrac{\ln(1.32)}{\ln(2)}\approx0.40$$

      Le stimulus ~32~ est le double de ~16~. On prévoit donc $30.3\times1.32\approx40$. **La sensation prévue est environ ~40~.** Le stimulus est ~32~ fois plus grand que ~1~, mais la sensation seulement ~4~ fois plus grande.

   d. On a $F(x)=k\,\mathrm{e}^{a\ln(x)}$, avec ~k>0~. Donc :

      $$\ln(F(x))=\ln(k)+a\ln(x)$$

      C'est une fonction affine de $\ln(x)$. **Les points sont alignés**, sur une droite de pente ~a~ et d'ordonnée à l'origine $\ln(k)$. C'est un moyen simple de reconnaître la loi de Stevens sur des données.
