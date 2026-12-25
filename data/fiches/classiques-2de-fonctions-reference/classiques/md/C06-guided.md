On note ~f~ et ~g~ les fonctions définies sur $[0\,;+\infty[$ par ~f(x)=x^2~ et $g(x)=\sqrt{x}$. Le repère est orthonormé. On note $d$ la droite formée des points dont l'ordonnée est égale à l'abscisse : c'est la courbe de la fonction linéaire qui à ~x~ associe ~x~.

1. Observer.
   a. Recopier et compléter les deux tableaux.

      | $x$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
      | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | | | | | |

      | $x$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $g(x)$ | | | | | |

   b. Tracer dans un même repère la courbe de ~f~ sur $[0\,;2]$, la courbe de ~g~ sur $[0\,;4]$ et la droite $d$.
   c. Que peut-on conjecturer sur les deux courbes ?
2. Échanger les coordonnées. Soit ~a~ et ~b~ deux nombres positifs ou nuls.
   a. Montrer que ~b=a^2~ équivaut à $a=\sqrt{b}$.
   b. En déduire que $M(a\,;b)$ est sur la courbe de ~f~ si et seulement si $N(b\,;a)$ est sur la courbe de ~g~.
3. Le miroir. Voici d'abord un exemple : $M(1\,;3)$, $N(3\,;1)$, $E(1\,;1)$ et $F(3\,;3)$.

   ```figure
   fenetre: -0.6 ; 4.6 ; -0.6 ; 4.4
   axes: oui
   graduations: 1
   taille: moyenne
   description: Les points E(1 ; 1), N(3 ; 1), F(3 ; 3) et M(1 ; 3), reliés dans cet ordre. La droite d, en pointillés, passe par E et F. Le segment [MN] est tracé.
   ---
   segment(point(0, 0, visible=faux), point(4.1, 4.1, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
   E = point(1, 1, etiquette="bas-droite")
   N = point(3, 1, etiquette="bas-droite")
   F = point(3, 3, etiquette="bas-droite")
   M = point(1, 3, etiquette="haut-gauche")
   segment(E, N, couleur="orange", epaisseur=2)
   segment(N, F, couleur="orange", epaisseur=2)
   segment(F, M, couleur="orange", epaisseur=2)
   segment(M, E, couleur="orange", epaisseur=2)
   segment(M, N, couleur="bleu", epaisseur=2)
   texte(4.3, 3.8, "d")
   ```

   a. Quelle est la nature du quadrilatère $ENFM$ ? Justifier.
   b. En déduire que ~M~ et ~N~ sont symétriques par rapport à la droite $d$.
   c. Reprendre ce raisonnement avec $M(a\,;b)$ et $N(b\,;a)$, quand ~a~ et ~b~ sont différents. Que se passe-t-il si ~a=b~ ?
   d. Démontrer la conjecture de la question 1) c).
4. Au-dessus ou en dessous ?
   a. Factoriser ~x^2-x~. En déduire, pour ~x>0~, la comparaison de ~x^2~ et ~x~.
   b. Le nombre $\sqrt{x}$ est positif et son carré est ~x~. À l'aide de la question 4) a), comparer $\sqrt{x}$ et ~x~.
   c. Quels sont les points communs aux deux courbes ?
5. Et avec toute la parabole ? On considère maintenant ~x^2~ pour tout nombre réel ~x~.
   a. Le point $(-2\,;4)$ est sur la parabole. Le point $(4\,;-2)$ est-il sur la courbe de ~g~ ?
   b. Calculer $\sqrt{x^2}$ pour ~x=3~ et pour ~x= -3~. Que vaut $\sqrt{x^2}$ pour un réel ~x~ quelconque ?
   c. On trace le reflet de toute la parabole dans la droite $d$. Est-ce la courbe d'une fonction ?
6. Deux autres reflets.
   a. Soit ~a~ un nombre non nul. Le point $\left(a\,;\dfrac{1}{a}\right)$ est sur la courbe de la fonction inverse. Quel est son symétrique par rapport à $d$ ? Que peut-on dire du reflet de cette courbe ?
   b. La fonction cube est croissante sur $\mathbb{R}$. On admet que tout réel ~x~ a un seul antécédent par cette fonction, et on le note ~c(x)~. Calculer ~c(8)~ et ~c(-27)~.
   c. Quel est l'ensemble de définition de la fonction ~c~ ? Que peut-on dire de sa courbe ? Comparer avec la fonction racine carrée.
