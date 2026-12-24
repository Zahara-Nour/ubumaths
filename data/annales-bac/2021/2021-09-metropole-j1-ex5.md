**Partie I**

On considère la fonction $h$ définie sur l'intervalle $]0\,;\,+\infty[$ par :

$$h(x)=1+\dfrac{\ln(x)}{x}.$$

1. Déterminer la limite de la fonction $h$ en $0$.
2. Déterminer la limite de la fonction $h$ en $+\infty.$
3. On note $h'$ la fonction dérivée de $h$. Démontrer que, pour tout nombre réel $x$ de $]0\,;\,+\infty[$, on a :

   $$h'(x)=\dfrac{1-\ln(x)}{x^2}.$$
4. Dresser le tableau de variations de la fonction $h$ sur l'intervalle $]0\,;\,+\infty[$.
5. Démontrer que l'équation $h(x)=0$ admet une unique solution $\alpha$ dans $]0\,;\,+\infty[$.

   Justifier que l'on a : $0{,}5<\alpha<0{,}6$.

**Partie II**

Dans cette partie, on considère les fonctions $f$ et $g$ définies sur $]0\,;\,+\infty[$ par :

$$f(x)=x\ln(x)-x\ ;\qquad g(x)=\ln(x).$$

On note $\mathcal{C}_f$ et $\mathcal{C}_g$ les courbes représentant respectivement les fonctions $f$ et $g$ dans un repère orthonormé $(O\,;\vec{i},\vec{j}).$

Pour tout nombre réel $a$ strictement positif, on appelle :

- $T_a$ la tangente à $\mathcal{C}_f$ en son point d'abscisse $a\,;$
- $D_a$ la tangente à $\mathcal{C}_g$ en son point d'abscisse $a$.

Les courbes $\mathcal{C}_f$ et $\mathcal{C}_g$ ainsi que deux tangentes $T_a$ et $D_a$ sont représentées ci-dessous.

```figure
fenetre: -0.6 ; 7 ; -2 ; 6
taille: grande
axes: oui
grille: 1 ; 1
graduations: oui
description: Dans un repère orthonormé quadrillé, la courbe de f, en rouge, part de l'origine, descend jusqu'au point (1 ; −1), puis remonte de plus en plus vite. La courbe de g, en bleu, monte de très bas près de l'axe des ordonnées, coupe l'axe des abscisses en 1, puis monte de moins en moins vite. Leurs tangentes au point d'abscisse a, entre 6 et 7, sont en tirets : T_a en rouge, très pentue, et D_a en bleu, presque horizontale.
---
pour k de 1 a 44:
    a = 0.0034 * k * k
    b = 0.0034 * (k + 1) * (k + 1)
    U = point(a, a * ln(a) - a, visible=faux)
    V = point(b, b * ln(b) - b, visible=faux)
    c = segment(U, V, couleur="rouge")
pour k de 0 a 44:
    a = 0.13 + 0.0034 * k * k
    b = 0.13 + 0.0034 * (k + 1) * (k + 1)
    U = point(a, ln(a), visible=faux)
    V = point(b, ln(b), visible=faux)
    c = segment(U, V, couleur="bleu")
P = point(6.25, 5.2038, visible=faux)
Q = point(5.25, 3.3712, visible=faux)
R = point(6.25, 1.8326, visible=faux)
S = point(0, 0.8326, visible=faux)
W = point(7.5, 2.0326, visible=faux)
N = point(6.25, 0, visible=faux)
ta = droite(P, Q, couleur="rouge", trait="tirets")
da = segment(S, W, couleur="bleu", trait="tirets")
v = segment(N, P, trait="tirets")
texte(6.42, -0.3, "a")
texte(1, 1.38, "Dₐ", couleur="bleu")
texte(3.4, -1.2, "Tₐ", couleur="rouge")
texte(3.6, 2.2, "𝒞", couleur="rouge")
texte(3.84, 2.07, "f", couleur="rouge")
texte(0.6, -1.6, "𝒞", couleur="bleu")
texte(0.84, -1.73, "g", couleur="bleu")
```

On recherche d'éventuelles valeurs de $a$ pour lesquelles les droites $T_a$ et $D_a$ sont perpendiculaires.

Soit $a$ un nombre réel appartenant à l'intervalle $]0\,;\,+\infty[$.

1. Justifier que la droite $D_a$ a pour coefficient directeur $\dfrac{1}{a}$.
2. Justifier que la droite $T_a$ a pour coefficient directeur $\ln(a)$.

On rappelle que dans un repère orthonormé, deux droites de coefficients directeurs respectifs $m$ et $m'$ sont perpendiculaires si et seulement si $mm'=-1$.

3. Démontrer qu'il existe une unique valeur de $a$, que l'on identifiera, pour laquelle les droites $T_a$ et $D_a$ sont perpendiculaires.
