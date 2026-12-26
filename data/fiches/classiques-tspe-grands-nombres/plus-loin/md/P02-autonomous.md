Au XVIIIe siècle, le naturaliste Buffon pose cette question, publiée en ~1777~ : on lance une aiguille au hasard sur un parquet. Quelle est la probabilité qu'elle touche une rainure ? La réponse contient le nombre $\pi$. Des aiguilles permettent-elles vraiment de trouver $\pi$ ?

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

**Un point au hasard dans un rectangle.** Prendre un point **au hasard** dans un rectangle, c'est décider que toutes les zones de même aire ont la même probabilité de le contenir. La probabilité que le point tombe dans une partie du rectangle est alors l'aire de cette partie, divisée par l'aire du rectangle. Par exemple, une diagonale partage un carré en deux triangles de même aire : le point a une chance sur deux de tomber dans chacun. Lancer l'aiguille au hasard, c'est, par hypothèse, prendre le point $(\theta\,;x)$ au hasard dans le rectangle défini par $0\leqslant\theta\leqslant\pi$ et $0\leqslant x\leqslant\dfrac{d}{2}$.

1. **La probabilité.** À quelle condition sur ~x~ et $\theta$ l'aiguille touche-t-elle une rainure ? En déduire que la probabilité qu'elle en touche une est $p=\dfrac{2a}{\pi d}$. Préciser où sert l'hypothèse $a\leqslant d$.
2. **Estimer $\pi$.** On prend ~a=d~. On lance l'aiguille ~n~ fois, de façon indépendante, et on note $F_n$ la fréquence des lancers où elle touche une rainure. Expliquer comment $F_n$ permet d'estimer $\pi$. Trouver un nombre de lancers qui suffit pour que la probabilité que $F_n$ s'écarte de ~p~ d'au moins ~0.01~ soit inférieure ou égale à ~0.05~. Quand cet écart est inférieur à ~0.01~, avec quelle précision connaît-on $\pi$ ?

   Écrire une fonction Python `frequence(n)` qui simule ~n~ lancers et renvoie la fréquence des contacts. Permet-elle vraiment de découvrir la valeur de $\pi$ ?
3. **Trop beau pour être vrai ?** En ~1901~, Mario Lazzarini annonce avoir lancé ~3408~ fois une aiguille telle que $\dfrac{a}{d}=\dfrac{5}{6}$, et avoir obtenu ~1808~ contacts. Quelle valeur approchée de $\pi$ en tire-t-il ? Qu'aurait-il trouvé avec un contact de plus, ou un contact de moins ? Un programme donne la probabilité d'obtenir exactement ~1808~ contacts : environ ~0.0137~. Que penser de cette annonce ?
