Au XVIIIe siècle, le naturaliste Buffon pose cette question, publiée en ~1777~ : on lance une aiguille au hasard sur un parquet. Quelle est la probabilité qu'elle touche une rainure ? La réponse contient le nombre $\pi$. On va la démontrer de deux façons, puis chercher si des aiguilles permettent vraiment de trouver $\pi$.

**La situation.** Les rainures du parquet sont des droites parallèles ; deux rainures voisines sont à la distance ~d~. L'aiguille est un segment de longueur ~a~, avec $0<a\leqslant d$. On note ~x~ la distance du milieu de l'aiguille à la rainure la plus proche, et $\theta$ l'angle, entre ~0~ et $\pi$, que fait l'aiguille avec la direction des rainures.

```figure
fenetre: -0.7 ; 6.3 ; -0.5 ; 3.5
taille: moyenne
description: Deux rainures horizontales, distantes de d. Une aiguille de longueur a est posée entre elles. Un segment perpendiculaire aux rainures, de longueur x, joint le milieu de l'aiguille à la rainure la plus proche. L'angle entre l'aiguille et la direction des rainures est noté θ.
---
M = point(3.2, 1.2, visible=faux)
H = point(3.2, 0, visible=faux)
K = point(5.4, 1.2, visible=faux)
I = point(2.217, 0.512, visible=faux)
J = point(4.183, 1.888, visible=faux)
segment(point(-0.7, 0, visible=faux), point(6.3, 0, visible=faux), couleur="marron", epaisseur=3)
segment(point(-0.7, 3, visible=faux), point(6.3, 3, visible=faux), couleur="marron", epaisseur=3)
segment(point(0, 0, visible=faux), point(0, 3, visible=faux), couleur="gris", trait="tirets")
segment(M, K, couleur="gris", trait="tirets")
segment(H, M, couleur="orange", epaisseur=2)
segment(I, J, couleur="bleu", epaisseur=3)
angle(K, M, J, couleur="noir", arcRadiusPx=22)
texte(-0.3, 1.5, "d")
texte(3.5, 0.55, "x", couleur="orange")
texte(4.25, 1.45, "θ")
texte(2.95, 1.5, "a", couleur="bleu")
```

1. **Repérer l'aiguille.**
   a. Expliquer pourquoi $0\leqslant x\leqslant\dfrac{d}{2}$.
   b. On se déplace du milieu de l'aiguille jusqu'à l'une de ses extrémités. Montrer que, perpendiculairement aux rainures, on a avancé de $\dfrac{a}{2}\sin(\theta)$.
   c. En déduire que l'aiguille touche une rainure si, et seulement si, $x\leqslant\dfrac{a}{2}\sin(\theta)$.
2. **Un point au hasard dans un rectangle.** Prendre un point **au hasard** dans un rectangle, c'est décider que toutes les zones de même aire ont la même probabilité de le contenir. La probabilité que le point tombe dans une partie du rectangle est alors l'aire de cette partie, divisée par l'aire du rectangle. En particulier, une ligne, d'aire nulle, a la probabilité ~0~.
   a. Pour s'entraîner, on prend un point $(u\,;w)$ au hasard dans le carré défini par $0\leqslant u\leqslant1$ et $0\leqslant w\leqslant1$. Calculer la probabilité que $w\leqslant u$, puis la probabilité que $w\leqslant u^2$.
   b. Lancer l'aiguille au hasard, c'est, par hypothèse, prendre le point $(\theta\,;x)$ au hasard dans le rectangle défini par $0\leqslant\theta\leqslant\pi$ et $0\leqslant x\leqslant\dfrac{d}{2}$. Calculer l'aire de ce rectangle, puis l'aire de la partie située sous la courbe d'équation $x=\dfrac{a}{2}\sin(\theta)$.
   c. Où a-t-on utilisé l'hypothèse $a\leqslant d$ ?
   d. En déduire que la probabilité ~p~ que l'aiguille touche une rainure est $p=\dfrac{2a}{\pi d}$. Donner sa valeur exacte, puis une valeur approchée à $10^{-4}$ près, quand ~a=d~.
