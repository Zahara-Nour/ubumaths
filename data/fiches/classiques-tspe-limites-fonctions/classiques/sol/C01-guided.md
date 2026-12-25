On étudie la formule d'Einstein tout près de ~x=1~, puis tout près de ~x=0~, et on la lit enfin dans l'autre sens : de l'énergie vers la vitesse.

1.
   a. On calcule chaque image avec la calculatrice.

      | $x$ | $E(x)$ | $C(x)$ |
      | --- | --- | --- |
      | $0.1$ | $0.00257$ | $0.00256$ |
      | $0.5$ | $0.0791$ | $0.0639$ |
      | $0.9$ | $0.661$ | $0.207$ |
      | $0.99$ | $3.11$ | $0.250$ |
      | $0.999$ | $10.9$ | $0.255$ |

   b. Les deux formules semblent d'accord **aux petites vitesses** : pour ~x=0.1~, les énergies sont presque égales. Pour ~x=0.9~, celle d'Einstein est déjà trois fois plus grande.

2.
   a. Comme $0\leqslant a<b<1$, on a $a^2<b^2<1$, donc $1-a^2>1-b^2>0$. La fonction racine carrée est strictement croissante, donc $\sqrt{1-a^2}>\sqrt{1-b^2}>0$. La fonction inverse est strictement décroissante sur $]0\,;+\infty[$ :

      $$\dfrac{1}{\sqrt{1-a^2}}<\dfrac{1}{\sqrt{1-b^2}}$$

      On soustrait ~1~, puis on multiplie par ~0.511~, qui est positif : ~E(a)<E(b)~. Donc **la fonction ~E~ est strictement croissante sur $[0\,;1[$**.
   b. Quand ~x~ tend vers ~1~ avec ~x<1~, le nombre ~1-x^2~ tend vers ~0~ en restant strictement positif. En posant $X=1-x^2$, comme $\sqrt{X}$ tend vers ~0~ quand ~X~ tend vers ~0~, le dénominateur $\sqrt{1-x^2}$ tend vers ~0~ en restant strictement positif. Son inverse tend donc vers $+\infty$. Par opérations :

      $$\lim\limits_{x \to 1,\ x<1} E(x)=+\infty$$

      **La droite d'équation ~x=1~ est asymptote verticale à la courbe de ~E~.**
   c. **Non.** Pour toute vitesse inférieure à ~c~, l'énergie est un nombre fini. Mais quand la vitesse s'approche de ~c~, l'énergie nécessaire dépasse n'importe quel nombre fixé d'avance. Aucune énergie finie ne donne la vitesse ~c~.
   d. Quand ~x~ tend vers ~1~, ~x^2~ tend vers ~1~. Par produit, **~C(x)~ tend vers $\dfrac{0.511}{2}=0.2555$**. C'est une limite finie : la formule classique ne voit pas l'obstacle. Elle laisse croire qu'un peu plus de ~0.2555~ MeV suffit pour dépasser la lumière.

      ```courbe
      x: 0 ; 1.1
      y: 0 ; 3
      grille: 0.2 ; 0.5
      E(x) = 0.511*(1/sqrt(1-x^2)-1)   bleu
      C(x) = 0.511*x^2/2   rouge pointillé
      asymptotes: x=1
      axes: x = v/c ; y = énergie (MeV)
      description: Les courbes de E, en bleu, et de C, en rouge pointillé, sont presque confondues près de 0. Près de x = 1, celle de E monte le long de son asymptote verticale, celle de C reste basse et dépasse x = 1.
      ```

      En bleu, la courbe de ~E~ ; en rouge pointillé, celle de ~C~, qui continue au-delà de ~x=1~.

3.
   a. On met au même dénominateur, puis on multiplie en haut et en bas par ~1+s~, qui n'est pas nul :

      $$\begin{align*} \dfrac{1}{s}-1 &= \dfrac{1-s}{s} \\ &= \dfrac{(1-s)(1+s)}{s(1+s)} \\ &= \dfrac{1-s^2}{s(1+s)} \end{align*}$$

      Or $s^2=1-x^2$, donc $1-s^2=x^2$. On obtient bien $\dfrac{1}{s}-1=\dfrac{x^2}{s(1+s)}$.
   b. Comme $0<x<1$, on a $0<1-x^2<1$, donc $0<s<1$. On multiplie $s<1$ par ~s~, qui est positif : $s^2<s$, c'est-à-dire $1-x^2<s$. Ainsi $1-x^2\leqslant s\leqslant1$.

      Quand ~x~ tend vers ~0~, ~1-x^2~ tend vers ~1~. D'après le théorème des gendarmes, **~s~ tend vers ~1~**.
   c. D'après la question 3) a), $E(x)=\dfrac{0.511\,x^2}{s(1+s)}$. On divise par $C(x)=\dfrac{0.511\,x^2}{2}$, qui n'est pas nul :

      $$\dfrac{E(x)}{C(x)}=\dfrac{2}{s(1+s)}$$

      Quand ~x~ tend vers ~0~, ~s~ tend vers ~1~, donc $s(1+s)$ tend vers ~2~. Par quotient :

      $$\lim\limits_{x \to 0,\ x>0} \dfrac{E(x)}{C(x)}=1$$

      Écrite directement avec ~x~, cette limite était une forme indéterminée du type « $\dfrac{0}{0}$ ». **Aux petites vitesses, la formule classique est une très bonne approximation de celle d'Einstein.**

4.
   a. Dans $[0\,;1[$, l'équation ~E(x)=y~ équivaut successivement à :

      $$\begin{align*} \dfrac{1}{\sqrt{1-x^2}}-1 &= \dfrac{y}{0.511} \\ \dfrac{1}{\sqrt{1-x^2}} &= g \\ \sqrt{1-x^2} &= \dfrac{1}{g} \\ 1-x^2 &= \dfrac{1}{g^2} \\ x^2 &= 1-\dfrac{1}{g^2} \end{align*}$$

      Les passages à l'inverse et au carré sont des équivalences, car tous ces nombres sont strictement positifs. Comme $y\geqslant0$, on a $g\geqslant1$, donc $0\leqslant1-\dfrac{1}{g^2}<1$. L'équation a donc une seule solution dans $[0\,;1[$ : **$V(y)=\sqrt{1-\dfrac{1}{g^2}}$**.
   b. Le nombre ~V(y)~ est compris entre ~0~ et ~1~, donc $V(y)^2\leqslant V(y)$. Ainsi :

      $$1-\dfrac{1}{g^2}\leqslant V(y)\leqslant1$$

      Quand ~y~ tend vers $+\infty$, ~g~ tend vers $+\infty$, donc $\dfrac{1}{g^2}$ tend vers ~0~. D'après le théorème des gendarmes :

      $$\lim\limits_{y \to +\infty} V(y)=1$$

      **La droite d'équation ~x=1~, où ~x~ se lit cette fois en ordonnée, est asymptote horizontale à la courbe de ~V~ en $+\infty$.** Plus on fournit d'énergie, plus la vitesse s'approche de ~c~, sans l'atteindre.
   c. Pour ~y=0.511~, on a ~g=2~, donc :

      $$V(0.511)=\sqrt{1-\dfrac{1}{4}}=\dfrac{\sqrt{3}}{2}\approx0.866$$

      Avec la formule classique, $\dfrac{0.511\,x^2}{2}=0.511$ donne ~x^2=2~, donc $x=\sqrt{2}\approx1.41$. L'électron irait **plus vite que la lumière**, ce qui est impossible : à cette énergie, la formule classique ne convient plus.

5.
   a. $g=1+\dfrac{104\,500}{0.511}\approx204\,502$. Pour ~V(y)~, la calculatrice affiche ~1~, ou un nombre comme ~0.999999999988~ si elle montre assez de chiffres. Elle ne permet pas de mesurer l'écart avec précision.
   b. D'après la question 4) a), $1-x^2=\dfrac{1}{g^2}$, c'est-à-dire $(1-x)(1+x)=\dfrac{1}{g^2}$. On divise par ~1+x~, qui n'est pas nul :

      $$1-x=\dfrac{1}{g^2(1+x)}$$

      Or $0\leqslant x\leqslant1$, donc $1\leqslant1+x\leqslant2$. On passe à l'inverse, qui change l'ordre, puis on divise par ~g^2~ :

      $$\dfrac{1}{2g^2}\leqslant1-x\leqslant\dfrac{1}{g^2}$$

   c. Comme ~v=cx~, l'écart est $c-v=c(1-x)$. Donc :

      $$\dfrac{3\times10^8}{2g^2}\leqslant c-v\leqslant\dfrac{3\times10^8}{g^2}$$

      Avec $g\approx204\,502$, on calcule $\dfrac{3\times10^8}{g^2}\approx0.00717$. Donc **$0.0035\leqslant c-v\leqslant0.0072$, en mètres par seconde**. Il manque à ces électrons moins d'un centimètre par seconde pour atteindre la vitesse de la lumière. Comme ~1+x~ est très proche de ~2~, l'écart réel est très proche de la plus petite valeur, environ ~0.0036~ m/s.
