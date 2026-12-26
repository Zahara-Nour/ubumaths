On remplace l'inconnue ~y~ par l'inconnue ~C~. L'équation sur ~C~ ne contient plus que $C'$ : il suffit de trouver des primitives.

1.
   a. La fonction ~C~ est le produit de ~y~ et de $x\mapsto e^{-ax}$, toutes deux dérivables sur ~I~ : elle est **dérivable sur ~I~**. De plus, pour tout ~x~ de ~I~ :

      $$\begin{align*} C(x)e^{ax} &= y(x)e^{-ax}e^{ax} \\ &= y(x)e^0 \\ &= y(x) \end{align*}$$

   b. On dérive le produit $y(x)=C(x)e^{ax}$ :

      $$\begin{align*} y'(x) &= C'(x)e^{ax}+C(x)\times ae^{ax} \\ &= C'(x)e^{ax}+ay(x) \end{align*}$$

      Donc **$y'(x)-ay(x)=C'(x)e^{ax}$**.

   c. La fonction ~y~ est solution si, et seulement si, $y'(x)-ay(x)=f(x)$ pour tout ~x~ de ~I~, c'est-à-dire, d'après la question b) :

      $$C'(x)e^{ax}=f(x)$$

      Comme $e^{-ax}$ n'est jamais nul, on obtient une égalité équivalente en multipliant par $e^{-ax}$ : **$C'(x)=f(x)e^{-ax}$**.

2.
   a. Ici ~a=2~ et $f(x)=e^{3x}$, donc :

      $$C'(x)=e^{3x}e^{-2x}=e^x$$

      Les primitives de la fonction exponentielle sur $\mathbb{R}$ sont les fonctions $C(x)=e^x+K$, où ~K~ est un réel. On revient à ~y~ :

      $$y(x)=(e^x+K)e^{2x}=e^{3x}+Ke^{2x}$$

      **Les solutions sont les fonctions $x\mapsto e^{3x}+Ke^{2x}$, où ~K~ est un réel.**

   b. Soit $g(x)=\lambda e^{2x}$. Alors $g'(x)=2\lambda e^{2x}=2g(x)$, donc $g'(x)-2g(x)=0$. Pour être solution, il faudrait que cette différence soit égale à $e^{2x}$, qui n'est jamais nul. **Aucune fonction de cette forme n'est solution.**

   c. Ici ~a=2~ et $f(x)=e^{2x}$, donc :

      $$C'(x)=e^{2x}e^{-2x}=1$$

      Les fonctions possibles sont $C(x)=x+K$, où ~K~ est un réel. **Les solutions sont les fonctions $x\mapsto(x+K)e^{2x}$, où ~K~ est un réel.** La méthode a fait apparaître le facteur ~x~, que l'essai précédent ne contenait pas.

3.
   a. Ici ~a=-1~, donc $e^{-ax}=e^x$ et :

      $$C'(x)=\dfrac{1}{1+e^x}\times e^x=\dfrac{e^x}{1+e^x}$$

      Avec $u(x)=1+e^x$, on a $u'(x)=e^x$ et ~u(x)>0~ : on reconnaît la forme $\dfrac{u'}{u}$, dont une primitive est $\ln(u)$. Donc $C(x)=\ln(1+e^x)+K$, où ~K~ est un réel.

      **Les solutions sont les fonctions $x\mapsto e^{-x}\left(\ln(1+e^x)+K\right)$, où ~K~ est un réel.**

   b. Pour tout réel ~x~, on a $1+e^x=e^x(e^{-x}+1)$. Les deux facteurs sont strictement positifs, donc :

      $$\begin{align*} \ln(1+e^x) &= \ln(e^x)+\ln(1+e^{-x}) \\ &= x+\ln(1+e^{-x}) \end{align*}$$

   c. Le produit $e^{-x}\times\ln(1+e^x)$ est une forme indéterminée « $0\times\infty$ » en $+\infty$. On utilise la question b) :

      $$y(x)=\dfrac{x}{e^x}+e^{-x}\ln(1+e^{-x})+Ke^{-x}$$

      En $+\infty$ :

      - $\dfrac{e^x}{x}$ tend vers $+\infty$ par croissance comparée, donc son inverse $\dfrac{x}{e^x}$ tend vers ~0~ ;
      - $e^{-x}$ tend vers ~0~, donc $1+e^{-x}$ tend vers ~1~, et $\ln(1+e^{-x})$ tend vers $\ln(1)=0$, car la fonction $\ln$ est continue en ~1~ ; le deuxième terme tend vers ~0~ ;
      - $Ke^{-x}$ tend vers ~0~, quel que soit ~K~.

      **Toutes les solutions ont donc pour limite ~0~ en $+\infty$.**

