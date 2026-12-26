**Partie A : étude de la fonction $f$**

La fonction $f$ est définie sur l'intervalle $]0\,;\,+\infty[$ par :

$$f(x)=x-2+\dfrac{1}{2}\ln x,$$

où $\ln$ désigne la fonction logarithme népérien. On admet que la fonction $f$ est deux fois dérivable sur $]0\,;\,+\infty[$, on note $f'$ sa dérivée et $f''$ sa dérivée seconde.

1.
   1. Déterminer, en justifiant, les limites de $f$ en $0$ et en $+\infty$.
   2. Montrer que pour tout $x$ appartenant à $]0\,;\,+\infty[$, on a : $f'(x)=\dfrac{2x+1}{2x}$.
   3. Étudier le sens de variation de $f$ sur $]0\,;\,+\infty[$.
   4. Étudier la convexité de $f$ sur $]0\,;\,+\infty[$.
2.
   1. Montrer que l'équation $f(x)=0$ admet dans $]0\,;\,+\infty[$ une solution unique qu'on notera $\alpha$ et justifier que $\alpha$ appartient à l'intervalle $[1\,;\,2]$.
   2. Déterminer le signe de $f(x)$ pour $x\in\,]0\,;\,+\infty[$.
   3. Montrer que $\ln(\alpha)=2(2-\alpha)$.

**Partie B : étude de la fonction $g$**

La fonction $g$ est définie sur $]0\,;\,1]$ par :

$$g(x)=-\dfrac{7}{8}x^2+x-\dfrac{1}{4}x^2\ln x.$$

On admet que la fonction $g$ est dérivable sur $]0\,;\,1]$ et on note $g'$ sa fonction dérivée.

1. Calculer $g'(x)$ pour $x\in\,]0\,;\,1]$ puis vérifier que $g'(x)=x\,f\left(\dfrac{1}{x}\right)$.
2.
   1. Justifier que pour $x$ appartenant à l'intervalle $\left]0\,;\,\dfrac{1}{\alpha}\right[$, on a $f\left(\dfrac{1}{x}\right)>0$.
   2. On admet le tableau de signes suivant :

      ```variation
      variable: x
      domain: ]0, \frac{1}{\alpha}, 1

      sign: f\left(\frac{1}{x}\right)
        0: ||
        0,\frac{1}{\alpha}: +
        \frac{1}{\alpha}: z
        \frac{1}{\alpha},1: -
      ```

      En déduire le tableau de variations de $g$ sur l'intervalle $]0\,;\,1]$. Les images et les limites ne sont pas demandées.

**Partie C : un calcul d'aire**

On a représenté sur le graphique ci-dessous :

- la courbe $\mathcal{C}_g$ de la fonction $g$ ;
- la parabole $\mathcal{P}$ d'équation $y=-\dfrac{7}{8}x^2+x$ sur l'intervalle $]0\,;\,1]$.

