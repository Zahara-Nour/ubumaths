Dans une boulangerie, les baguettes sortent du four à une température de $225~\text{°C}$.

On s'intéresse à l'évolution de la température d'une baguette après sa sortie du four.

On admet qu'on peut modéliser cette évolution à l'aide d'une fonction $f$ définie et dérivable sur l'intervalle $[0\,;\,+\infty[$.

Dans cette modélisation, $f(t)$ représente la température en degré Celsius de la baguette au bout de la durée $t$, exprimée en heure, après la sortie du four.

Ainsi, $f(0{,}5)$ représente la température d'une baguette une demi-heure après la sortie du four.

Dans tout l'exercice, la température ambiante de la boulangerie est maintenue à $25~\text{°C}$.

On admet alors que la fonction $f$ est solution de l'équation différentielle $y'+6y=150$.

1.
   1. Préciser la valeur de $f(0)$.
   2. Résoudre l'équation différentielle $y'+6y=150$.
   3. En déduire que pour tout réel $t\geqslant0$, on a $f(t)=200\,\mathrm{e}^{-6t}+25$.
2. Par expérience, on observe que la température d'une baguette sortant du four :

   – décroît ;

   – tend à se stabiliser à la température ambiante.

   La fonction $f$ fournit-elle un modèle en accord avec ces observations ?
3. Montrer que l'équation $f(t)=40$ admet une unique solution dans $[0\,;\,+\infty[$.

Pour mettre les baguettes en rayon, le boulanger attend que leur température soit inférieure ou égale à $40~\text{°C}$. On note $\mathcal{T}_0$ le temps d'attente minimal entre la sortie du four d'une baguette et sa mise en rayon.

On donne ci-dessous la représentation graphique de la fonction $f$ dans un repère orthogonal.

```figure
fenetre: -0.24 ; 2.15 ; -0.26 ; 1.36
taille: grande
axes: oui
grille: 0.1 ; 0.1
graduations: non
description: Courbe de f. En abscisse, la durée en heure, de 0 à 2, une ligne du quadrillage tous les 0,1. En ordonnée, la température en degré Celsius, de 0 à 260, une ligne tous les 20. La courbe part de 225 pour t = 0, descend vite, passe à 40 entre 0,4 et 0,5, à environ 35 pour t = 0,5, puis se rapproche de 25 et devient presque horizontale.
---
pour k de 0 a 49:
    a = 0.02 * k
    b = a + 0.02
    U = point(a, exp(-6 * a) + 0.125, visible=faux)
    V = point(b, exp(-6 * b) + 0.125, visible=faux)
    c = segment(U, V, couleur="bleu")
pour k de 0 a 10:
    a = 1 + 0.1 * k
    b = a + 0.1
    U = point(a, exp(-6 * a) + 0.125, visible=faux)
    V = point(b, exp(-6 * b) + 0.125, visible=faux)
    c = segment(U, V, couleur="bleu")
texte(0.5, -0.07, "0,5")
texte(1, -0.07, "1")
texte(1.5, -0.07, "1,5")
texte(2, -0.07, "2")
texte(-0.1, 0.2, "40")
texte(-0.1, 0.4, "80")
texte(-0.12, 0.6, "120")
texte(-0.12, 0.8, "160")
texte(-0.12, 1, "200")
texte(-0.12, 1.2, "240")
texte(0.74, 1.27, "Température en degré Celsius")
texte(1.7, -0.19, "Durée en heure")
texte(0.36, 0.42, "𝒞", couleur="bleu")
texte(0.43, 0.38, "f", couleur="bleu")
```

4. Avec la précision permise par le graphique, lire $\mathcal{T}_0$. On donnera une valeur approchée de $\mathcal{T}_0$ sous forme d'un nombre entier de minutes.
5. On s'intéresse ici à la diminution, minute après minute, de la température d'une baguette à sa sortie du four.

   Ainsi, pour un entier naturel $n$, $\mathcal{D}_n$ désigne la diminution de température en degré Celsius d'une baguette entre la $n\text{-ième}$ et la $(n+1)\text{-ième}$ minute après sa sortie du four.

   On admet que, pour tout entier naturel $n$ :

   $$\mathcal{D}_n=f\left(\dfrac{n}{60}\right)-f\left(\dfrac{n+1}{60}\right).$$

   1. Vérifier que $19$ est une valeur approchée de $\mathcal{D}_0$ à $0{,}1$ près, et interpréter ce résultat dans le contexte de l'exercice.
   2. Vérifier que l'on a, pour tout entier naturel $n$ :

      $$\mathcal{D}_n=200\,\mathrm{e}^{-0{,}1n}\left(1-\mathrm{e}^{-0{,}1}\right).$$

      En déduire le sens de variation de la suite $(\mathcal{D}_n)$, puis la limite de la suite $(\mathcal{D}_n)$.

      Ce résultat était-il prévisible dans le contexte de l'exercice ?
