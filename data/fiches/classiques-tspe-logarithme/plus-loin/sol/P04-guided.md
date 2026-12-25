Le logarithme transforme le produit des probabilités en somme : c'est ce qu'il faut pour que des informations indépendantes s'ajoutent. L'entropie est la moyenne de ces informations.

1.
   a. Pièce : $-\log_2\left(\dfrac{1}{2}\right)=1$, donc **~1~ bit**. Carte : $-\log_2\left(\dfrac{1}{32}\right)=\log_2(2^5)=5$, donc **~5~ bits**. Évènement certain : $-\log_2(1)=0$, donc **~0~ bit** : il n'apprend rien.

   b. Les évènements sont indépendants, donc $P(A\cap B)=pq$. Le logarithme d'un produit est la somme des logarithmes :

      $$\begin{align*} I(pq) &= -\log_2(pq) \\ &= -\log_2(p)-\log_2(q) \\ &= I(p)+I(q) \end{align*}$$

   c. « La carte est un cœur » a la probabilité $\dfrac{8}{32}=\dfrac{1}{4}$ et apporte ~2~ bits. « La carte est un roi » a la probabilité $\dfrac{4}{32}=\dfrac{1}{8}$ et apporte ~3~ bits. Le roi de cœur a la probabilité $\dfrac{1}{32}=\dfrac{1}{4}\times\dfrac{1}{8}$ : les deux évènements sont indépendants, et on retrouve **~2+3=5~ bits**.