```figure
fenetre: -0.09 ; 1.06 ; -0.1 ; 0.44
taille: grande
description: Deux courbes partent de l'origine et se rejoignent au point d'abscisse 1 et d'ordonnée 0,125. La courbe de g est au-dessus de la parabole P ; elle culmine vers 0,33 pour x = 1/α, un peu avant 0,6. Le domaine compris entre les deux courbes, de x = 1/α à x = 1, est hachuré. Deux segments en tirets relient l'axe des abscisses aux courbes, en 1/α et en 1.
---
pour k de 1 a 10:
    v = segment(point(k / 10, 0, visible=faux), point(k / 10, 0.43, visible=faux), couleur="gris", epaisseur=0.6, trait="tirets")
pour k de 1 a 4:
    w = segment(point(0, k / 10, visible=faux), point(1.05, k / 10, visible=faux), couleur="gris", epaisseur=0.6, trait="tirets")
ax = vecteur(point(-0.03, 0, visible=faux), point(1.055, 0, visible=faux), couleur="noir", epaisseur=1.2)
ay = vecteur(point(0, -0.03, visible=faux), point(0, 0.435, visible=faux), couleur="noir", epaisseur=1.2)
h1 = segment(point(0.5790, 0.3095, visible=faux), point(0.6004, 0.3309, visible=faux), couleur="noir", epaisseur=1)
h2 = segment(point(0.5790, 0.2875, visible=faux), point(0.6210, 0.3295, visible=faux), couleur="noir", epaisseur=1)
h3 = segment(point(0.5986, 0.2851, visible=faux), point(0.6407, 0.3272, visible=faux), couleur="noir", epaisseur=1)
h4 = segment(point(0.6192, 0.2837, visible=faux), point(0.6596, 0.3241, visible=faux), couleur="noir", epaisseur=1)
h5 = segment(point(0.6392, 0.2817, visible=faux), point(0.6779, 0.3204, visible=faux), couleur="noir", epaisseur=1)
h6 = segment(point(0.6586, 0.2791, visible=faux), point(0.6956, 0.3161, visible=faux), couleur="noir", epaisseur=1)
h7 = segment(point(0.6774, 0.2759, visible=faux), point(0.7127, 0.3112, visible=faux), couleur="noir", epaisseur=1)
h8 = segment(point(0.6957, 0.2722, visible=faux), point(0.7294, 0.3059, visible=faux), couleur="noir", epaisseur=1)
h9 = segment(point(0.7136, 0.2681, visible=faux), point(0.7455, 0.3000, visible=faux), couleur="noir", epaisseur=1)
h10 = segment(point(0.7310, 0.2635, visible=faux), point(0.7612, 0.2937, visible=faux), couleur="noir", epaisseur=1)
h11 = segment(point(0.7480, 0.2585, visible=faux), point(0.7765, 0.2870, visible=faux), couleur="noir", epaisseur=1)
h12 = segment(point(0.7646, 0.2531, visible=faux), point(0.7915, 0.2800, visible=faux), couleur="noir", epaisseur=1)
h13 = segment(point(0.7808, 0.2473, visible=faux), point(0.8060, 0.2725, visible=faux), couleur="noir", epaisseur=1)
h14 = segment(point(0.7968, 0.2413, visible=faux), point(0.8203, 0.2648, visible=faux), couleur="noir", epaisseur=1)
h15 = segment(point(0.8124, 0.2349, visible=faux), point(0.8343, 0.2568, visible=faux), couleur="noir", epaisseur=1)
h16 = segment(point(0.8277, 0.2282, visible=faux), point(0.8479, 0.2484, visible=faux), couleur="noir", epaisseur=1)
h17 = segment(point(0.8428, 0.2213, visible=faux), point(0.8613, 0.2398, visible=faux), couleur="noir", epaisseur=1)
h18 = segment(point(0.8576, 0.2141, visible=faux), point(0.8745, 0.2310, visible=faux), couleur="noir", epaisseur=1)
h19 = segment(point(0.8721, 0.2066, visible=faux), point(0.8874, 0.2219, visible=faux), couleur="noir", epaisseur=1)
h20 = segment(point(0.8864, 0.1989, visible=faux), point(0.9000, 0.2125, visible=faux), couleur="noir", epaisseur=1)
h21 = segment(point(0.9005, 0.1910, visible=faux), point(0.9125, 0.2030, visible=faux), couleur="noir", epaisseur=1)
h22 = segment(point(0.9143, 0.1828, visible=faux), point(0.9247, 0.1932, visible=faux), couleur="noir", epaisseur=1)
h23 = segment(point(0.9280, 0.1745, visible=faux), point(0.9367, 0.1832, visible=faux), couleur="noir", epaisseur=1)
h24 = segment(point(0.9414, 0.1659, visible=faux), point(0.9486, 0.1731, visible=faux), couleur="noir", epaisseur=1)
h25 = segment(point(0.9547, 0.1572, visible=faux), point(0.9603, 0.1628, visible=faux), couleur="noir", epaisseur=1)
pour k de 0 a 39:
    a = 0.0001 + 0.999 * k / 40
    b = a + 0.999 / 40
    c = segment(point(a, a - 7 * a^2 / 8 - a^2 * ln(a) / 4, visible=faux), point(b, b - 7 * b^2 / 8 - b^2 * ln(b) / 4, visible=faux), couleur="rouge", epaisseur=2)
    p = segment(point(a, a - 7 * a^2 / 8, visible=faux), point(b, b - 7 * b^2 / 8, visible=faux), couleur="bleu", epaisseur=2)
d1 = segment(point(0.579, 0, visible=faux), point(0.579, 0.3315, visible=faux), couleur="noir", epaisseur=1.5, trait="tirets")
d2 = segment(point(1, 0, visible=faux), point(1, 0.125, visible=faux), couleur="noir", epaisseur=1.5, trait="tirets")
texte(-0.02, -0.035, "O")
texte(0.1, -0.035, "0,1")
texte(-0.05, 0.1, "0,1")
texte(1, -0.035, "1")
texte(0.579, -0.03, "1")
t = segment(point(0.56, -0.054, visible=faux), point(0.598, -0.054, visible=faux), couleur="noir", epaisseur=1)
texte(0.579, -0.077, "α")
texte(0.76, 0.335, "C", couleur="rouge")
texte(0.782, 0.323, "g", couleur="rouge")
texte(0.71, 0.235, "P", couleur="bleu")
```

On souhaite calculer l'aire $\mathcal{A}$ du domaine hachuré compris entre les courbes $\mathcal{C}_g$ et $\mathcal{P}$, et les droites d'équations $x=\dfrac{1}{\alpha}$ et $x=1$.

On rappelle que $\ln(\alpha)=2(2-\alpha)$.

1.
   1. Justifier la position relative des courbes $\mathcal{C}_g$ et $\mathcal{P}$ sur l'intervalle $]0\,;\,1]$.
   2. Démontrer l'égalité :

      $$\displaystyle\int_{\frac{1}{\alpha}}^{1}x^2\ln x\,\mathrm{d}x=\dfrac{-\alpha^3-6\alpha+13}{9\alpha^3}.$$
2. En déduire l'expression en fonction de $\alpha$ de l'aire $\mathcal{A}$.
