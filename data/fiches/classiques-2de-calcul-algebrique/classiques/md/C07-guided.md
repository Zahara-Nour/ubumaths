Un carré de côté ~a+b~ se coupe en quatre morceaux, et on y lit ~(a+b)^2~. Que se passe-t-il avec un cube d'arête ~a+b~ ?

1. Le découpage.
   a. Pour ~a=3~ et ~b=1~, calculer ~(a+b)^3~ et ~a^3+b^3~. Que constate-t-on ?
   b. On coupe un cube d'arête ~a+b~, avec ~a>0~ et ~b>0~, par trois plans parallèles aux faces.

      ```figure
      fenetre: -0.65 ; 5.18 ; -0.65 ; 5.13
      taille: moyenne
      description: Un cube en perspective. Sur chacune des trois faces visibles, deux traits de coupe partagent les arêtes en deux longueurs, a et b. Les plaques sont en bleu, les barres en orange et le petit cube, au coin avant en haut à droite, en vert.
      ---
      polygone(point(0, 0, visible=faux), point(2.4, 0, visible=faux), point(2.4, 2.4, visible=faux), point(0, 2.4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.4, 0, visible=faux), point(3.5, 0, visible=faux), point(3.5, 2.4, visible=faux), point(2.4, 2.4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(0, 2.4, visible=faux), point(2.4, 2.4, visible=faux), point(2.4, 3.5, visible=faux), point(0, 3.5, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(2.4, 2.4, visible=faux), point(3.5, 2.4, visible=faux), point(3.5, 3.5, visible=faux), point(2.4, 3.5, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.45, epaisseur=2)
      polygone(point(0, 3.5, visible=faux), point(2.4, 3.5, visible=faux), point(2.818, 3.918, visible=faux), point(0.418, 3.918, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(2.4, 3.5, visible=faux), point(3.5, 3.5, visible=faux), point(3.918, 3.918, visible=faux), point(2.818, 3.918, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.45, epaisseur=2)
      polygone(point(0.418, 3.918, visible=faux), point(2.818, 3.918, visible=faux), point(3.73, 4.83, visible=faux), point(1.33, 4.83, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.818, 3.918, visible=faux), point(3.918, 3.918, visible=faux), point(4.83, 4.83, visible=faux), point(3.73, 4.83, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(3.5, 0, visible=faux), point(3.918, 0.418, visible=faux), point(3.918, 2.818, visible=faux), point(3.5, 2.4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(3.5, 2.4, visible=faux), point(3.918, 2.818, visible=faux), point(3.918, 3.918, visible=faux), point(3.5, 3.5, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.45, epaisseur=2)
      polygone(point(3.918, 0.418, visible=faux), point(4.83, 1.33, visible=faux), point(4.83, 3.73, visible=faux), point(3.918, 2.818, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(3.918, 2.818, visible=faux), point(4.83, 3.73, visible=faux), point(4.83, 4.83, visible=faux), point(3.918, 3.918, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      texte(1.2, -0.3, "a")
      texte(2.95, -0.3, "b")
      texte(-0.3, 1.2, "a")
      texte(-0.3, 2.95, "b")
      texte(3.949, 0.009, "b")
      texte(4.614, 0.674, "a")
      ```

      Combien de morceaux obtient-on ? Lequel ne voit-on pas sur la figure ?

   c. Recopier et compléter le tableau.

      | Morceau | Nombre | Dimensions | Volume |
      | --- | --- | --- | --- |
      | Grand cube | $1$ | $a\times a\times a$ | $a^3$ |
      | Plaque | … | … | … |
      | Barre | … | … | … |
      | Petit cube | … | … | … |

2. La formule.
   a. En déduire une expression développée de ~(a+b)^3~.
   b. Vérifier cette formule pour ~a=3~ et ~b=1~.
3. La preuve par le calcul. Soit ~a~ et ~b~ deux réels quelconques.
   a. Retrouver la formule en développant ~(a+b)(a^2+2ab+b^2)~.
   b. En remplaçant ~b~ par ~-b~, développer ~(a-b)^3~.
4. Des calculs rapides.
   a. Calculer ~11^3~ et ~101^3~ avec la formule.
   b. Calculer ~99^3~.
   c. On augmente de $10\,\%$ l'arête d'un cube : une arête de ~1~ devient ~1+0.1~. De quel pourcentage le volume augmente-t-il ? Quelle part vient des trois plaques ?
5. Une erreur fréquente. Un élève écrit : « ~(a+b)^3=a^3+b^3~ ».
   a. Montrer que ~(a+b)^3-(a^3+b^3)=3ab(a+b)~.
   b. Rappel : un produit est nul quand un de ses facteurs est nul. Dans quels cas l'égalité de l'élève est-elle vraie ?
6. Le cube peint. On assemble des petits cubes identiques pour former un grand cube qui a ~n~ petits cubes le long de chaque arête, avec $n\geqslant3$. On peint les six faces du grand cube, puis on le démonte.
   a. Pour ~n=3~, combien de petits cubes ont ~3~ faces peintes ? ~2~ faces ? ~1~ face ? aucune ?
   b. Exprimer ces quatre nombres en fonction de ~n~. Les calculer pour ~n=10~ et vérifier le total.
   c. En développant ~((n-2)+2)^3~, montrer que le total des quatre nombres est toujours ~n^3~.
