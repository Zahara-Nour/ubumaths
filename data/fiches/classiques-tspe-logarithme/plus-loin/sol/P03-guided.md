On passe au logarithme pour transformer le produit ~n!~ en somme, on montre que le reste ~d_n~ a une limite, puis on revient à ~n!~ avec l'exponentielle.

1.
   a. Pour ~n=1~ : $d_1=\ln(1)-\dfrac{3}{2}\ln(1)+1$. Comme $\ln(1)=0$, **~d_1=1~**.

      Pour ~n=2~ : $d_2=\ln(2)-\dfrac{5}{2}\ln(2)+2$, donc **$d_2=2-\dfrac{3}{2}\ln(2)$**, environ ~0.960~.

   b. On a $(n+1)!=n!\times(n+1)$, et le logarithme d'un produit est la somme des logarithmes : **$\ln((n+1)!)=\ln(n!)+\ln(n+1)$**.

      On écrit la définition de ~d_n~ avec ~n+1~ à la place de ~n~. Comme $(n+1)+\dfrac{1}{2}=n+\dfrac{3}{2}$, on a :

      $$\begin{align*} d_{n+1} &= \ln((n+1)!)-\left(n+\dfrac{3}{2}\right)\ln(n+1) \\ & +n+1 \end{align*}$$

      On remplace $\ln((n+1)!)$ par $\ln(n!)+\ln(n+1)$. Le nombre $\ln(n+1)$ est alors multiplié par $1-\left(n+\dfrac{3}{2}\right)=-\left(n+\dfrac{1}{2}\right)$ :

      $$d_{n+1}=\ln(n!)-\left(n+\dfrac{1}{2}\right)\ln(n+1)+n+1$$

   c. On soustrait. Les termes $\ln(n!)$ et ~n~ s'éliminent :

      $$\begin{align*} & d_n-d_{n+1} \\ &= \left(n+\dfrac{1}{2}\right)(\ln(n+1)-\ln(n))-1 \\ &= \left(n+\dfrac{1}{2}\right)\ln\left(\dfrac{n+1}{n}\right)-1 \\ &= \left(n+\dfrac{1}{2}\right)\ln\left(1+\dfrac{1}{n}\right)-1 \end{align*}$$

2.
   a. $g(0)=\ln(1)-0=0$. La dérivée de $\dfrac{2x}{2+x}$ est :

      $$\dfrac{2(2+x)-2x\times1}{(2+x)^2}=\dfrac{4}{(2+x)^2}$$

      Donc :

      $$\begin{align*} g'(x) &= \dfrac{1}{1+x}-\dfrac{4}{(2+x)^2} \\ &= \dfrac{(2+x)^2-4(1+x)}{(1+x)(2+x)^2} \\ &= \dfrac{4+4x+x^2-4-4x}{(1+x)(2+x)^2} \\ &= \dfrac{x^2}{(1+x)(2+x)^2} \end{align*}$$

   b. Pour $x\geqslant0$, le numérateur est positif ou nul et le dénominateur est strictement positif : $g'(x)\geqslant0$.

      De plus, $1+x\geqslant1$ et $2+x\geqslant2$, donc $(1+x)(2+x)^2\geqslant4$. En divisant ~x^2~ par un nombre supérieur ou égal à ~4~, on obtient au plus $\dfrac{x^2}{4}$. **Donc $0\leqslant g'(x)\leqslant\dfrac{x^2}{4}$.**

   c. Comme $g'(x)\geqslant0$, ~g~ est croissante sur $[0\,;+\infty[$. Donc, pour $x\geqslant0$, $g(x)\geqslant g(0)$, c'est-à-dire **$g(x)\geqslant0$**.

   d. La dérivée de $\dfrac{x^3}{12}$ est $\dfrac{3x^2}{12}=\dfrac{x^2}{4}$. Donc :

      $$k'(x)=\dfrac{x^2}{4}-g'(x)$$

      D'après la question 2) b), $k'(x)\geqslant0$ : ~k~ est croissante sur $[0\,;+\infty[$. Comme ~k(0)=0~, on a $k(x)\geqslant0$, c'est-à-dire $g(x)\leqslant\dfrac{x^3}{12}$. Avec la question 2) c), **$0\leqslant g(x)\leqslant\dfrac{x^3}{12}$**.

3.
   a. Comme $n=\dfrac{1}{x}$ :

      $$n+\dfrac{1}{2}=\dfrac{1}{x}+\dfrac{1}{2}=\dfrac{2+x}{2x}$$

      Par définition de ~g~, on a $\ln(1+x)=g(x)+\dfrac{2x}{2+x}$. La question 1) c) donne :

      $$\begin{align*} d_n-d_{n+1} &= \dfrac{2+x}{2x}\times\ln(1+x)-1 \\ &= \dfrac{2+x}{2x}\times g(x)+1-1 \\ &= \dfrac{2+x}{2x}\times g(x) \end{align*}$$

   b. On multiplie $0\leqslant g(x)\leqslant\dfrac{x^3}{12}$ par $\dfrac{2+x}{2x}$, qui est positif :

      $$0\leqslant d_n-d_{n+1}\leqslant\dfrac{2+x}{2x}\times\dfrac{x^3}{12}$$

      Le membre de droite est égal à $\dfrac{(2+x)x^2}{24}$. Comme $x\leqslant1$, on a $2+x\leqslant3$, donc il est inférieur ou égal à $\dfrac{3x^2}{24}=\dfrac{x^2}{8}$. Comme $x=\dfrac{1}{n}$, **$0\leqslant d_n-d_{n+1}\leqslant\dfrac{1}{8n^2}$**.

   c. Comme $n\geqslant1$, on a $n+1\leqslant n+n=2n$. On multiplie par ~4n~, qui est positif : $4n(n+1)\leqslant8n^2$. La fonction inverse est décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{8n^2}\leqslant\dfrac{1}{4n(n+1)}$.

      De plus :

      $$\dfrac{1}{n}-\dfrac{1}{n+1}=\dfrac{(n+1)-n}{n(n+1)}=\dfrac{1}{n(n+1)}$$

      En divisant par ~4~, $\dfrac{1}{4n(n+1)}=\dfrac{1}{4n}-\dfrac{1}{4(n+1)}$. Avec la question 3) b) :

      $$0\leqslant d_n-d_{n+1}\leqslant\dfrac{1}{4n}-\dfrac{1}{4(n+1)}$$

