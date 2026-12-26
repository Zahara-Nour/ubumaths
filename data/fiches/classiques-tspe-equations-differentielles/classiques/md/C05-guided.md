Un réservoir cylindrique a ~1~ mètre de diamètre. Il est percé au fond d'un trou de ~2~ centimètres de diamètre. À l'instant ~0~, l'eau y monte à ~2.5~ mètres et on ouvre le trou. On note ~h(t)~ la hauteur d'eau, en mètres, à l'instant ~t~, en secondes.

```figure
fenetre: -1.6 ; 3.6 ; -1.4 ; 4.5
taille: petite
description: Un réservoir cylindrique vu de face, ouvert en haut. L'eau monte jusqu'à la hauteur h(t). Un petit trou au milieu du fond laisse sortir un jet d'eau vers le bas.
---
E1 = point(0.06, 0.06, visible=faux)
E2 = point(2.94, 0.06, visible=faux)
E3 = point(2.94, 3.2, visible=faux)
E4 = point(0.06, 3.2, visible=faux)
polygone(E1, E2, E3, E4, couleur="bleu", remplissage="bleu", opacite_fond=0.2)
polygone(point(1.42, 0, visible=faux), point(1.58, 0, visible=faux), point(1.58, -1.2, visible=faux), point(1.42, -1.2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.4)
segment(point(0, 4.2, visible=faux), point(0, 0, visible=faux), couleur="noir", epaisseur=3)
segment(point(3, 4.2, visible=faux), point(3, 0, visible=faux), couleur="noir", epaisseur=3)
segment(point(0, 0, visible=faux), point(1.4, 0, visible=faux), couleur="noir", epaisseur=3)
segment(point(1.6, 0, visible=faux), point(3, 0, visible=faux), couleur="noir", epaisseur=3)
segment(point(-0.7, 3.2, visible=faux), point(0, 3.2, visible=faux), couleur="gris", trait="pointilles")
segment(point(-0.7, 0, visible=faux), point(0, 0, visible=faux), couleur="gris", trait="pointilles")
vecteur(point(-0.5, 1.6, visible=faux), point(-0.5, 3.2, visible=faux), couleur="noir")
vecteur(point(-0.5, 1.6, visible=faux), point(-0.5, 0, visible=faux), couleur="noir")
texte(-1.1, 1.6, "h(t)", couleur="noir")
texte(1.5, 1.6, "eau", couleur="bleu")
texte(2.3, -0.5, "trou", couleur="noir")
```

D'après une loi due à Torricelli, au XVIIe siècle, l'eau sort par le trou à la vitesse $\sqrt{2gh(t)}$, en m/s, avec ~g=9.8~. On a donc $\sqrt{2gh(t)}=\sqrt{19.6h(t)}$.


1. Mettre en équation.
   a. À quelle vitesse l'eau sort-elle au départ ? Montrer que l'aire de la section du réservoir est ~2500~ fois celle du trou.
   b. Le niveau baisse à la vitesse $-h'(t)$. Pendant une petite durée, le volume d'eau perdu par le réservoir est égal au volume sorti par le trou. En déduire que $h'(t)=-\dfrac{1}{2500}\sqrt{19.6h(t)}$.
2. Le temps de vidange. Tant que ~h(t)>0~, on pose $z(t)=\sqrt{h(t)}$.
   a. Montrer que $z'(t)=-\dfrac{\sqrt{19.6}}{5000}$.
   b. En déduire ~z(t)~, puis l'instant ~T~ où le réservoir est vide. Donner la valeur exacte de ~T~, puis sa valeur en minutes et secondes.
   c. Montrer que, pour tout ~t~ de $[0\,;T]$, $h(t)=2.5\left(1-\dfrac{t}{T}\right)^2$.
3. Un écoulement de plus en plus lent.
   a. À quel instant a-t-on perdu la moitié de la hauteur d'eau ? Quelle hauteur reste-t-il à l'instant $\dfrac{T}{2}$ ?
   b. Si l'eau sortait toujours à la vitesse du départ, à quel instant le réservoir serait-il vide ? Comparer à ~T~.
4. Un réservoir vide ne dit pas quand il s'est vidé. Soit $T_0>0$. On considère la fonction ~f~ définie sur $[0\,;+\infty[$ par $f(t)=2.5\left(\dfrac{T_0-t}{T}\right)^2$ si $t<T_0$, et ~f(t)=0~ si $t\geqslant T_0$.
   a. Démontrer que ~f~ est dérivable en $T_0$, en calculant la limite du taux de variation de chaque côté.
   b. Montrer que $f'(t)=-\dfrac{1}{2500}\sqrt{19.6f(t)}$ pour tout $t\geqslant0$. On trouve le réservoir vide : l'équation permet-elle de savoir depuis quand ?
5. L'horloge à eau, ou clepsydre. On cherche la forme d'un réservoir dont le niveau baisse à une vitesse constante ~w~. À la hauteur ~h~, sa section est un disque de rayon ~r~. Le trou, au fond, a pour aire ~s~. Les longueurs sont en mètres.
   a. Justifier que $\pi r^2 w=s\sqrt{19.6h}$. En déduire qu'il existe une constante ~K~ telle que ~h=Kr^4~.
   b. À ~0.4~ mètre de hauteur, le rayon vaut ~0.2~ mètre. Déterminer ~K~, puis le rayon à mi-hauteur.
   c. Le niveau doit baisser de ~10~ centimètres par heure. Calculer l'aire du trou, en mm². Combien de temps cette horloge peut-elle mesurer ?
