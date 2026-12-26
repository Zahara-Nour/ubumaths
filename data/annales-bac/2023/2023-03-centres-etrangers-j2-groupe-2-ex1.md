On considère la fonction $f$ définie sur $\mathbb{R}$ par :

$$f(x)=\dfrac{1}{1+\mathrm{e}^{-3x}}.$$

On note $\mathcal{C}_f$ sa courbe représentative dans un repère orthogonal du plan.

On nomme $A$ le point de coordonnées $\left(0\,;\,\dfrac{1}{2}\right)$ et $B$ le point de coordonnées $\left(1\,;\,\dfrac{5}{4}\right)$.

On a tracé ci-dessous la courbe $\mathcal{C}_f$ et $\mathcal{T}$ la tangente à la courbe $\mathcal{C}_f$ au point d'abscisse $0$.

```figure
fenetre: -2.5 ; 3 ; -1 ; 3
taille: grande
axes: oui
grille: 0.25 ; 0.5
graduations: non
description: Repère orthogonal quadrillé, avec quatre carreaux par unité sur chaque axe ; seul le nombre 1 est écrit sur chaque axe. La courbe de f, en bleu, est en forme de S : proche de l'axe des abscisses à gauche, elle monte, passe par A(0 ; 1/2), puis s'approche de la hauteur 1 à droite. La tangente T, en noir, passe par A et par B(1 ; 5/4). La courbe est au-dessus de T à gauche de A et en dessous de T à droite de A.
---
g1 = segment(point(-2, -1, visible=faux), point(-2, 3, visible=faux), couleur="gris")
g2 = segment(point(-1, -1, visible=faux), point(-1, 3, visible=faux), couleur="gris")
g3 = segment(point(1, -1, visible=faux), point(1, 3, visible=faux), couleur="gris")
g4 = segment(point(2, -1, visible=faux), point(2, 3, visible=faux), couleur="gris")
g5 = segment(point(-2.5, 2, visible=faux), point(3, 2, visible=faux), couleur="gris")
A = point(0, 1, etiquette="aucune", forme="croix", couleur="noir")
B = point(1, 2.5, etiquette="aucune", forme="croix", couleur="noir")
t = droite(A, B, couleur="noir")
pour k de 0 a 54:
    a = -2.5 + 0.1 * k
    b = a + 0.1
    U = point(a, 2 / (1 + exp(-3 * a)), visible=faux)
    V = point(b, 2 / (1 + exp(-3 * b)), visible=faux)
    c = segment(U, V, couleur="bleu")
texte(-0.2, 1.1, "A")
texte(1.2, 2.3, "B")
texte(1.13, -0.2, "1")
texte(-0.15, 2.2, "1")
texte(2.65, 1.65, "𝒞", couleur="bleu")
texte(2.81, 1.55, "f", couleur="bleu")
texte(-0.85, -0.8, "𝒯")
```

**Partie A : lectures graphiques**

Dans cette partie, les résultats seront obtenus par lecture graphique. Aucune justification n'est demandée.

1. Déterminer l'équation réduite de la tangente $\mathcal{T}$.
2. Donner les intervalles sur lesquels la fonction $f$ semble convexe ou concave.

**Partie B : étude de la fonction**

1. On admet que la fonction $f$ est dérivable sur $\mathbb{R}$.

   Déterminer l'expression de sa fonction dérivée $f'$.
2. Justifier que la fonction $f$ est strictement croissante sur $\mathbb{R}$.
3.
   1. Déterminer la limite en $+\infty$ de la fonction $f$.
   2. Déterminer la limite en $-\infty$ de la fonction $f$.
4. Déterminer la valeur exacte de la solution $\alpha$ de l'équation $f(x)=0{,}99$.

**Partie C : tangente et convexité**

1. Déterminer par le calcul une équation de la tangente $\mathcal{T}$ à la courbe $\mathcal{C}_f$ au point d'abscisse $0$.

   On admet que la fonction $f$ est deux fois dérivable sur $\mathbb{R}$.

   On note $f''$ la fonction dérivée seconde de la fonction $f$.

   On admet que $f''$ est définie sur $\mathbb{R}$ par :

   $$f''(x)=\dfrac{9\,\mathrm{e}^{-3x}\left(\mathrm{e}^{-3x}-1\right)}{\left(1+\mathrm{e}^{-3x}\right)^3}.$$
2. Étudier le signe de la fonction $f''$ sur $\mathbb{R}$.
3.
   1. Indiquer, en justifiant, sur quel(s) intervalle(s) la fonction $f$ est convexe.
   2. Que représente le point $A$ pour la courbe $\mathcal{C}_f$ ?
   3. En déduire la position relative de la tangente $\mathcal{T}$ et de la courbe $\mathcal{C}_f$.

      Justifier la réponse.
