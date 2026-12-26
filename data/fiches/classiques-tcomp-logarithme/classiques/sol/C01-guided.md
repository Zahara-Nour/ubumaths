Dans une table de puissances, multiplier deux nombres revient à additionner leurs numéros. Le logarithme népérien apparaît quand la table devient de plus en plus serrée.

1.
   a. Le numéro de ~16~ est ~4~, celui de ~64~ est ~6~. La somme est ~4+6=10~, et ~10~ est le numéro de $1\,024$. On vérifie : **$16\times64=1\,024$**.
   b. Pour tous entiers naturels ~n~ et ~p~, **$2^n\times2^p=2^{n+p}$** : le numéro d'un produit est la somme des numéros.
   c. Pour un quotient, on soustrait les numéros. Le numéro de ~512~ est ~9~, celui de ~32~ est ~5~. Or ~9-5=4~, et ~4~ est le numéro de ~16~. Donc **$512\div32=16$**.
   d. **Non : ~3~ et ~5~ ne sont pas dans le tableau.** Les puissances de ~2~ sont trop éloignées les unes des autres : la plupart des nombres manquent.

2.
   a. On a $t_{n+1}=1.001\,t_n=t_n+0.001\,t_n$, donc **$t_{n+1}=t_n+\dfrac{t_n}{1\,000}$**. Diviser par $1\,000$, c'est décaler la virgule de trois rangs. **Chaque terme s'obtient donc par un décalage de virgule et une addition.**

      La suite $(t_n)$ est géométrique, de raison ~1.001~ et de premier terme ~1~ : **$t_n=1.001^n$**.

   b. La fonction $\ln$ est strictement croissante et les nombres sont strictement positifs. Donc :

      $$\begin{align*} t_n\geqslant2 &\iff \ln(1.001^n)\geqslant\ln(2) \\ &\iff n\ln(1.001)\geqslant\ln(2) \\ &\iff n\geqslant\dfrac{\ln(2)}{\ln(1.001)} \end{align*}$$

      On a divisé par $\ln(1.001)$, qui est strictement positif car ~1.001>1~ : le sens de l'inégalité ne change pas. La calculatrice donne $\dfrac{\ln(2)}{\ln(1.001)}\approx693.49$. **Le plus petit entier qui convient est ~694~.**

   c. Pour ~2~, on compare les deux termes voisins : $2-1.99901=0.00099$ et $2.00101-2=0.00101$. Le plus proche a pour numéro **~693~**. Pour ~3~ : $3-2.99952=0.00048$ et $3.00252-3=0.00252$. Le plus proche a pour numéro **$1\,099$**.

      La somme des numéros est $693+1\,099=1\,792$. On lit $t_{1792}\approx5.99607$ : **on retrouve à peu près $2\times3=6$**. L'écart est environ ~0.004~, et $\dfrac{0.004}{6}\approx0.0007$ : **l'erreur est inférieure à ~0.1~ %**.

3.
   a. On calcule :

      $$R_h\left((1+h)^n\right)=\dfrac{n\ln(1+h)}{\ln(1+h)}=n$$

      **Le numéro de $(1+h)^n$ est bien ~n~.** Pour ~a>0~ et ~b>0~, on a $\ln(ab)=\ln(a)+\ln(b)$. On divise par $\ln(1+h)$ : **$R_h(ab)=R_h(a)+R_h(b)$**.

   b. On a $L_h(2)=\dfrac{h\ln(2)}{\ln(1+h)}$. La calculatrice donne :

      | $h$ | $L_h(2)$ |
      | --- | --- |
      | $0.1$ | $0.7273$ |
      | $0.01$ | $0.6966$ |
      | $0.001$ | $0.6935$ |

   c. Comme $\ln(1)=0$, on peut écrire :

      $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

      C'est le taux de variation de $\ln$ entre ~1~ et ~1+h~. Quand ~h~ tend vers ~0~, il tend vers le nombre dérivé de $\ln$ en ~1~, c'est-à-dire $\dfrac{1}{1}=1$. **La limite de $\dfrac{\ln(1+h)}{h}$ est ~1~.**

      Pour ~x>0~, on divise $\ln(x)$ par ce quotient :

      $$L_h(x)=\dfrac{h\ln(x)}{\ln(1+h)}=\dfrac{\ln(x)}{\frac{\ln(1+h)}{h}}$$

      Donc **$L_h(x)$ tend vers $\ln(x)$ quand ~h~ tend vers ~0~**. En particulier, **$L_h(2)$ tend vers $\ln(2)\approx0.6931$**, ce que le tableau laissait prévoir.

      **Le logarithme népérien de ~x~ est donc le « numéro » de ~x~, multiplié par ~h~, dans une table infiniment serrée.**

