*Cet exercice est un questionnaire à choix multiple. Pour chaque question, une seule des quatre réponses proposées est exacte. Le candidat indiquera sur sa copie le numéro de la question et la réponse choisie. Aucune justification n'est demandée. Une réponse fausse, une réponse multiple ou l'absence de réponse à une question ne rapporte ni n'enlève de point.*

*Les cinq questions sont indépendantes.*

1. On rappelle que le volume d'un tétraèdre est donné par :

   $$\mathcal{V}=\dfrac{1}{3}\,\mathcal{B}\times h$$

   où $\mathcal{B}$ est l'aire d'une base du tétraèdre et $h$ est la mesure de sa hauteur relative à cette base.

   On considère le cube $ABCDEFGH$ de côté de longueur $6~\text{cm}$ représenté ci-dessous :

   ```figure
   fenetre: -0.5 ; 5.9 ; -0.4 ; 5.7
   taille: moyenne
   description: Cube ABCDEFGH en perspective, face ABCD en bas et face EFGH en haut. Le point I est le milieu de [BC], le point J le milieu de [CD]. Les triangles IJG, gris clair, et ICG, gris foncé, sont deux faces du tétraèdre CIJG. Les arêtes [AD], [DC] et [DH], cachées, sont en tirets.
   ---
   t1 = polygone(point(4.15, 0.6, visible=faux), point(3.75, 1.35, visible=faux), point(5.2, 4.4, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.3)
   t2 = polygone(point(4.15, 0.6, visible=faux), point(5.2, 1, visible=faux), point(5.2, 4.4, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.8)
   A = point(0.2, 0.9, etiquette="gauche")
   B = point(3.1, 0.2, etiquette="bas")
   C = point(5.2, 1, etiquette="droite")
   D = point(2.3, 1.7, etiquette="haut-droite")
   E = point(0.2, 4.3, etiquette="gauche")
   F = point(3.1, 3.6, etiquette="haut")
   G = point(5.2, 4.4, etiquette="droite")
   H = point(2.3, 5.1, etiquette="haut")
   I = point(4.15, 0.6, etiquette="bas-droite")
   J = point(3.75, 1.35, etiquette="haut-gauche")
   a1 = segment(A, B)
   a2 = segment(B, C)
   a3 = segment(A, E)
   a4 = segment(B, F)
   a5 = segment(C, G)
   a6 = segment(E, F)
   a7 = segment(F, G)
   a8 = segment(G, H)
   a9 = segment(H, E)
   c1 = segment(A, D, trait="tirets")
   c2 = segment(D, C, trait="tirets")
   c3 = segment(D, H, trait="tirets")
   ```

   Le point $I$ est le milieu du segment $[BC]$ et le point $J$ est le milieu du segment $[CD]$.

   Le volume du tétraèdre $CIJG$ vaut :

   1. $36~\text{cm}^3$
   2. $9~\text{cm}^3$
   3. $18~\text{cm}^3$
   4. $27~\text{cm}^3$

Pour les questions suivantes, l'espace est muni d'un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$.

2. Le plan $\mathcal{P}$ de vecteur normal $\vec{n}\,(1\,;\,-2\,;\,3)$ et passant par le point $K(5\,;\,3\,;\,-1)$ admet pour équation cartésienne :
   1. $x-2y+3z-3=0$
   2. $x-2y+3z+5=0$
   3. $x-2y+3z+4=0$
   4. $5x+3y-z-35=0$
3. On considère les points $R(2\,;\,-1\,;\,3)$, $S(4\,;\,2\,;\,2)$ et $T(-2\,;\,3\,;\,1)$.

   La droite qui passe par le point $T$ et qui est parallèle à la droite $(RS)$ admet pour représentation paramétrique :

   1. $\begin{cases}x=-2+2t\\ y=3+3t\\ z=1+t\end{cases}$ avec $t$ réel
   2. $\begin{cases}x=-2+2t\\ y=3+3t\\ z=1-t\end{cases}$ avec $t$ réel
   3. $\begin{cases}x=-2+2t\\ y=3-t\\ z=1+3t\end{cases}$ avec $t$ réel
   4. $\begin{cases}x=2+2t\\ y=-1+3t\\ z=3-t\end{cases}$ avec $t$ réel
4. Soit $Q$ le plan d'équation cartésienne $2x-y+3z-5=0$ et $D$ la droite qui admet pour représentation paramétrique :

   $$\begin{cases}x=-4+2k\\
   y=6+7k\\
   z=3+k\end{cases}\quad\text{avec }k\text{ réel}$$

   On a :

   1. La droite $D$ est strictement parallèle au plan $Q$.
   2. La droite $D$ est sécante au plan $Q$ et lui est orthogonale.
   3. La droite $D$ est sécante au plan $Q$ mais ne lui est pas orthogonale.
   4. La droite $D$ est incluse dans le plan $Q$.
5. On considère les points $M(0\,;\,1\,;\,2)$, $N(3\,;\,0\,;\,2)$ et $P(3\,;\,1\,;\,0)$.

   Une mesure en degré, arrondie au dixième près, de l'angle $\widehat{MNP}$ est :

   1. $60{,}3°$
   2. $37{,}9°$
   3. $47{,}3°$
   4. $81{,}9°$
