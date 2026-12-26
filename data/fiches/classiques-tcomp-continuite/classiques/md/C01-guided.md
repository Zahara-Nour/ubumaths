Une boule en bois de pin, de rayon ~1~ dm, flotte sur l'eau. Quelle hauteur de la boule est sous l'eau ?

Un décimètre cube de ce bois a une masse de ~0.6~ kg, un décimètre cube d'eau une masse de ~1~ kg. D'après le **principe d'Archimède**, un objet qui flotte déplace une masse d'eau égale à sa propre masse. L'eau déplacée occupe le volume de la partie de l'objet qui est sous l'eau.

```figure
fenetre: -2.1 ; 2.1 ; -1.95 ; 0.8
taille: petite
description: Vue de côté d'une boule qui flotte. Le niveau de l'eau est un trait horizontal. La hauteur h va du point le plus bas de la boule au niveau de l'eau.
---
E = polygone(point(-2, 0, visible=faux), point(2, 0, visible=faux), point(2, -1.85, visible=faux), point(-2, -1.85, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.12)
segment(point(-2, 0, visible=faux), point(2, 0, visible=faux), couleur="bleu", epaisseur=2)
cercle(point(0, -0.5, visible=faux), 1, couleur="orange", epaisseur=2)
segment(point(0, -1.5, visible=faux), point(1.35, -1.5, visible=faux), couleur="noir", trait="tirets")
segment(point(1.25, 0, visible=faux), point(1.25, -1.5, visible=faux), couleur="noir", epaisseur=2)
texte(1.45, -0.8, "h", couleur="noir")
```

On note ~h~ la hauteur, en décimètres, de la partie sous l'eau, avec $h\in[0\,;2]$. La figure montre la boule de côté ; la position dessinée n'est pas la vraie. On admet que le volume de la partie sous l'eau, en décimètres cubes, est :

$$V(h)=\dfrac{\pi h^2(3-h)}{3}$$

1. Mettre en équation.
   a. Vérifier cette formule pour une demi-boule (~h=1~) et pour la boule entière (~h=2~). On rappelle qu'une boule de rayon ~r~ a pour volume $\dfrac{4}{3}\pi r^3$.
   b. Calculer la masse exacte de la boule.
   c. Montrer que, si la boule flotte, alors ~h^2(3-h)=2.4~.
2. Une seule position. Pour tout ~h~ de $[0\,;2]$, on pose ~f(h)=h^2(3-h)~.
   a. Étudier les variations de ~f~ sur $[0\,;2]$.
   b. Démontrer que l'équation ~f(h)=2.4~ a une unique solution $\alpha$ dans $[0\,;2]$.
   c. Sans calculer $\alpha$, dire si plus de la moitié de la hauteur de la boule est sous l'eau.
3. Mesurer.
   a. À la calculatrice, encadrer $\alpha$ par deux décimaux d'écart ~0.1~, puis par deux décimaux d'écart ~0.01~.
   b. Calculer ~f(1.135)~. En déduire la hauteur de la boule sous l'eau, au millimètre près.
4. D'autres matières. La boule a toujours un rayon de ~1~ dm, mais un décimètre cube de sa matière a une masse de ~d~ kg, avec ~d>0~.
   a. Montrer que, si la boule flotte, alors ~f(h)=4d~.
   b. Déterminer, selon ~d~, le nombre de solutions de l'équation ~f(h)=4d~ dans $[0\,;2]$. Que fait une boule en ébène, pour laquelle ~d=1.1~ ?
   c. Montrer que ~f(2-h)=4-f(h)~ pour tout ~h~ de $[0\,;2]$.
   d. En déduire, sans nouveau balayage, la hauteur sous l'eau d'une boule pour laquelle ~d=0.4~.
5. De la matière à la hauteur. Pour tout ~h~ de $[0\,;2]$, on pose $k(h)=\dfrac{f(h)}{4}$. Voici la courbe de ~k~ :

   ```courbe
   x: 0 ; 2.2
   y: 0 ; 2.2
   grille: 0.5 ; 0.5
   repere: orthonormé
   k(x) = x^2*(3-x)/4 sur [0 ; 2]   bleu   nom=k
   taille: moyenne
   description: La courbe de k dans un repère orthonormé, pour x entre 0 et 2. Elle monte du point (0 ; 0) au point (2 ; 1) en passant par le point (1 ; 0,5).
   ```

   a. Justifier que ~k~ admet une fonction réciproque ~g~, définie sur $[0\,;1]$. Que représente ~g(d)~ pour la boule ?
   b. Donner ~g(0)~, ~g(0.5)~ et ~g(1)~.
   c. Reproduire la courbe de ~k~, puis tracer celle de ~g~ dans le même repère.
   d. Pour une boule en polystyrène, ~d=0.01~. Encadrer ~g(0.01)~ par deux décimaux d'écart ~0.01~. Quel pourcentage du diamètre est sous l'eau ?
6. Une boule de rayon quelconque. Pour une boule de rayon ~R~ dm, on admet que le volume de la partie sous l'eau est $\dfrac{\pi h^2(3R-h)}{3}$ dm³. On pose ~h=xR~, avec $x\in[0\,;2]$.
   a. Montrer que, si la boule flotte, alors ~x^2(3-x)=4d~. Que peut-on dire de la proportion de la hauteur qui est sous l'eau ?
   b. Une boule de pin a un rayon de ~50~ cm. Quelle hauteur est sous l'eau, au centimètre près ?
