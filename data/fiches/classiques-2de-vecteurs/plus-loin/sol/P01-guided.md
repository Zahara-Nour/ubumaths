L'idée est de traduire chaque position par un nombre. Il reste ensuite à calculer un produit : ~1~ pour des droites concourantes, ~-1~ pour des points alignés.

1.
   a. On utilise la formule qui donne la position d'un point à partir de son nombre.

      - Pour ~p=2~ : $\overrightarrow{BP}=\dfrac{2}{3}\overrightarrow{BC}$. Or $\overrightarrow{BC}(-9\,;9)$, donc $\overrightarrow{BP}(-6\,;6)$ et **$P(6\,;6)$**.
      - Pour ~q=1~ : $\overrightarrow{CQ}=\dfrac{1}{2}\overrightarrow{CA}$. Le point $Q$ est le milieu de $[CA]$ : **$Q(1.5\,;4.5)$**.
      - Pour $r=\dfrac{1}{2}$ : le quotient $\dfrac{r}{1+r}$ vaut $\dfrac{1}{3}$, donc $\overrightarrow{AR}=\dfrac{1}{3}\overrightarrow{AB}$. Or $\overrightarrow{AB}(12\,;0)$, donc $\overrightarrow{AR}(4\,;0)$ et **$R(4\,;0)$**.

   b. On cherche des vecteurs colinéaires.

      - $\overrightarrow{AP}(6\,;6)$ et $\overrightarrow{AO}(3.6\,;3.6)$, donc $\overrightarrow{AO}=0.6\,\overrightarrow{AP}$.
      - $\overrightarrow{BQ}(-10.5\,;4.5)$ et $\overrightarrow{BO}(-8.4\,;3.6)$, donc $\overrightarrow{BO}=0.8\,\overrightarrow{BQ}$.
      - $\overrightarrow{CR}(1\,;-9)$ et $\overrightarrow{CO}(0.6\,;-5.4)$, donc $\overrightarrow{CO}=0.6\,\overrightarrow{CR}$.

      **Le point $O$ est donc sur les trois droites : elles sont concourantes.** Le produit est $pqr=2\times1\times\dfrac{1}{2}=1$.

   c. Le quotient de $-\dfrac{1}{2}$ par $1-\dfrac{1}{2}$ est ~-1~, donc $\overrightarrow{AR'}=-\overrightarrow{AB}$ et **$R'(-12\,;0)$**.

      On a $\overrightarrow{R'Q}(13.5\,;4.5)$ et $\overrightarrow{R'P}(18\,;6)$. Leur déterminant est nul : $13.5\times6-4.5\times18=81-81=0$. Ces vecteurs sont colinéaires, donc **$P$, $Q$ et $R'$ sont alignés**. Le produit des trois nombres est maintenant $2\times1\times\left(-\dfrac{1}{2}\right)=-1$.

      ```figure
      fenetre: -13.6 ; 13.4 ; -1.8 ; 10.4
      taille: grande
      description: Le triangle ABC de l'exemple. Les segments [AP], [BQ] et [CR], en orange, se coupent en O. La droite rouge passe par P, Q et R', qui est sur la droite (AB), à gauche de A.
      ---
      segment(point(-13, 0, visible=faux), point(13, 0, visible=faux), couleur="bleu", epaisseur=1)
      segment(point(0, 0, visible=faux), point(12, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(12, 0, visible=faux), point(3, 9, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3, 9, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0, 0, visible=faux), point(6, 6, visible=faux), couleur="orange", epaisseur=2)
      segment(point(12, 0, visible=faux), point(1.5, 4.5, visible=faux), couleur="orange", epaisseur=2)
      segment(point(3, 9, visible=faux), point(4, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(-13.2, -0.4, visible=faux), point(8.4, 6.8, visible=faux), couleur="rouge", epaisseur=2)
      A = point(0, 0, couleur="noir", etiquette="bas")
      B = point(12, 0, couleur="noir", etiquette="bas")
      C = point(3, 9, couleur="noir", etiquette="haut")
      P = point(6, 6, couleur="noir", etiquette="haut")
      Q = point(1.5, 4.5, couleur="noir", etiquette="haut-gauche")
      R = point(4, 0, couleur="noir", etiquette="bas")
      O = point(3.6, 3.6, couleur="noir", etiquette="bas-droite")
      R' = point(-12, 0, couleur="noir", etiquette="bas-droite")
      ```

2.
   a. Les triangles $ABP$ et $ACP$ ont pour bases $[BP]$ et $[PC]$, sur la droite $(BC)$, et le même sommet $A$. Ils ont donc la même hauteur. Le rapport de leurs aires est égal au rapport de leurs bases :

      $$\dfrac{\text{aire}(ABP)}{\text{aire}(ACP)}=\dfrac{BP}{PC}=p$$

      Les triangles $OBP$ et $OCP$ ont les mêmes bases $[BP]$ et $[PC]$, et le même sommet $O$. On a donc aussi :

      $$\dfrac{\text{aire}(OBP)}{\text{aire}(OCP)}=\dfrac{BP}{PC}=p$$

      **Ces deux rapports sont égaux à ~p~.**

   b. Le point $O$ est entre $A$ et $P$. Le segment $[BO]$ partage donc le triangle $ABP$ en deux triangles, $OAB$ et $OBP$. De même, $[CO]$ partage $ACP$ en $OCA$ et $OCP$. On soustrait :

      $$\begin{align*} \text{aire}(OAB) &= \text{aire}(ABP)-\text{aire}(OBP) \\ &= p\times(\text{aire}(ACP)-\text{aire}(OCP)) \\ &= p\times\text{aire}(OCA) \end{align*}$$

      Sur la figure, l'aire bleue est donc égale à ~p~ fois l'aire orange.

      ```figure
      fenetre: -0.9 ; 9.9 ; -0.9 ; 6.8
      taille: moyenne
      description: La même figure. Le triangle OAB est colorié en bleu et le triangle OCA en orange.
      ---
      polygone(point(5, 1.2, visible=faux), point(3, 6, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.25)
      polygone(point(5, 1.2, visible=faux), point(9, 0, visible=faux), point(3, 6, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.25)
      segment(point(3, 6, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0, 0, visible=faux), point(9, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(9, 0, visible=faux), point(3, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3, 6, visible=faux), point(5.5, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(0, 0, visible=faux), point(7.258, 1.742, visible=faux), couleur="orange", epaisseur=2)
      segment(point(9, 0, visible=faux), point(1.174, 2.348, visible=faux), couleur="orange", epaisseur=2)
      A = point(3, 6, couleur="noir", etiquette="haut")
      B = point(0, 0, couleur="noir", etiquette="bas-gauche")
      C = point(9, 0, couleur="noir", etiquette="bas-droite")
      P = point(5.5, 0, couleur="noir", etiquette="bas")
      Q = point(7.258, 1.742, couleur="noir", etiquette="haut-droite")
      R = point(1.174, 2.348, couleur="noir", etiquette="haut-gauche")
      O = point(5, 1.2, couleur="noir", etiquette="haut-droite")
      ```

   c. On recommence avec les deux autres côtés.

      - Sur $(CA)$, les triangles $BCQ$ et $BAQ$ ont le même sommet $B$, et les triangles $OCQ$ et $OAQ$ le même sommet $O$. Leurs bases sont $[CQ]$ et $[QA]$, et $\dfrac{CQ}{QA}=q$. Par soustraction, $\text{aire}(OBC)=q\times\text{aire}(OAB)$.
      - Sur $(AB)$, les triangles $CAR$ et $CBR$ ont le même sommet $C$, et les triangles $OAR$ et $OBR$ le même sommet $O$. Leurs bases sont $[AR]$ et $[RB]$, et $\dfrac{AR}{RB}=r$. Par soustraction, $\text{aire}(OCA)=r\times\text{aire}(OBC)$.

      Le point $O$ n'est sur aucun côté : ces trois aires ne sont pas nulles, et on peut diviser. On obtient :

      $$\begin{align*} p &= \dfrac{\text{aire}(OAB)}{\text{aire}(OCA)} \\ q &= \dfrac{\text{aire}(OBC)}{\text{aire}(OAB)} \\ r &= \dfrac{\text{aire}(OCA)}{\text{aire}(OBC)} \end{align*}$$

   d. Dans le produit ~pqr~, chacune des trois aires apparaît une fois au numérateur et une fois au dénominateur. Tout se simplifie : **~pqr=1~**.

3.
   a. Le point $P$ est entre $B$ et $C$ : la droite $(AP)$ laisse $B$ d'un côté et $C$ de l'autre. Le point $Q$ est entre $A$ et $C$, et $(AC)$ ne coupe $(AP)$ qu'en $A$ : $Q$ est donc du même côté que $C$. **Les points $B$ et $Q$ sont de part et d'autre de $(AP)$**, donc $(AP)$ coupe le segment $[BQ]$ en un point $O$, entre $B$ et $Q$.

      On échange les rôles. Le point $Q$ est entre $C$ et $A$ : la droite $(BQ)$ laisse $C$ d'un côté et $A$ de l'autre. Le point $P$ est entre $B$ et $C$ : il est du même côté que $C$. Les points $A$ et $P$ sont donc de part et d'autre de $(BQ)$. La droite $(BQ)$ coupe ainsi le segment $[AP]$, et ce ne peut être qu'en $O$. **Le point $O$ est entre $A$ et $P$.**

   b. Le point $O$ est entre $A$ et $P$, et $C$ n'est pas sur $(AP)$. La droite $(CO)$ laisse donc $A$ d'un côté et $P$ de l'autre. Le point $P$ est entre $B$ et $C$, et $(BC)$ ne coupe $(CO)$ qu'en $C$ : $B$ est du même côté que $P$. **Les points $A$ et $B$ sont donc de part et d'autre de $(CO)$** : cette droite coupe $[AB]$ en un point $S$, entre $A$ et $B$.

      On obtient de même que $O$ est entre $C$ et $S$ : la droite $(AP)$ laisse $C$ d'un côté, $B$ et $S$ de l'autre.

   c. Les points $P$, $Q$ et $S$ sont entre les sommets, et les droites $(AP)$, $(BQ)$ et $(CS)$ passent toutes par $O$. On note ~s~ le nombre de $S$, de $A$ vers $B$. D'après le théorème de Ceva, ~pqs=1~. Or ~pqr=1~, donc ~pqs=pqr~. Comme ~pq~ n'est pas nul, on peut diviser par ~pq~ : **~s=r~**.

      Les points $S$ et $R$ de $(AB)$ ont le même nombre : ils sont confondus. La droite $(CR)$ est donc la droite $(CS)$, qui passe par $O$. **Les droites $(AP)$, $(BQ)$ et $(CR)$ sont concourantes en $O$.**

4.
   a. Pour les médianes, $P$, $Q$ et $R$ sont les milieux des côtés. Ils sont entre les sommets, et ~p=q=r=1~. Donc ~pqr=1~ et, d'après la réciproque du théorème de Ceva, **les trois médianes sont concourantes**.

   b. Le rayon $[IR]$ est perpendiculaire à $(AB)$, et le rayon $[IQ]$ à $(CA)$. Les triangles $AIR$ et $AIQ$ sont donc rectangles en $R$ et en $Q$, avec la même hypoténuse $[AI]$. D'après le théorème de Pythagore :

      $$\begin{align*} AR^2 &= AI^2-IR^2 \\ AQ^2 &= AI^2-IQ^2 \end{align*}$$

      Or $IR=IQ$, car ce sont deux rayons du cercle. Donc $AR^2=AQ^2$. Des longueurs sont positives, donc **$AR=AQ$**.

   c. Les points $P$, $Q$ et $R$ sont entre les sommets : leurs nombres sont des quotients de longueurs.

      $$\begin{align*} p &= \dfrac{BP}{PC}=\dfrac{y}{z} \\ q &= \dfrac{CQ}{QA}=\dfrac{z}{x} \\ r &= \dfrac{AR}{RB}=\dfrac{x}{y} \end{align*}$$

      Le produit est ~pqr=1~, car ~x~, ~y~ et ~z~ se simplifient. D'après la réciproque du théorème de Ceva, **les droites $(AP)$, $(BQ)$ et $(CR)$ sont concourantes**.

      Attention : leur point commun n'est pas, en général, le centre $I$ du cercle. Sur la figure, les côtés mesurent $AB=9$, $CA=12$ et $BC=15$. On a ~x=3~, ~y=6~ et ~z=9~, donc $p=\dfrac{2}{3}$, ~q=3~ et $r=\dfrac{1}{2}$. Les trois droites se coupent en $M$, qui n'est pas en $I$.

      ```figure
      fenetre: -1.2 ; 16.2 ; -1.4 ; 8.6
      taille: grande
      description: Un triangle ABC et son cercle inscrit de centre I, qui touche les côtés en P, Q et R. Les segments [AP], [BQ] et [CR], en orange, se coupent en M, un point différent de I.
      ---
      segment(point(5.4, 7.2, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0, 0, visible=faux), point(15, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(15, 0, visible=faux), point(5.4, 7.2, visible=faux), couleur="bleu", epaisseur=2)
      cercle(point(6, 3, visible=faux), rayon=3, couleur="gris", epaisseur=2)
      segment(point(5.4, 7.2, visible=faux), point(6, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(0, 0, visible=faux), point(7.8, 5.4, visible=faux), couleur="orange", epaisseur=2)
      segment(point(15, 0, visible=faux), point(3.6, 4.8, visible=faux), couleur="orange", epaisseur=2)
      A = point(5.4, 7.2, couleur="noir", etiquette="haut")
      B = point(0, 0, couleur="noir", etiquette="bas-gauche")
      C = point(15, 0, couleur="noir", etiquette="bas-droite")
      P = point(6, 0, couleur="noir", etiquette="bas")
      Q = point(7.8, 5.4, couleur="noir", etiquette="haut-droite")
      R = point(3.6, 4.8, couleur="noir", etiquette="haut-gauche")
      I = point(6, 3, couleur="noir", etiquette="droite")
      M = point(5.673, 3.927, couleur="noir", etiquette="aucune")
      texte(4.2, 3.75, "M")
      ```

5.
   a. On a $\overrightarrow{CD}(-27\,;-9)$ et $\overrightarrow{PQ}(-4.5\,;-1.5)$, donc $\overrightarrow{CD}=6\,\overrightarrow{PQ}$ : **les droites $(CD)$ et $(PQ)$ sont parallèles**.

      On a $\overrightarrow{BR'}(-24\,;0)$ et $\overrightarrow{R'D}(-12\,;0)$, donc $\overrightarrow{BR'}=2\,\overrightarrow{R'D}$ : **de $B$ vers $D$, le nombre de $R'$ est ~2~**. On a $\overrightarrow{DR'}(12\,;0)$ et $\overrightarrow{R'A}(12\,;0)$ : **de $D$ vers $A$, le nombre de $R'$ est ~1~**. On retrouve ~p=2~ et ~q=1~.

   b. La droite $d$ coupe $(AB)$ : elle n'est pas parallèle à $(AB)$. La parallèle à $d$ passant par $C$ n'est donc pas parallèle à $(AB)$ non plus. **Elle coupe $(AB)$ en un point $D$.**

      Si $D$ était en $A$, cette parallèle serait la droite $(CA)$. Mais $d$ coupe $(CA)$ en $Q$ sans passer par $C$ : elle n'est pas parallèle à $(CA)$. Donc $D$ n'est pas en $A$. De même, $d$ coupe $(BC)$ en $P$ sans passer par $C$, donc **$D$ n'est pas non plus en $B$**.

   c. On applique deux fois le théorème de Thalès, avec les parallèles $d$ et $(CD)$.

      - Les droites $(BC)$ et $(BD)$ se coupent en $B$. La droite $d$ les coupe en $P$ et en $R$. On sait que $\overrightarrow{BP}=p\,\overrightarrow{PC}$, donc **$\overrightarrow{BR}=p\,\overrightarrow{RD}$**.
      - Les droites $(AC)$ et $(AD)$ se coupent en $A$. La droite $d$ les coupe en $Q$ et en $R$. On sait que $\overrightarrow{CQ}=q\,\overrightarrow{QA}$. De $A$ vers $C$, le nombre de $Q$ est donc $\dfrac{1}{q}$. De $A$ vers $D$, celui de $R$ est aussi $\dfrac{1}{q}$. On revient dans l'autre sens, de $D$ vers $A$ : **$\overrightarrow{DR}=q\,\overrightarrow{RA}$**.

   d. Comme $\overrightarrow{RD}=-\overrightarrow{DR}$, on a :

      $$\begin{align*} \overrightarrow{BR} &= p\,\overrightarrow{RD} \\ &= -p\,\overrightarrow{DR} \\ &= -pq\,\overrightarrow{RA} \end{align*}$$

      De plus, $\overrightarrow{AR}=r\,\overrightarrow{RB}$. On prend les opposés des deux membres : $\overrightarrow{RA}=r\,\overrightarrow{BR}$. On remplace :

      $$\overrightarrow{BR}=-pqr\,\overrightarrow{BR}$$

      Le vecteur $\overrightarrow{BR}$ n'est pas nul, car $R$ n'est pas en $B$. Donc ~-pqr=1~, c'est-à-dire **~pqr=-1~**.

      *Remarque.* Le produit ~pqr~ est négatif, donc un seul des trois nombres est négatif, ou bien les trois le sont. Une droite qui ne passe par aucun sommet coupe donc deux côtés du triangle, ou aucun. Elle ne peut pas en couper trois.

6.
   a. On suppose $(PQ)$ parallèle à $(AB)$. Les droites $(CA)$ et $(CB)$ se coupent en $C$, et $(PQ)$ les coupe en $Q$ et en $P$. On sait que $\overrightarrow{CQ}=q\,\overrightarrow{QA}$. D'après le théorème de Thalès, **$\overrightarrow{CP}=q\,\overrightarrow{PB}$**.

      Le nombre de $P$, de $C$ vers $B$, est donc ~q~. De $B$ vers $C$, c'est l'inverse : $p=\dfrac{1}{q}$, c'est-à-dire **~pq=1~**. Alors ~pqr=-1~ donne ~r=-1~. **C'est impossible** : le nombre d'un point n'est jamais égal à ~-1~.

   b. Les points $P$ et $Q$ ne sont pas en $C$, le seul point commun à $(BC)$ et $(CA)$ : ils sont donc différents, et la droite $(PQ)$ existe.

      Si $(PQ)$ passait par $A$ ou par $C$, elle aurait deux points communs avec $(CA)$ : ce sommet et $Q$. Ce serait la droite $(CA)$, et $P$ serait sur $(CA)$, donc en $C$ : c'est faux. Si $(PQ)$ passait par $B$, ce serait la droite $(BC)$, et $Q$ serait en $C$ : c'est faux. **La droite $(PQ)$ ne passe par aucun sommet.**

      On peut donc appliquer le théorème de Ménélaüs aux points $P$, $Q$ et $T$ : ~pqt=-1~. Or ~pqr=-1~, donc ~pqt=pqr~, et ~pq~ n'est pas nul : **~t=r~**. Les points $T$ et $R$ de $(AB)$ ont le même nombre : ils sont confondus. **Les points $P$, $Q$ et $R$ sont alignés.**

   c. **Bilan.**

      - Quand $P$, $Q$ et $R$ sont entre les sommets, **les droites $(AP)$, $(BQ)$ et $(CR)$ sont concourantes si ~pqr=1~, et seulement dans ce cas**.
      - Quand $P$, $Q$ et $R$ sont sur les droites $(BC)$, $(CA)$ et $(AB)$, différents des sommets, **ils sont alignés si ~pqr=-1~, et seulement dans ce cas**.