3. **Une preuve sans intégrale.** Le mathématicien Joseph-Émile Barbier publie cette idée en ~1860~. On lance au hasard un fil de fer rigide, droit ou courbé. Il peut toucher les rainures en plusieurs points. Leur nombre est une variable aléatoire, et on s'intéresse à son espérance : le **nombre moyen de contacts**.
   a. On met bout à bout ~k~ petits fils droits de même longueur, alignés ou non, pour former un seul fil rigide. Chaque petit fil, regardé seul, est lancé au hasard : il a un nombre moyen de contacts ~m~, le même pour tous. On admet qu'un contact juste au raccord de deux petits fils a la probabilité ~0~. Montrer que le nombre moyen de contacts du fil entier est ~km~. A-t-on besoin que les petits fils se comportent de façon indépendante ?
   b. Un fil courbé est presque égal à un très grand nombre de tout petits fils droits mis bout à bout. On admet donc que le nombre moyen de contacts ne dépend que de la longueur ~L~ du fil, et pas de sa forme, et qu'il est proportionnel à ~L~ : on le note $N(L)=cL$, où ~c~ est une constante. On plie un fil en un cercle de diamètre ~d~. Expliquer pourquoi, où qu'il tombe, il touche les rainures en exactement deux points. En déduire que $c=\dfrac{2}{\pi d}$.
   c. On revient à l'aiguille droite de longueur $a\leqslant d$. On admet que la probabilité qu'elle touche les rainures en plus d'un point est ~0~. Retrouver la valeur de ~p~.
4. **Estimer $\pi$.** Dans les questions 4) et 5), ~a=d~. On lance l'aiguille ~n~ fois, de façon indépendante, et on note $F_n$ la fréquence des lancers où elle touche une rainure.
   a. Pourquoi $\dfrac{2}{F_n}$ est-il sans doute proche de $\pi$ quand ~n~ est grand ?
   b. Montrer que $p(1-p)\leqslant\dfrac{1}{4}$. Avec l'inégalité de concentration, trouver un nombre de lancers ~n~ qui suffit pour que la probabilité que $F_n$ s'écarte de ~p~ d'au moins ~0.01~ soit inférieure ou égale à ~0.05~.
   c. On suppose que $F_n$ est à moins de ~0.01~ de ~p~. Entre quelles valeurs se trouve $\dfrac{2}{F_n}$ (arrondir à $10^{-3}$ près) ? Commenter.
5. **Simuler.** On prend ~a=d=1~. L'appel `random()` renvoie un nombre au hasard entre ~0~ et ~1~.
   a. Compléter la condition pour que la fonction simule ~n~ lancers et renvoie la fréquence des contacts.

      ```python
      from math import pi, sin
      from random import random
      
      def frequence(n):
          contacts = 0
          for i in range(n):
              x = random() / 2
              theta = pi * random()
              if .........:
                  contacts = contacts + 1
          return contacts / n
      ```

   b. Exécuter deux fois `frequence(50000)`. Quelles valeurs approchées de $\pi$ obtient-on ?
   c. Ce programme permet-il vraiment de découvrir la valeur de $\pi$ ?
6. **Trop beau pour être vrai ?** En ~1901~, Mario Lazzarini annonce avoir lancé ~3408~ fois une aiguille telle que $\dfrac{a}{d}=\dfrac{5}{6}$, et avoir obtenu ~1808~ contacts.
   a. Dans ce cas, montrer que l'on estime $\pi$ par $\dfrac{5}{3}\times\dfrac{n}{S}$, où ~S~ est le nombre de contacts en ~n~ lancers. Montrer que Lazzarini obtient $\dfrac{355}{113}$, et comparer avec $\pi$.
   b. Quelle estimation aurait-il obtenue avec ~1807~ contacts ? avec ~1809~ ? Pour ~3408~ lancers, combien de valeurs de ~S~ donnent $\pi$ à ~0.001~ près ?
   c. Quelle est la loi de ~S~ ? Un programme donne $P(S=1808)\approx0.0137$. Que penser de l'annonce de Lazzarini ?
