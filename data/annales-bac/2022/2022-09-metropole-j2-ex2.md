*Cet exercice est un questionnaire à choix multiples. Pour chacune des questions suivantes, une seule des quatre réponses proposées est exacte.*

*Une réponse fausse, une réponse multiple ou l'absence de réponse à une question ne rapporte ni n'enlève de point.*

*Pour répondre, indiquer sur la copie le numéro de la question et la lettre de la réponse choisie. Aucune justification n'est demandée.*

1. On considère les suites $(a_n)$ et $(b_n)$ définies par $a_0=1$ et, pour tout entier naturel $n,$ $a_{n+1}=0{,}5\,a_n+1$ et $b_n=a_n-2.$

   On peut affirmer que :
   1. $(a_n)$ est arithmétique
   2. $(b_n)$ est géométrique
   3. $(a_n)$ est géométrique
   4. $(b_n)$ est arithmétique

Dans les questions **2** et **3**, on considère les suites $(u_n)$ et $(v_n)$ définies par $u_0=2,$ $v_0=1$ et, pour tout entier naturel $n$ :

$$\begin{cases}u_{n+1}=u_n+3v_n\\
v_{n+1}=u_n+v_n\end{cases}$$

2. On peut affirmer que :
   1. $\begin{cases}u_2=5\\v_2=3\end{cases}$
   2. $u_2^{\,2}-3v_2^{\,2}=-2^2$
   3. $\dfrac{u_2}{v_2}=1{,}75$
   4. $5u_1=3v_1$
3. On considère le programme ci-dessous écrit en langage Python :

   ```python
   def valeurs() :
       u = 2
       v = 1
       for k in range(1,11) :
           c = u
           u = u+3*v
           v = c+v
       return (u,v)
   ```

   Ce programme renvoie :
   1. $u_{11}$ et $v_{11}$
   2. $u_{10}$ et $v_{11}$
   3. les valeurs de $u_n$ et $v_n$ pour $n$ allant de $1$ à $10$
   4. $u_{10}$ et $v_{10}$

Pour les questions **4** et **5**, on considère une fonction $f$ deux fois dérivable sur l'intervalle $[-4\,;\,2].$ On note $f'$ la fonction dérivée de $f$ et $f''$ la dérivée seconde de $f.$

On donne ci-dessous la courbe représentative $\mathcal{C}'$ de **la fonction dérivée $f'$** dans un repère du plan. On donne de plus les points $A(-2\,;\,0),$ $B(1\,;\,0)$ et $C(0\,;\,5).$

```figure
fenetre: -4.5 ; 2.2 ; -2.8 ; 6
taille: grande
axes: oui
grille: 1 ; 1
graduations: non
description: Courbe C′ de la fonction dérivée f′ sur l'intervalle [−4 ; 2]. Elle part d'un point d'abscisse −4 et d'ordonnée proche de −1,4, monte, coupe l'axe des abscisses au point A(−2 ; 0), atteint son point le plus haut (0 ; 2) sur l'axe des ordonnées, puis descend de plus en plus vite et coupe l'axe des abscisses au point B(1 ; 0). La droite qui passe par B et par le point C(0 ; 5) touche la courbe en B.
---
pour k de 0 a 56:
    a = -4 + 0.1 * k
    b = a + 0.1
    U = point(a, (a + 2) * (1 - a) * exp(a / 2), visible=faux)
    V = point(b, (b + 2) * (1 - b) * exp(b / 2), visible=faux)
    c = segment(U, V, couleur="rouge")
A = point(-2, 0, etiquette="bas-droite", forme="croix")
B = point(1, 0, etiquette="haut-droite", forme="croix")
C = point(0, 5, etiquette="droite", forme="croix")
t = droite(B, C, couleur="bleu")
g4 = segment(point(-4, -0.08, visible=faux), point(-4, 0.08, visible=faux), couleur="noir")
texte(-4, -0.35, "−4")
texte(0.85, -0.35, "1")
texte(-0.25, 1, "1")
texte(-3.6, -1.65, "C′", couleur="rouge")
```

4. La fonction $f$ est :
   1. concave sur $[-2\,;\,1]$
   2. convexe sur $[-4\,;\,0]$
   3. convexe sur $[-2\,;\,1]$
   4. convexe sur $[0\,;\,2]$
5. On admet que la droite $(BC)$ est la tangente à la courbe $\mathcal{C}'$ au point $B.$

   On a :
   1. $f'(1)<0$
   2. $f'(1)=5$
   3. $f''(1)>0$
   4. $f''(1)=-5$
6. Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x)=\left(x^2+1\right)\mathrm{e}^x.$

   La primitive $F$ de $f$ sur $\mathbb{R}$ telle que $F(0)=1$ est définie par :
   1. $F(x)=\left(x^2-2x+3\right)\mathrm{e}^x$
   2. $F(x)=\left(x^2-2x+3\right)\mathrm{e}^x-2$
   3. $F(x)=\left(\tfrac{1}{3}x^3+x\right)\mathrm{e}^x+1$
   4. $F(x)=\left(\tfrac{1}{3}x^3+x\right)\mathrm{e}^x$
