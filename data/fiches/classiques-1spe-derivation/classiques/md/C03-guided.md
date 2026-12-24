Dans un repère orthonormé d'origine ~O~, on considère l'hyperbole, courbe de la fonction ~f~ définie sur $]0\,;+\infty[$ par ~f(x)=1/x~. Chaque tangente à cette courbe forme avec les axes un triangle rectangle. Quel est celui qui a la plus grande aire ?

```figure
fenetre: -0.5 ; 5 ; -0.5 ; 5
axes: oui
taille: moyenne
description: Une branche d'hyperbole et deux de ses tangentes. Chaque tangente forme avec les deux axes un triangle rectangle ; l'un est haut et étroit, l'autre est bas et large.
---
O = point(0, 0, etiquette="bas-gauche")
pour i de 0 a 40:
    P[i] = point(0.2 + 4.8*(i/40)^2, 1/(0.2 + 4.8*(i/40)^2), visible=faux)
pour i de 0 a 39:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
A1 = point(1, 0, visible=faux)
B1 = point(0, 4, visible=faux)
polygone(O, A1, B1, couleur="orange", remplissage="orange", opacite_fond=0.25)
A = point(4, 0, etiquette="bas")
B = point(0, 1, etiquette="gauche")
polygone(O, A, B, couleur="vert", remplissage="vert", opacite_fond=0.25)
M1 = point(0.5, 2, etiquette="aucune")
M = point(2, 0.5, etiquette="haut-droite")
```

Soit ~a>0~. On note ~M~ le point de la courbe d'abscisse ~a~. La tangente en ~M~ coupe l'axe des abscisses en ~A~ et l'axe des ordonnées en ~B~.

1. Un exemple : ~a=2~.
   a. Déterminer une équation de la tangente en ~M~.
   b. En déduire les coordonnées de ~A~ et de ~B~, puis l'aire du triangle ~OAB~.
2. Le cas général.
   a. Montrer que la tangente en ~M~ a pour équation $y=-\dfrac{x}{a^2}+\dfrac{2}{a}$.
   b. Déterminer les coordonnées de ~A~ et de ~B~ en fonction de ~a~.
   c. Calculer l'aire du triangle ~OAB~. Répondre à la question posée au début de l'exercice.
3. Construire la tangente.
   a. Montrer que ~M~ est le milieu de $[AB]$.
   b. En déduire une façon de tracer la tangente en ~M~ à la règle graduée, sans calculer de pente.
4. La position de la courbe.
   a. Montrer que, pour tout ~x>0~ :

      $$\dfrac{1}{x}-\left(-\dfrac{x}{a^2}+\dfrac{2}{a}\right)=\dfrac{(x-a)^2}{a^2 x}$$

   b. En déduire la position de la courbe par rapport à sa tangente en ~M~.
5. Le segment $[AB]$ le plus court.
   a. Montrer que $AB^2=4a^2+\dfrac{4}{a^2}$.
   b. Vérifier que $AB^2=4\left(a-\dfrac{1}{a}\right)^2+8$.
   c. En déduire la plus petite longueur possible pour $[AB]$ et la valeur de ~a~ correspondante.
6. Soit ~k>0~. On remplace l'hyperbole par la courbe d'équation $y=\dfrac{k}{x}$, avec ~x>0~. Que devient l'aire du triangle ~OAB~ ?
