Soit $k$ un nombre réel.

On considère la suite $(u_n)$ définie par son premier terme $u_0$ et pour tout entier naturel $n$,

$$u_{n+1}=ku_n\left(1-u_n\right).$$

**Les deux parties de cet exercice sont indépendantes. On y étudie deux cas de figure selon les valeurs de** $k$.

**Partie 1**

Dans cette partie, $k=1{,}9$ et $u_0=0{,}1$.

On a donc, pour tout entier naturel $n$, $u_{n+1}=1{,}9u_n\left(1-u_n\right)$.

1. On considère la fonction $f$ définie sur $[0\,;\,1]$ par $f(x)=1{,}9x(1-x)$.
   1. Étudier les variations de $f$ sur l'intervalle $[0\,;\,1]$.
   2. En déduire que si $x\in\left[0\,;\,\dfrac{1}{2}\right]$ alors $f(x)\in\left[0\,;\,\dfrac{1}{2}\right]$.
2. Ci-dessous sont représentés les premiers termes de la suite $(u_n)$ construits à partir de la courbe $\mathcal{C}_f$ de la fonction $f$ et de la droite $D$ d'équation $y=x$.

   Conjecturer le sens de variation de la suite $(u_n)$ et sa limite éventuelle.

   ```figure
   fenetre: -4.2 ; 10.6 ; -1.7 ; 6.6
   taille: grande
   axes: oui
   grille: 1 ; 1
   graduations: non
   description: Repère gradué de 0,1 en 0,1. La courbe de f part de l'origine, monte jusqu'à environ 0,475 pour x = 0,5, puis redescend jusqu'au point (1 ; 0). La droite D passe par l'origine et coupe la courbe une seconde fois un peu avant 0,5. Un escalier part de u0 = 0,1 et monte entre la droite et la courbe. Les abscisses u0, u1, u2 et u3, environ 0,1, 0,17, 0,27 et 0,37, sont marquées sur l'axe par des tirets.
   ---
   pour k de 0 a 39:
       a = 0.25 * k
       b = a + 0.25
       U = point(a, 1.9 * a * (1 - a / 10), visible=faux)
       V = point(b, 1.9 * b * (1 - b / 10), visible=faux)
       c = segment(U, V, couleur="bleu", epaisseur=2)
   d = segment(point(-1.2, -1.2, visible=faux), point(6.3, 6.3, visible=faux), couleur="rouge", epaisseur=2)
   s1 = segment(point(1, 0, visible=faux), point(1, 1.71, visible=faux), epaisseur=2)
   s2 = segment(point(1, 1.71, visible=faux), point(1.71, 1.71, visible=faux), epaisseur=2)
   s3 = segment(point(1.71, 1.71, visible=faux), point(1.71, 2.69, visible=faux), epaisseur=2)
   s4 = segment(point(1.71, 1.71, visible=faux), point(1.71, 0, visible=faux), trait="tirets")
   s5 = segment(point(1.71, 2.69, visible=faux), point(2.69, 2.69, visible=faux), epaisseur=2)
   s6 = segment(point(2.69, 2.69, visible=faux), point(2.69, 3.74, visible=faux), epaisseur=2)
   s7 = segment(point(2.69, 2.69, visible=faux), point(2.69, 0, visible=faux), trait="tirets")
   s8 = segment(point(2.69, 3.74, visible=faux), point(3.74, 3.74, visible=faux), epaisseur=2)
   s9 = segment(point(3.74, 3.74, visible=faux), point(3.74, 4.45, visible=faux), epaisseur=2)
   s10 = segment(point(3.74, 3.74, visible=faux), point(3.74, 0, visible=faux), trait="tirets")
   s11 = segment(point(0, 1.71, visible=faux), point(1, 1.71, visible=faux), trait="tirets")
   texte(2, -0.08, "0,2", ancre="haut")
   texte(4, -0.08, "0,4", ancre="haut")
   texte(6, -0.08, "0,6", ancre="haut")
   texte(8, -0.08, "0,8", ancre="haut")
   texte(10, -0.08, "1", ancre="haut")
   texte(-0.08, 2, "0,2", ancre="droite")
   texte(-0.08, 4, "0,4", ancre="droite")
   texte(-0.08, 6, "0,6", ancre="droite")
   texte(0.9, -0.8, "u₀", ancre="haut")
   texte(1.85, -0.8, "u₁", ancre="haut")
   texte(2.69, -0.8, "u₂", ancre="haut")
   texte(3.74, -0.8, "u₃", ancre="haut")
   texte(-1.25, 1.71, "u₁ = f(u₀)", ancre="droite")
   texte(8, 5.7, "D : y = x", couleur="rouge")
   texte(8.6, 3.2, "𝒞", couleur="bleu")
   texte(9.15, 3, "f", couleur="bleu")
   ```
3.
   1. En utilisant les résultats de la question 1, démontrer par récurrence que pour tout entier naturel $n$ :

      $$0\leqslant u_n\leqslant u_{n+1}\leqslant\dfrac{1}{2}.$$
   2. En déduire que la suite $(u_n)$ converge.
   3. Déterminer sa limite.

**Partie 2**

Dans cette partie, $k=\dfrac{1}{2}$ et $u_0=\dfrac{1}{4}$.

On a donc, pour tout entier naturel $n$, $u_{n+1}=\dfrac{1}{2}u_n\left(1-u_n\right)$ et $u_0=\dfrac{1}{4}$.

On admet que pour tout entier naturel $n$ : $0\leqslant u_n\leqslant\left(\dfrac{1}{2}\right)^n$.

1. Démontrer que la suite $(u_n)$ converge et déterminer sa limite.
2. On considère la fonction Python `algo(p)` où `p` désigne un entier naturel non nul :

   ```python
   def algo(p):
       u = 1/4
       n = 0
       while u > 10**(-p):
           u = 1/2*u*(1-u)
           n = n+1
       return(n)
   ```

   Expliquer pourquoi, pour tout entier naturel non nul `p`, la boucle `while` ne tourne pas indéfiniment, ce qui permet à la commande `algo(p)` de renvoyer une valeur.
