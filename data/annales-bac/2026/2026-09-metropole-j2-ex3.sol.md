**Affirmation 1 : fausse.**

La fonction $f$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Pour tout réel $x$ :

$$\begin{array}{rcl}f'(x)&=&\mathrm{e}^{x}+(x-2)\,\mathrm{e}^{x}\\
&=&(x-1)\,\mathrm{e}^{x}\end{array}$$

On remplace dans le membre de gauche de $(E)$ :

$$\begin{array}{rcl}f'(x)-2f(x)&=&(x-1)\,\mathrm{e}^{x}-2(x-2)\,\mathrm{e}^{x}\\
&=&(-x+3)\,\mathrm{e}^{x}\end{array}$$

Pour $x=0$, on obtient $f'(0)-2f(0)=3$, alors que le membre de droite de $(E)$ vaut $-3$. La fonction $f$ n'est donc pas solution de $(E)$.

**Affirmation 2 : fausse.**

On pose $u(x)=2x+1$ et $v'(x)=\cos(x)$. Alors $u'(x)=2$ et $v(x)=\sin(x)$. Les deux fonctions $u$ et $v$ sont dérivables, de dérivées continues sur $[0\,;\,\pi]$. En intégrant par parties, l'intégrale de $f$ entre $0$ et $\pi$ est égale à :

$$\Big[(2x+1)\sin(x)\Big]_0^{\pi}\;-\;\displaystyle\int_0^{\pi}2\sin(x)\,\mathrm{d}x$$

Comme $\sin(\pi)=0$ et $\sin(0)=0$, le crochet est nul. Une primitive de $x\mapsto2\sin(x)$ est $x\mapsto-2\cos(x)$, donc :

$$\begin{array}{rcl}\displaystyle\int_0^{\pi}2\sin(x)\,\mathrm{d}x&=&-2\cos(\pi)+2\cos(0)\\
&=&2+2\\
&=&4\end{array}$$

L'intégrale de $f$ entre $0$ et $\pi$ vaut donc $-4$, et non $-4\pi$.

**Affirmation 3 : vraie.**

On vérifie d'abord que les deux logarithmes existent sur $]7\,;\,+\infty[$. Soit $x>7$.

- En développant, on vérifie que $2x^2-6x-56=2(x-7)(x+4)$. Les deux facteurs $x-7$ et $x+4$ sont strictement positifs, donc $2x^2-6x-56>0$.
- $4x-8>20$, donc $4x-8>0$.

La fonction $\ln$ est strictement croissante sur $]0\,;\,+\infty[$. L'inéquation équivaut donc à :

$$2x^2-6x-56\geqslant4x-8$$

c'est-à-dire, en regroupant les termes puis en divisant par $2$ :

$$x^2-5x-24\geqslant0$$

Le discriminant de ce trinôme est $\Delta=25+96=121$. Ses racines sont $\dfrac{5-11}{2}=-3$ et $\dfrac{5+11}{2}=8$. Comme son coefficient dominant est positif, le trinôme est positif ou nul à l'extérieur de ses racines, c'est-à-dire pour $x\leqslant-3$ ou $x\geqslant8$.

Comme $x>7$, on ne garde que $x\geqslant8$. L'ensemble des solutions est bien $[8\,;\,+\infty[$.

**Affirmation 4 : vraie.**

Soit $n$ un entier naturel. On calcule $v_{n+1}$ :

$$v_{n+1}=\dfrac{2}{u_{n+1}}=\dfrac{2(5u_n+3)}{3u_n}$$

On sépare en deux fractions :

$$v_{n+1}=\dfrac{10u_n}{3u_n}+\dfrac{6}{3u_n}=\dfrac{10}{3}+\dfrac{2}{u_n}$$

Donc $v_{n+1}=v_n+\tfrac{10}{3}$ pour tout entier naturel $n$. La suite $(v_n)$ est arithmétique, de raison $\tfrac{10}{3}$ et de premier terme $v_0=2$.

**Affirmation 5 : vraie.**

Soit $X$ la variable aléatoire égale au nombre d'apparitions du $6$. Les $3\,600$ lancers sont indépendants et chacun donne $6$ avec la probabilité $\tfrac{1}{6}$. Donc $X$ suit la loi binomiale de paramètres $n=3\,600$ et $p=\tfrac{1}{6}$. On en déduit :

$$E(X)=np=3\,600\times\dfrac{1}{6}=600$$

et

$$V(X)=np(1-p)=600\times\dfrac{5}{6}=500$$

Dire que $450<X<750$ revient à dire que $\left|X-600\right|<150$. L'évènement contraire est $\left|X-600\right|\geqslant150$. D'après l'inégalité de Bienaymé-Tchebychev :

$$P\left(\left|X-600\right|\geqslant150\right)\leqslant\dfrac{500}{150^2}$$

Or $\dfrac{500}{150^2}=\dfrac{1}{45}$. Par passage au contraire :

$$P(450<X<750)\geqslant1-\dfrac{1}{45}$$

Comme $1-\dfrac{1}{45}=\dfrac{44}{45}\approx0{,}978$, cette probabilité est bien minorée par $0{,}97$.