4.
   a. Ici ~a=-2~ et $f(t)=6e^{-t}$. On écrit $q(t)=C(t)e^{-2t}$, et :

      $$C'(t)=6e^{-t}e^{2t}=6e^t$$

      Donc $C(t)=6e^t+K$, où ~K~ est un réel, et $q(t)=6e^{-t}+Ke^{-2t}$. La condition $q(0)=0$ donne ~6+K=0~, donc ~K=-6~ :

      $$\mathbf{q(t)=6(e^{-t}-e^{-2t})}$$

   b. Pour tout $t\geqslant0$ :

      $$\begin{align*} q'(t) &= 6(-e^{-t}+2e^{-2t}) \\ &= 6e^{-t}(2e^{-t}-1) \end{align*}$$

      Comme $6e^{-t}>0$, $q'(t)$ a le signe de $2e^{-t}-1$. Or $2e^{-t}-1>0$ équivaut à $e^{-t}>\dfrac{1}{2}$, puis à $-t>-\ln(2)$, donc à $t<\ln(2)$.

      La fonction ~q~ est **strictement croissante sur $[0\,;\ln(2)]$, puis strictement décroissante sur $[\ln(2)\,;+\infty[$**. La quantité est maximale à l'instant **$\ln(2)\approx0.69$ h**, soit environ ~42~ minutes. À cet instant, $e^{-t}=\dfrac{1}{2}$, donc $e^{-2t}=\left(e^{-t}\right)^2=\dfrac{1}{4}$ :

      $$q(\ln(2))=6\left(\dfrac{1}{2}-\dfrac{1}{4}\right)=1.5$$

      La quantité maximale est **~1.5~ mg**.

   c. Ici ~a=-1~. On écrit $q(t)=C(t)e^{-t}$, et :

      $$C'(t)=6e^{-t}e^t=6$$

      Donc $C(t)=6t+K$ et $q(t)=(6t+K)e^{-t}$. La condition $q(0)=0$ donne ~K=0~ :

      $$\mathbf{q(t)=6te^{-t}}$$

      Pour tout $t\geqslant0$ :

      $$q'(t)=6e^{-t}-6te^{-t}=6(1-t)e^{-t}$$

      Comme $6e^{-t}>0$, $q'(t)$ a le signe de ~1-t~. La fonction ~q~ est **strictement croissante sur $[0\,;1]$, puis strictement décroissante sur $[1\,;+\infty[$**. La quantité est maximale à l'instant **~1~ h** et vaut **$\dfrac{6}{e}\approx2.2$ mg**.

      **Comparaison.** Quand l'élimination est moins rapide, le maximum est plus élevé et il est atteint plus tard.

      ```courbe
      x: 0 ; 8
      y: 0 ; 2.5
      grille: 1 ; 0.5
      f(x) = 6*(exp(-x)-exp(-2*x))   bleu
      g(x) = 6*x*exp(-x)   orange
      points: A(0.6931 ; 1.5), B(1 ; 2.2073)
      axes: x = t (h) ; y = q (mg)
      taille: grande
      description: Deux courbes partent de l'origine, montent puis redescendent vers 0. La courbe bleue, celle de la première personne, a son maximum au point A, à 0.69 h, égal à 1.5 mg. La courbe orange, celle de la seconde personne, a son maximum au point B, à 1 h, égal à 2.2 mg environ.
      ```

      En bleu, la première personne ; en orange, la seconde.

5.
   a. Soit $g(x)=\dfrac{K}{x}$ pour ~x>0~. Alors :

      $$g'(x)=-\dfrac{K}{x^2}=-\dfrac{1}{x}\times\dfrac{K}{x}=-\dfrac{1}{x}\,g(x)$$

      **La fonction ~g~ est bien solution de $y'=-\dfrac{1}{x}\,y$.**

   b. La fonction $C(x)=x\,y(x)$ est dérivable sur $]0\,;+\infty[$, comme produit, et :

      $$C'(x)=y(x)+x\,y'(x)$$

      La fonction ~y~ est solution si, et seulement si, $y'(x)+\dfrac{1}{x}\,y(x)=4x^2$ pour tout ~x>0~. On multiplie par ~x~, qui n'est pas nul, et on obtient une égalité équivalente :

      $$x\,y'(x)+y(x)=4x^3$$

      c'est-à-dire **$C'(x)=4x^3$**. Les primitives sur $]0\,;+\infty[$ sont $C(x)=x^4+K$, où ~K~ est un réel. En divisant par ~x~, **les solutions sont les fonctions $x\mapsto x^3+\dfrac{K}{x}$, où ~K~ est un réel**.

   c. Quand ~x~ tend vers ~0~ par valeurs positives, $x^3$ tend vers ~0~.

      - Si ~K>0~, $\dfrac{K}{x}$ tend vers $+\infty$, donc la solution aussi.
      - Si ~K<0~, $\dfrac{K}{x}$ tend vers $-\infty$, donc la solution aussi.
      - Si ~K=0~, la solution est $x\mapsto x^3$, qui tend vers ~0~. **C'est la seule solution qui a une limite finie en ~0~.**