4.
   a. On a $N(10^7)=10^7\ln(1)$, donc **$N(10^7)=0$**. Pour étudier ~N~, on écrit $N(x)=10^7\left(\ln(10^7)-\ln(x)\right)$. Ainsi :

      $$N'(x)=-\dfrac{10^7}{x}$$

      Ce nombre est strictement négatif : **~N~ est strictement décroissante sur $]0\,;10^7]$**.

      Quand ~x~ tend vers ~0~, $\ln(x)$ tend vers $-\infty$. Donc **$N(x)$ tend vers $+\infty$**. À l'inverse de $\ln$, ce logarithme diminue quand le nombre augmente.

   b. On a **$N(1)=10^7\ln(10^7)$**, qui n'est pas nul. Prenons ~a=b=1~ : alors $N(ab)=N(1)$, mais $N(a)+N(b)=2N(1)$. **L'égalité $N(ab)=N(a)+N(b)$ n'est donc pas toujours vraie.**

      Soit ~a~ et ~b~ dans $]0\,;10^7]$. Alors $\dfrac{ab}{10^7}$ est aussi dans $]0\,;10^7]$. On additionne :

      $$\begin{align*} N(a)+N(b) &= 10^7\left(\ln\left(\dfrac{10^7}{a}\right)+\ln\left(\dfrac{10^7}{b}\right)\right) \\ &= 10^7\ln\left(\dfrac{10^7\times10^7}{ab}\right) \end{align*}$$

      Or $\dfrac{10^7\times10^7}{ab}$ est le quotient de $10^7$ par $\dfrac{ab}{10^7}$. Donc **$N(a)+N(b)=N\left(\dfrac{ab}{10^7}\right)$**. Pour multiplier, il faut donc une addition, puis un décalage de virgule.

   c. On calcule la différence :

      $$\begin{align*} N(a)-N(b) &= 10^7\left(\ln(b)-\ln(a)\right) \\ &= -10^7\ln\left(\dfrac{a}{b}\right) \end{align*}$$

      De même, $N(c)-N(d)=-10^7\ln\left(\dfrac{c}{d}\right)$. Les deux différences sont donc égales si et seulement si $\ln\left(\dfrac{a}{b}\right)=\ln\left(\dfrac{c}{d}\right)$. Comme $\ln$ est strictement croissante, cela équivaut à $\dfrac{a}{b}=\dfrac{c}{d}$. **L'équivalence est démontrée** : une proportion entre des nombres devient une égalité entre des différences.

   d. La dérivée seconde de $\ln$ est $x\mapsto-\dfrac{1}{x^2}$, strictement négative : $\ln$ est concave sur $]0\,;+\infty[$. Sa courbe est donc au-dessous de ses tangentes. Au point d'abscisse ~1~, la tangente a pour pente ~1~ et passe par $(1\,;0)$ : son équation est ~y=x-1~. Donc **$\ln(X)\leqslant X-1$ pour tout ~X>0~**.

      Prenons $X=\dfrac{9\,999\,999}{10^7}$. Alors $\ln(X)=-\dfrac{N(9\,999\,999)}{10^7}$ et $X-1=-\dfrac{1}{10^7}$. L'inégalité s'écrit :

      $$-\dfrac{N(9\,999\,999)}{10^7}\leqslant-\dfrac{1}{10^7}$$

      On multiplie par $-10^7$, qui est négatif : **$N(9\,999\,999)\geqslant1$**.

      Prenons $X=\dfrac{10^7}{9\,999\,999}$. Alors $\ln(X)=\dfrac{N(9\,999\,999)}{10^7}$ et $X-1=\dfrac{1}{9\,999\,999}$. On multiplie par $10^7$ : **$N(9\,999\,999)\leqslant\dfrac{10^7}{9\,999\,999}$**.

      Ce majorant vaut environ $1.0000001$ : l'encadrement est très précis. **C'est par cet encadrement que Neper commence sa table.**

5.
   a. On décompose : $84=2^2\times3\times7$. Donc :

      $$\begin{align*} \ln(84) &= 2\ln(2)+\ln(3)+\ln(7) \\ &\approx 1.38630+1.09861+1.94591 \end{align*}$$

      On obtient **$\ln(84)\approx4.43082$**.

      Tout entier supérieur ou égal à ~2~ est premier ou produit de nombres premiers. **Son logarithme est donc une somme de logarithmes de nombres premiers** : il suffit de connaître ceux-ci. Pour ~1~, on sait que $\ln(1)=0$.

   b. On a $\left(\sqrt{2}\right)^2=2$, donc $2\ln(\sqrt{2})=\ln(2)$. Ainsi **$\ln(\sqrt{2})=\dfrac{\ln(2)}{2}\approx0.346575$**.

      Ce nombre est compris entre ~0.34359~ et ~0.35066~, donc $\ln(1.41)<\ln(\sqrt{2})<\ln(1.42)$. Comme $\ln$ est strictement croissante, **$1.41<\sqrt{2}<1.42$**.

   c. La corde joint les points $(1.41\,;0.34359)$ et $(1.42\,;0.35066)$. Quand l'abscisse augmente de ~0.01~, l'ordonnée augmente de $0.35066-0.34359=0.00707$. Pour atteindre l'ordonnée ~0.346575~, elle doit augmenter de $0.346575-0.34359=0.002985$. Par proportionnalité, l'abscisse est :

      $$1.41+0.01\times\dfrac{0.002985}{0.00707}\approx1.4142$$

      **On obtient $\sqrt{2}\approx1.4142$.** Pour extraire une racine carrée, on a divisé un logarithme par ~2~ : **la table remplace une racine carrée par une division par ~2~**.

6.
   a. On choisit ~x=1~ et ~y=1~ : ~f(1)=f(1)+f(1)~. Donc **~f(1)=0~**.
   b. Le nombre ~y~ est fixé. La dérivée de $x\mapsto f(xy)$ est $x\mapsto y\,f'(xy)$ : la variable ~x~ est multipliée par la constante ~y~. Mais ~f(xy)=f(x)+f(y)~, où ~f(y)~ est une constante : la dérivée est aussi $x\mapsto f'(x)$. Donc **$y\,f'(xy)=f'(x)$ pour tout ~x>0~**.

      Pour ~x=1~, on obtient $y\,f'(y)=f'(1)=k$. Comme ~y>0~, on peut diviser : **$f'(y)=\dfrac{k}{y}$**. C'est vrai pour tout ~y>0~.

   c. Pour ~x>0~ :

      $$g'(x)=f'(x)-\dfrac{k}{x}=\dfrac{k}{x}-\dfrac{k}{x}=0$$

      La dérivée de ~g~ est nulle sur l'intervalle $]0\,;+\infty[$ : **~g~ est constante**. Or $g(1)=f(1)-k\ln(1)=0$. Donc ~g(x)=0~ pour tout ~x>0~, c'est-à-dire **$f(x)=k\ln(x)$**.

      Réciproquement, soit ~k~ un réel. La fonction $x\mapsto k\ln(x)$ est dérivable sur $]0\,;+\infty[$ et $k\ln(xy)=k\ln(x)+k\ln(y)$ : elle convient.

      **Les fonctions cherchées sont les fonctions $x\mapsto k\ln(x)$, avec ~k~ réel. À un facteur près, il n'y a donc qu'un seul logarithme.**
