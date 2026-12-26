L'idée est de faire apparaitre une différence de deux carrés, qui se factorise, là où on ne voyait qu'une somme.

1.
   a. On calcule :

      | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
      | --- | --- | --- | --- | --- | --- |
      | $n^4+4$ | $5$ | $20$ | $85$ | $260$ | $629$ |

      ~5~ est premier. ~20~ et ~260~ sont pairs et plus grands que ~2~, donc ils ne sont pas premiers. ~85=5*17~ et ~629=17*37~ ne sont pas premiers non plus. Seul ~5~ est premier.

   b. On conjecture que ~n^4+4~ n'est jamais premier quand $n\geqslant2$.

2.
   a. On développe : ~(n^2+2)^2=n^4+4n^2+4~. Il y a ~4n^2~ de trop. On le retranche :

      $$\begin{align*} n^4+4 &= n^4+4n^2+4-4n^2 \\ &= (n^2+2)^2-(2n)^2 \end{align*}$$

   b. C'est une différence de deux carrés, de la forme $x^2-y^2=(x-y)(x+y)$ :

      $$n^4+4=(n^2-2n+2)(n^2+2n+2)$$

   c. Pour ~n=3~, les facteurs sont ~9-6+2=5~ et ~9+6+2=17~. On retrouve ~5*17=85~.

3.
   a. On développe : ~(n+1)^2+1=n^2+2n+1+1=n^2+2n+2~. De même, ~(n-1)^2+1=n^2-2n+1+1=n^2-2n+2~.
   b. Comme $n\geqslant2$, on a $n-1\geqslant1$, donc $(n-1)^2+1\geqslant2$. De même, $(n+1)^2+1\geqslant2$. Le nombre ~n^4+4~ est donc le produit de deux entiers plus grands que ~1~. **Il n'est pas premier.**

      Pour ~n=1~, le premier facteur vaut ~1~ : on obtient ~5=1*5~, et le raisonnement ne marche plus.

   c. $10\,004=10^4+4$. Pour ~n=10~, les facteurs sont ~100+20+2=122~ et ~100-20+2=82~. Donc $10\,004=122\times82$.

4.
   a. On développe le membre de droite :

      $$\begin{align*} &(a^2+2b^2)^2-(2ab)^2 \\ &= a^4+4a^2b^2+4b^4-4a^2b^2 \\ &= a^4+4b^4 \end{align*}$$

   b. C'est encore une différence de deux carrés :

      $$\begin{align*} a^4+4b^4 &= (a^2-2ab+2b^2) \\ &\ \ \ \times(a^2+2ab+2b^2) \end{align*}$$

   c. On écrit ~64=4*16=4*2^4~. Avec ~a=n~ et ~b=2~ :

      $$n^4+64=(n^2-4n+8)(n^2+4n+8)$$

5.
   a. On a ~4^7=4*4^6~, et $4^6=(2^2)^6=2^{12}=(2^3)^4=8^4$. Donc ~4^7=4*8^4~.

      On utilise la question 4) avec ~a=7~ et ~b=8~.

      - Premier facteur : ~49-112+128=65~.
      - Second facteur : ~49+112+128=289~.

      Donc $7^4+4^7=65\times289=18\,785$, qui n'est pas premier.

   b. Comme ~545=4*136+1~, on a $4^{545}=4\times4^{4\times136}=4\times(4^{136})^4$. On utilise la question 4) avec ~a=545~ et $b=4^{136}$. Le nombre est le produit de deux entiers.

      Le plus petit facteur est ~a^2-2ab+2b^2=(a-b)^2+b^2~. Il est supérieur ou égal à ~b^2~, donc plus grand que ~1~. L'autre facteur, ~a^2+2ab+2b^2~, est encore plus grand. **Le nombre n'est donc pas premier.** Une calculatrice de poche ne peut même pas l'afficher.

   c. On distingue deux cas.

      - Si ~n~ est pair, $n^4$ et $4^n$ sont pairs. Leur somme est paire et plus grande que ~2~ : elle n'est pas un nombre premier.
      - Si ~n~ est impair, on écrit ~n=2p+1~. Comme $n\geqslant2$, on a $p\geqslant1$. De plus, $4^n=4\times4^{2p}=4\times(2^p)^4$, car $4^{2p}=2^{4p}$. On utilise la question 4) avec ~a=n~ et $b=2^p$. Comme dans la question 5) b), les deux facteurs sont supérieurs ou égaux à ~b^2~, et $b\geqslant2$ : ils sont plus grands que ~1~. Le nombre n'est pas premier.

      Dans les deux cas, $n^4+4^n$ n'est pas premier.

6.
   a. On développe : ~(n^2+1)^2-n^2=n^4+2n^2+1-n^2=n^4+n^2+1~. C'est une différence de deux carrés, donc :

      $$n^4+n^2+1=(n^2-n+1)(n^2+n+1)$$

   b. $10\,101=10^4+10^2+1$. Pour ~n=10~, les facteurs sont ~100-10+1=91~ et ~100+10+1=111~. Donc $10\,101=91\times111$.
