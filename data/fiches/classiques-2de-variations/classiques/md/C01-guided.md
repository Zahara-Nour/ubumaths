Une plaque de bois a la forme d'un triangle $ABC$, avec ~BC=12~ dm. Sa hauteur $[AH]$ mesure ~8~ dm. Le point $H$ est sur $[BC]$, avec ~BH=5~ dm.

On découpe dans la plaque un rectangle $MNPQ$ : $Q$ et $P$ sont sur $[BC]$, $M$ est sur $[AB]$ et $N$ est sur $[AC]$. On note ~x~ la hauteur $MQ$ du rectangle, en dm, et ~f(x)~ son aire, en dm². Quel est le plus grand rectangle possible ?

```figure
fenetre: -1 ; 13 ; -2.2 ; 9
taille: moyenne
description: Un triangle ABC de base BC = 12 dm. Sa hauteur AH, en tirets, mesure 8 dm. Le point H est sur BC, plus près de B que de C. Un rectangle MNPQ, en orange, est posé sur BC : Q et P sur BC, M sur AB, N sur AC. Sa hauteur MQ est marquée x.
---
polygone(point(1.625, 2.6, visible=faux), point(9.725, 2.6, visible=faux), point(9.725, 0, visible=faux), point(1.625, 0, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
polygone(point(5, 8, visible=faux), point(0, 0, visible=faux), point(12, 0, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.08, epaisseur=2)
segment(point(5, 8, visible=faux), point(5, 0, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
angle(point(5, 8, visible=faux), point(5, 0, visible=faux), point(12, 0, visible=faux), marque="carre", couleur="gris")
A = point(5, 8, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(12, 0, etiquette="bas-droite")
H = point(5, 0, etiquette="bas")
M = point(1.625, 2.6, etiquette="haut-gauche")
N = point(9.725, 2.6, etiquette="haut-droite")
P = point(9.725, 0, etiquette="bas")
Q = point(1.625, 0, etiquette="bas")
texte(2.05, 1.3, "x")
texte(5.3, 5.2, "8 dm", ancre="gauche")
vecteur(point(6, -1.25, visible=faux), point(0, -1.25, visible=faux), couleur="gris")
vecteur(point(6, -1.25, visible=faux), point(12, -1.25, visible=faux), couleur="gris")
texte(6, -1.75, "12 dm")
```

1. L'aire du rectangle. Le segment $[AH]$ coupe le segment $[MN]$ en un point $K$.
   a. On prend ~x=2~. Calculer $AK$. À l'aide du théorème de Thalès, montrer que ~MN=9~. En déduire ~f(2)~.
   b. Cas général. Quelles valeurs ~x~ peut-il prendre ? Montrer que ~MN=12-1.5x~, puis que ~f(x)=12x-1.5x^2~.
   c. Calculer ~f(0)~ et ~f(8)~. Que devient le rectangle dans ces deux cas ?
2. Une conjecture.
   a. Recopier et compléter les deux tableaux.

      | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | | | | | |

      | $x$ | $5$ | $6$ | $7$ | $8$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | | | | |

   b. Tracer la courbe de ~f~. Quelles semblent être ses variations ? Pour quelle valeur de ~x~ l'aire semble-t-elle la plus grande ?
3. La démonstration. Soit ~a~ et ~b~ deux nombres de $[0\,;8]$, avec ~a<b~.
   a. Montrer que ~f(b)-f(a)=(b-a)(12-1.5(a+b))~.
   b. On suppose que ~b<=4~. Comparer ~a+b~ et ~8~. En déduire le sens de variation de ~f~ sur $[0\,;4]$. Faire de même sur $[4\,;8]$.
   c. Dresser le tableau de variations de ~f~. Donner l'aire maximale et les dimensions du rectangle. Quelle fraction de l'aire du triangle cela représente-t-il ?
   d. Une autre preuve. Développer ~24-1.5(x-4)^2~. Expliquer comment cette écriture donne le maximum de ~f~.
4. Deux demandes.
   a. On veut un rectangle d'aire au moins ~18~ dm². Calculer ~f(6)~. À l'aide du tableau de variations, donner toutes les hauteurs ~x~ possibles.
   b. On veut un carré. Quelle est sa hauteur ? Quelle est son aire ? Est-ce le plus grand rectangle ? Donner le pourcentage de l'aire maximale obtenu.
5. Un triangle quelconque. On note maintenant ~BC=L~ et ~AH=h~, avec $H$ sur $[BC]$, extrémités comprises. On note ~S~ l'aire du triangle.
   a. Montrer que $f(x)=\dfrac{Lx(h-x)}{h}$ pour ~x~ dans $[0\,;h]$.
   b. Montrer que $f(x)=\dfrac{Lh}{4}-\dfrac{L}{h}\left(x-\dfrac{h}{2}\right)^2$. En déduire l'aire maximale en fonction de ~S~. À quelle hauteur est-elle atteinte ?
   c. Une autre plaque est un triangle rectangle de côtés ~6~, ~8~ et ~10~ dm. On pose le rectangle sur l'hypoténuse, puis sur le côté de ~8~ dm. Dans chaque cas, donner les dimensions, l'aire et le périmètre du plus grand rectangle.
6. La preuve par pliage. On revient à la première plaque, dessinée sur du papier, avec ~x=4~. On plie les trois coins vers l'intérieur : $AMN$ le long de $[MN]$, $BMQ$ le long de $[MQ]$ et $CNP$ le long de $[NP]$.
   a. Montrer que $K$ est le milieu de $[AH]$. Où arrive le point $A$ après le pliage ?
   b. Montrer que $Q$ est le milieu de $[BH]$. Où arrive le point $B$ ? Et le point $C$ ?
   c. Expliquer pourquoi les trois coins recouvrent exactement le rectangle, sans trou ni superposition. Quel résultat retrouve-t-on ?