4.
   a. L'inégalité de gauche donne $d_n\geqslant d_{n+1}$ : **la suite ~(d_n)~ est décroissante**.

      L'inégalité de droite s'écrit aussi, en regroupant les termes de rang ~n~ d'un côté :

      $$d_n-\dfrac{1}{4n}\leqslant d_{n+1}-\dfrac{1}{4(n+1)}$$

      C'est $c_n\leqslant c_{n+1}$ : **la suite ~(c_n)~ est croissante**.

   b. $c_1=1-\dfrac{1}{4}=\dfrac{3}{4}$. La suite ~(c_n)~ est croissante, donc $c_n\geqslant\dfrac{3}{4}$. Or $d_n=c_n+\dfrac{1}{4n}\geqslant c_n$, donc **$d_n\geqslant\dfrac{3}{4}$**.

      La suite ~(d_n)~ est décroissante et minorée par $\dfrac{3}{4}$ : **elle converge**.

   c. Comme $\dfrac{1}{4n}$ tend vers ~0~, **la suite ~(c_n)~ converge aussi vers $\delta$**. Elle est croissante, donc $c_n\leqslant\delta$. La suite ~(d_n)~ est décroissante, donc $d_n\geqslant\delta$. Ainsi, **$d_n-\dfrac{1}{4n}\leqslant\delta\leqslant d_n$**.

   d. Pour ~n=10~ :

      $$d_{10}=\ln(3628800)-10.5\ln(10)+10$$

      Donc $d_{10}\approx0.9273$, et $d_{10}-\dfrac{1}{40}\approx0.9023$. Ainsi, **$0.902\leqslant\delta\leqslant0.928$**.

5.
   a. On calcule le logarithme du dénominateur :

      $$\begin{align*} & \ln\left(\sqrt{n}\left(\dfrac{n}{e}\right)^n\right) \\ &= \dfrac{1}{2}\ln(n)+n(\ln(n)-1) \\ &= \left(n+\dfrac{1}{2}\right)\ln(n)-n \end{align*}$$

      Le logarithme du quotient est donc $\ln(n!)-\left(n+\dfrac{1}{2}\right)\ln(n)+n$ : **c'est bien ~d_n~**.

   b. Le quotient est égal à $e^{d_n}$. La suite ~(d_n)~ tend vers $\delta$ et la fonction exponentielle est continue, donc **ce quotient tend vers $e^{\delta}=K$**.

      La fonction exponentielle est croissante, donc $e^{0.902}\leqslant K\leqslant e^{0.928}$. Or $e^{0.902}\approx2.465$ et $e^{0.928}\approx2.529$, donc **$2.46\leqslant K\leqslant2.53$**.

   c. $\sqrt{2\pi}\approx2.507$ est bien entre ~2.46~ et ~2.53~. Comme $\sqrt{2\pi n}=K\sqrt{n}$ :

      $$\dfrac{n!}{S_n}=\dfrac{1}{K}\times\dfrac{n!}{\sqrt{n}\left(\dfrac{n}{e}\right)^n}$$

      Le second facteur tend vers ~K~, donc **$\dfrac{n!}{S_n}$ tend vers $\dfrac{K}{K}=1$**.

   d. D'après les questions 5) b) et 5) c), $\dfrac{n!}{S_n}=\dfrac{e^{d_n}}{e^{\delta}}=e^{d_n-\delta}$. La question 4) c) donne $\delta\leqslant d_n\leqslant\delta+\dfrac{1}{4n}$, donc $0\leqslant d_n-\delta\leqslant\dfrac{1}{4n}$. La fonction exponentielle est croissante :

      $$1\leqslant\dfrac{n!}{S_n}\leqslant e^{\frac{1}{4n}}$$

      Pour ~n=100~, $e^{\frac{1}{400}}\approx1.0025$. **L'erreur est inférieure à ~0.26~ %** de $S_{100}$, alors que ~100!~ dépasse $10^{157}$.

6.
   a. On utilise les propriétés du logarithme décimal, avec $\log(1000)=3$ :

      $$\begin{align*} & \log(S_{1000}) \\ &= \log\left(\sqrt{2000\pi}\right)+1000\log\left(\dfrac{1000}{e}\right) \\ &= \dfrac{1}{2}\log(2000\pi)+1000(3-\log(e)) \end{align*}$$

      La calculatrice donne **$\log(S_{1000})\approx2567.60$**.

   b. D'après la question 5) d), pour ~n=1000~ :

      $$0\leqslant\ln\left(\dfrac{1000!}{S_{1000}}\right)\leqslant\dfrac{1}{4000}$$

      On divise par $\ln(10)$, qui est positif :

      $$0\leqslant\log(1000!)-\log(S_{1000})\leqslant\dfrac{1}{4000\ln(10)}$$

      Ce majorant est inférieur à ~0.001~. Donc $2567\leqslant\log(1000!)<2568$ : **~1000!~ a ~2568~ chiffres**.

   c. Python affiche `2568` : **la formule de Stirling donne le bon nombre de chiffres**, sans calculer ~1000!~.
