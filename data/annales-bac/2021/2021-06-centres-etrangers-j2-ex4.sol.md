**Partie A**

1. On commence toujours par analyser le mélange : cela fait une analyse.
   - Si le test du mélange est négatif, on s'arrête là : $X_n=1$.
   - S'il est positif, on analyse en plus le sang de chacune des $n$ personnes : $X_n=n+1$.

   La variable aléatoire $X_n$ prend donc les valeurs $1$ et $n+1$.
2. L'évènement $X_n=1$ se réalise lorsque le test du mélange est négatif, c'est-à-dire lorsqu'aucune des $n$ personnes n'est malade.

   *Remarque :* le sujet ne le dit pas, mais on suppose ici que le test ne se trompe jamais. Le mélange est positif dès qu'une personne est malade, et négatif sinon.

   Chaque personne est saine avec la probabilité $1-0{,}05=0{,}95$. Le choix des $n$ personnes est assimilé à un tirage avec remise, donc ces $n$ épreuves sont indépendantes et les probabilités se multiplient :

   $$P(X_n=1)=0{,}95^n.$$

   La somme des probabilités de la loi vaut $1$, donc $P(X_n=n+1)=1-0{,}95^n$. D'où le tableau :

   | $x_i$ | $1$ | $n+1$ |
   | --- | --- | --- |
   | $P(X_n=x_i)$ | $0{,}95^n$ | $1-0{,}95^n$ |
3. L'espérance de $X_n$ représente le nombre moyen d'analyses effectuées par échantillon, si on applique cette méthode à un très grand nombre d'échantillons de $n$ personnes.

   On la calcule avec le tableau :

   $$\begin{array}{l}E(X_n)\\
   =1\times0{,}95^n+(n+1)\left(1-0{,}95^n\right)\\
   =0{,}95^n+n+1-(n+1)\times0{,}95^n\\
   =n+1-n\times0{,}95^n.\end{array}$$

**Partie B**

1. La fonction $f$ est dérivable sur $[20\,;\,+\infty[$ comme somme de fonctions dérivables. Pour tout $x\geqslant20$ :

   $$f'(x)=\dfrac{1}{x}+\ln(0{,}95)$$

   Comme $x\geqslant20$, on a $\dfrac{1}{x}\leqslant\dfrac{1}{20}$, c'est-à-dire $\tfrac{1}{x}\leqslant0{,}05$. De plus, $\ln(0{,}95)\approx-0{,}0513$, donc $\ln(0{,}95)<-0{,}051$. Ainsi :

   $$f'(x)<0{,}05-0{,}051<0$$

   La fonction $f$ est donc strictement décroissante sur $[20\,;\,+\infty[$.
2. Pour tout $x\geqslant20$, on met $x$ en facteur :

   $$f(x)=x\left(\dfrac{\ln x}{x}+\ln(0{,}95)\right)$$

   Comme $\lim\limits_{x\to+\infty}\dfrac{\ln x}{x}=0$, la parenthèse tend vers $\ln(0{,}95)$, qui est strictement négatif. De plus, $\lim\limits_{x\to+\infty}x=+\infty$. Par produit :

   $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
3. La fonction $f$ est continue, car dérivable, et strictement décroissante sur $[20\,;\,+\infty[$. De plus, $f(20)=\ln(20)+20\ln(0{,}95)\approx1{,}97$, qui est positif, et $\lim\limits_{x\to+\infty}f(x)=-\infty$.

   Le nombre $0$ est donc compris entre $f(20)$ et la limite de $f$ en $+\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution $\alpha$ sur $[20\,;\,+\infty[$.

   À la calculatrice, $f(87)\approx0{,}003$ et $f(87{,}1)\approx-0{,}0006$. Comme $f(87)>0>f(87{,}1)$ :

   $$87<\alpha<87{,}1.$$
4. La fonction $f$ est strictement décroissante sur $[20\,;\,+\infty[$ et s'annule en $\alpha$. Donc :
   - $f(x)>0$ si $20\leqslant x<\alpha$ ;
   - $f(\alpha)=0$ ;
   - $f(x)<0$ si $x>\alpha$.

**Partie C**

On cherche les entiers $n\geqslant20$ tels que $E(X_n)<n$. D'après la partie A :

$$\begin{array}{rcl}E(X_n)<n&\iff&n+1-n\times0{,}95^n<n\\
&\iff&1<n\times0{,}95^n\end{array}$$

Les deux membres sont strictement positifs et la fonction $\ln$ est strictement croissante. L'inégalité équivaut donc à $\ln(1)<\ln\left(n\times0{,}95^n\right)$. Or :

$$\begin{array}{rcl}\ln\left(n\times0{,}95^n\right)&=&\ln(n)+\ln\left(0{,}95^n\right)\\
&=&\ln(n)+n\ln(0{,}95)\\
&=&f(n)\end{array}$$

Comme $\ln(1)=0$, on obtient : $E(X_n)<n$ équivaut à $f(n)>0$, c'est-à-dire à $n<\alpha$ d'après la partie B.

Or $87<\alpha<87{,}1$. Les entiers $n\geqslant20$ qui conviennent sont donc ceux de $20$ à $87$. La première méthode diminue bien, en moyenne, le nombre d'analyses pour des échantillons comportant 87 personnes au maximum.