2.
   a. On écrit $p\log_2(p)=\dfrac{p\ln(p)}{\ln(2)}$. Par croissance comparée, $p\ln(p)$ tend vers ~0~ quand ~p~ tend vers ~0~. De plus, ~1-p~ tend vers ~1~, donc $(1-p)\log_2(1-p)$ tend vers $1\times\log_2(1)=0$. Par somme :

      $$\lim\limits_{p \to 0} h(p)=0$$

      En remplaçant ~p~ par ~1-p~, les deux termes de ~h(p)~ s'échangent, donc ~h(1-p)=h(p)~. Quand ~p~ tend vers ~1~, ~1-p~ tend vers ~0~. Par composition, **~h(p)~ tend aussi vers ~0~ quand ~p~ tend vers ~1~**.

   b. On a $\ln(2)\times h(p)=-p\ln(p)-(1-p)\ln(1-p)$. On dérive chaque produit. La dérivée de $p\ln(p)$ est $\ln(p)+1$. Celle de $(1-p)\ln(1-p)$ est :

      $$\begin{align*} & -\ln(1-p)+(1-p)\times\dfrac{-1}{1-p} \\ &= -\ln(1-p)-1 \end{align*}$$

      Donc :

      $$\begin{align*} \ln(2)\times h'(p) &= -\ln(p)-1+\ln(1-p)+1 \\ &= \ln\left(\dfrac{1-p}{p}\right) \end{align*}$$

      On divise par $\ln(2)$ : **$h'(p)=\log_2\left(\dfrac{1-p}{p}\right)$**.

   c. $h'(p)>0$ équivaut à $\dfrac{1-p}{p}>1$, car $\log_2$ est strictement croissante et $\log_2(1)=0$. Comme ~p>0~, cela équivaut à ~1-p>p~, c'est-à-dire $p<\dfrac{1}{2}$. De même, $h'(p)<0$ équivaut à $p>\dfrac{1}{2}$.

      La fonction ~h~ est strictement croissante sur $\left]0\,;\dfrac{1}{2}\right]$, puis strictement décroissante sur $\left[\dfrac{1}{2}\,;1\right[$. Son maximum est :

      $$h\left(\dfrac{1}{2}\right)=\dfrac{1}{2}\times1+\dfrac{1}{2}\times1=1$$

      **L'entropie est maximale pour $p=\dfrac{1}{2}$, et vaut alors ~1~ bit.**

      ```courbe
      x: -0.1 ; 1.1
      y: -0.1 ; 1.2
      grille: 0.1 ; 0.2
      h(x) = -(x*ln(x)+(1-x)*ln(1-x))/ln(2) sur ]0 ; 1[   bleu   nom=h
      points: M(0.5 ; 1), T(0.1 ; 0.469)
      taille: moyenne
      description: Courbe de la fonction h entre 0 et 1. Elle part de 0, monte jusqu'au point M(0.5 ; 1), puis redescend vers 0. Elle est symétrique par rapport à la droite d'équation x = 0.5. Le point T a pour coordonnées environ (0.1 ; 0.469).
      ```

   d. $h(0.1)=-0.1\log_2(0.1)-0.9\log_2(0.9)$, donc **$h(0.1)\approx0.469$ bit** (point ~T~ de la courbe). Avec cette pièce, on s'attend à obtenir pile : le résultat surprend rarement, et chaque lancer apprend, en moyenne, moins de la moitié de ce qu'apprend le lancer d'une pièce équilibrée.

3.
   a. Pour ~x>0~, $f'(x)=\dfrac{1}{x}-1=\dfrac{1-x}{x}$, du signe de ~1-x~. La fonction ~f~ est croissante sur $]0\,;1]$, puis décroissante sur $[1\,;+\infty[$. Son maximum est $f(1)=\ln(1)-1+1=0$. Donc $f(x)\leqslant0$, c'est-à-dire **$\ln(x)\leqslant x-1$**.

   b. Le nombre $\dfrac{1}{np_1}$ est strictement positif, donc $\ln\left(\dfrac{1}{np_1}\right)\leqslant\dfrac{1}{np_1}-1$. On multiplie par $p_1$, qui est positif :

      $$p_1\ln\left(\dfrac{1}{np_1}\right)\leqslant\dfrac{1}{n}-p_1$$

      On divise par $\ln(2)$, qui est positif : **on obtient l'inégalité demandée**.

   c. On additionne les ~n~ inégalités. À droite, $\dfrac{1}{n}$ apparaît ~n~ fois et la somme des probabilités est ~1~ :

      $$\dfrac{1}{\ln(2)}\left(n\times\dfrac{1}{n}-1\right)=0$$

      **La somme de gauche est donc inférieure ou égale à ~0~.**

   d. Pour chaque probabilité $p_i$ :

      $$p_i\log_2\left(\dfrac{1}{np_i}\right)=-p_i\log_2(p_i)-p_i\log_2(n)$$

      On additionne. La somme des $-p_i\log_2(p_i)$ est ~H~. La somme des $p_i\log_2(n)$ est $\log_2(n)$, car la somme des probabilités est ~1~. On obtient $H-\log_2(n)$. D'après la question 3) c), $H-\log_2(n)\leqslant0$, donc **$H\leqslant\log_2(n)$**.

   e. Si chaque probabilité vaut $\dfrac{1}{n}$, chaque information vaut $-\log_2\left(\dfrac{1}{n}\right)=\log_2(n)$, et leur moyenne aussi : **$H=\log_2(n)$**. La borne est atteinte : l'entropie est la plus grande possible quand toutes les valeurs ont la même probabilité, c'est-à-dire quand le résultat est le plus difficile à prévoir.

4.
   a. On découpe le message : 0, puis 10, puis 0, puis 110, puis 111. **On lit A B A C D.**

   b. Longueur moyenne :

      $$\dfrac{1}{2}\times1+\dfrac{1}{4}\times2+\dfrac{1}{8}\times3+\dfrac{1}{8}\times3=1.75$$

      Les mots comptent **~1.75~ chiffre en moyenne**. Avec des mots de même longueur, un seul chiffre ne donne que deux mots, 0 et 1, alors qu'il en faut quatre. Deux chiffres suffisent : 00, 01, 10 et 11. **La plus petite longueur possible est ~2~.**

   c. Les informations des quatre symboles sont ~1~, ~2~, ~3~ et ~3~ bits : exactement les longueurs des mots. L'entropie est donc la même moyenne : **~H=1.75~ bit**.

      La longueur moyenne est égale à l'entropie. D'après le résultat admis, aucun code de ce type ne fait mieux : **le code du tableau est le meilleur possible**. Il attribue les mots les plus courts aux symboles les plus fréquents.

5.
   a. Chaque question a ~2~ réponses possibles, donc ~k~ questions donnent **$2^k$ suites de réponses**. Si deux personnages donnent la même suite de réponses, on ne peut pas les distinguer. Avec ~20~ questions, on distingue donc au plus **$2^{20}=1048576$ personnages**.

   b. Il faut au moins autant de suites de réponses que de personnages : $2^k\geqslant10^6$. La fonction $\log_2$ est croissante, donc $k\geqslant\log_2(10^6)$. Or $\log_2(10^6)=\dfrac{6\ln(10)}{\ln(2)}\approx19.93$. **Il faut au moins ~20~ questions.**

   c. Une réponse n'a que deux valeurs, donc son entropie est au plus ~1~ : **une réponse apporte en moyenne au plus ~1~ bit**. Ce maximum est atteint quand « oui » et « non » ont la même probabilité : **une bonne question sépare les personnages restants en deux moitiés**. Avec des questions de ce type, ~20~ suffisent pour un million de personnages, car $10^6\leqslant2^{20}$.

6.
   a. Il y a trois résultats : la balance penche à gauche, elle penche à droite, ou elle reste en équilibre. D'après la question 3) avec ~n=3~, **une pesée apporte en moyenne au plus $\log_2(3)\approx1.585$ bit**.

   b. Les ~9~ numéros sont équiprobables. D'après la question 3) e), l'entropie est :

      $$\log_2(9)=\log_2(3^2)=2\log_2(3)\approx3.170$$

      **C'est le double de l'information maximale d'une pesée.**

   c. Une pesée a trois résultats, elle distingue au plus trois cas. Or il y en a ~9~ : **il faut au moins deux pesées**.

      Deux pesées suffisent. À chacune, les trois résultats doivent être équiprobables, pour apporter le plus d'information possible :

      - **première pesée** : on place ~3~ pièces contre ~3~ autres. Si la balance penche, la pièce lourde est parmi les ~3~ du côté le plus bas. En cas d'équilibre, elle est parmi les ~3~ pièces laissées de côté ;
      - **deuxième pesée** : on prend ces ~3~ pièces et on en compare ~2~. Si la balance penche, la pièce lourde est du côté le plus bas. En cas d'équilibre, c'est la troisième.
