Un carré de côté ~a+b~ se coupe en quatre morceaux, et on y lit ~(a+b)^2~. Que se passe-t-il avec un cube d'arête ~a+b~ ?

1. La formule. On coupe un cube d'arête ~a+b~, avec ~a>0~ et ~b>0~, par trois plans parallèles aux faces.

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

   a. Décrire tous les morceaux, y compris celui qu'on ne voit pas : leur nombre, leurs dimensions, leur volume. En déduire une expression développée de ~(a+b)^3~.
   b. Démontrer cette formule par le calcul, pour tous les réels ~a~ et ~b~.
2. Un élève écrit : « ~(a+b)^3=a^3+b^3~ ». Trouver tous les cas où il a raison.
3. Le cube peint. On assemble des petits cubes identiques pour former un grand cube qui a ~n~ petits cubes le long de chaque arête, avec $n\geqslant3$. On peint les six faces du grand cube, puis on le démonte.
   a. Combien de petits cubes ont trois faces peintes ? deux faces ? une face ? aucune ? Répondre en fonction de ~n~.
   b. Vérifier par le calcul que le total est ~n^3~.
4. Une somme.
   a. Développer ~(n+1)^3-n^3~.
   b. Calculer ~3n^2+3n+1~ pour ~n=0~, ~n=1~, ~n=2~ et ~n=3~, puis ajouter les quatre résultats. Que remarque-t-on ?
   c. Sans calculer les dix nombres, trouver la somme des nombres ~3n^2+3n+1~ pour ~n~ allant de ~0~ à ~9~. Justifier.
