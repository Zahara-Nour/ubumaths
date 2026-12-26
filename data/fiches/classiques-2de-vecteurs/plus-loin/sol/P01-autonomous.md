L'idée est de traduire chaque position par un nombre. Il reste ensuite à calculer un produit : ~1~ pour des droites concourantes, ~-1~ pour des points alignés.

1.
   a. Les triangles $ABP$ et $ACP$ ont pour bases $[BP]$ et $[PC]$, sur la droite $(BC)$, et le même sommet $A$. Ils ont donc la même hauteur. Le rapport de leurs aires est égal au rapport de leurs bases :

      $$\dfrac{\text{aire}(ABP)}{\text{aire}(ACP)}=\dfrac{BP}{PC}=p$$

      Les triangles $OBP$ et $OCP$ ont les mêmes bases $[BP]$ et $[PC]$, et le même sommet $O$. On a donc aussi :

      $$\dfrac{\text{aire}(OBP)}{\text{aire}(OCP)}=\dfrac{BP}{PC}=p$$

      **Ces deux rapports sont égaux à ~p~.**

      Le point $O$ est entre $A$ et $P$. Le segment $[BO]$ partage donc le triangle $ABP$ en deux triangles, $OAB$ et $OBP$. De même, $[CO]$ partage $ACP$ en $OCA$ et $OCP$. On soustrait :

      $$\begin{align*} \text{aire}(OAB) &= \text{aire}(ABP)-\text{aire}(OBP) \\ &= p\times(\text{aire}(ACP)-\text{aire}(OCP)) \\ &= p\times\text{aire}(OCA) \end{align*}$$

      L'aire de $OCA$ n'est pas nulle, car $O$ n'est pas sur $(CA)$. On peut diviser : **~p~ est le rapport de l'aire de $OAB$ à celle de $OCA$**. Sur la figure, l'aire bleue est égale à ~p~ fois l'aire orange.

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

   b. On recommence avec les deux autres côtés.

      - Sur $(CA)$, les triangles $BCQ$ et $BAQ$ ont le même sommet $B$, et les triangles $OCQ$ et $OAQ$ le même sommet $O$. Leurs bases sont $[CQ]$ et $[QA]$, et $\dfrac{CQ}{QA}=q$. Par soustraction, $\text{aire}(OBC)=q\times\text{aire}(OAB)$.
      - Sur $(AB)$, les triangles $CAR$ et $CBR$ ont le même sommet $C$, et les triangles $OAR$ et $OBR$ le même sommet $O$. Leurs bases sont $[AR]$ et $[RB]$, et $\dfrac{AR}{RB}=r$. Par soustraction, $\text{aire}(OCA)=r\times\text{aire}(OBC)$.

      Le point $O$ n'est sur aucun côté : ces trois aires ne sont pas nulles, et on peut diviser. On obtient :

      $$\begin{align*} p &= \dfrac{\text{aire}(OAB)}{\text{aire}(OCA)} \\ q &= \dfrac{\text{aire}(OBC)}{\text{aire}(OAB)} \\ r &= \dfrac{\text{aire}(OCA)}{\text{aire}(OBC)} \end{align*}$$

      Dans le produit ~pqr~, chacune des trois aires apparaît une fois au numérateur et une fois au dénominateur. Tout se simplifie : **~pqr=1~**.

2. Les points $P$, $Q$ et $S$ sont entre les sommets, et les droites $(AP)$, $(BQ)$ et $(CS)$ passent toutes par $O$. On note ~s~ le nombre de $S$, de $A$ vers $B$. D'après le théorème de Ceva, ~pqs=1~. Or ~pqr=1~, donc ~pqs=pqr~. Comme ~pq~ n'est pas nul, on peut diviser par ~pq~ : **~s=r~**.

   Les points $S$ et $R$ de $(AB)$ ont le même nombre : ils sont confondus. La droite $(CR)$ est donc la droite $(CS)$, qui passe par $O$. **Les droites $(AP)$, $(BQ)$ et $(CR)$ sont concourantes en $O$.**

   *Pourquoi ces points existent.* L'énoncé l'admet, mais on peut l'expliquer. La droite $(AP)$ laisse $B$ d'un côté, $C$ et $Q$ de l'autre : elle coupe donc $[BQ]$. De même, $(BQ)$ coupe $[AP]$. Le point commun $O$ est donc à l'intérieur du triangle. Enfin, $(CO)$ laisse $A$ d'un côté, $P$ et $B$ de l'autre : elle coupe donc $[AB]$ entre $A$ et $B$.

3.
   a. Pour les médianes, $P$, $Q$ et $R$ sont les milieux des côtés. Ils sont entre les sommets, et ~p=q=r=1~. Donc ~pqr=1~ et, d'après la réciproque du théorème de Ceva, **les trois médianes sont concourantes**.

   b. Le rayon $[IR]$ est perpendiculaire à $(AB)$, et le rayon $[IQ]$ à $(CA)$. Les triangles $AIR$ et $AIQ$ sont donc rectangles en $R$ et en $Q$, avec la même hypoténuse $[AI]$. D'après le théorème de Pythagore :

      $$\begin{align*} AR^2 &= AI^2-IR^2 \\ AQ^2 &= AI^2-IQ^2 \end{align*}$$

      Or $IR=IQ$, car ce sont deux rayons du cercle. Donc $AR^2=AQ^2$. Des longueurs sont positives, donc **$AR=AQ$**.

      On démontre de même que $BP=BR$ et $CQ=CP$. On note ~x~ la longueur $AR$, ~y~ la longueur $BP$ et ~z~ la longueur $CQ$.

      Les points $P$, $Q$ et $R$ sont entre les sommets : leurs nombres sont des quotients de longueurs.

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

4.
   a. La droite $d$ coupe $(AB)$ : elle n'est pas parallèle à $(AB)$. La parallèle à $d$ passant par $C$ n'est donc pas parallèle à $(AB)$ non plus. **Elle coupe $(AB)$ en un point $D$.**

      Si $D$ était en $A$, cette parallèle serait la droite $(CA)$. Mais $d$ coupe $(CA)$ en $Q$ sans passer par $C$ : elle n'est pas parallèle à $(CA)$. Donc $D$ n'est pas en $A$. De même, $d$ coupe $(BC)$ en $P$ sans passer par $C$, donc **$D$ n'est pas non plus en $B$**.

      ```figure
      fenetre: -7 ; 5.2 ; -1 ; 4.4
      taille: grande
      description: Un triangle ABC. Une droite d, en rouge, coupe le côté [BC] en P, le côté [CA] en Q et la droite (AB) en R, en dehors du segment [AB]. La parallèle à d passant par C, en tirets, coupe la droite (AB) en D.
      ---
      segment(point(-6.8, 0, visible=faux), point(5, 0, visible=faux), couleur="bleu", epaisseur=1)
      segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(4, 0, visible=faux), point(1, 3.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, 3.5, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(-3.2, -0.6, visible=faux), point(3.8, 2.9, visible=faux), couleur="rouge", epaisseur=2)
      segment(point(-6.7, -0.35, visible=faux), point(1.8, 3.9, visible=faux), couleur="rouge", epaisseur=2, trait="tirets")
      A = point(0, 0, couleur="noir", etiquette="bas")
      B = point(4, 0, couleur="noir", etiquette="bas")
      C = point(1, 3.5, couleur="noir", etiquette="haut-gauche")
      P = point(2.2, 2.1, couleur="noir", etiquette="aucune")
      Q = point(0.333, 1.167, couleur="noir", etiquette="haut-gauche")
      R = point(-2, 0, couleur="noir", etiquette="bas-droite")
      D = point(-6, 0, couleur="noir", etiquette="bas-droite")
      texte(4.05, 3.1, "d", couleur="rouge")
      texte(2.95, 1.9, "P")
      ```

   b. On applique deux fois le théorème de Thalès, avec les parallèles $d$ et $(CD)$.

      - Les droites $(BC)$ et $(BD)$ se coupent en $B$. La droite $d$ les coupe en $P$ et en $R$. On sait que $\overrightarrow{BP}=p\,\overrightarrow{PC}$, donc **$\overrightarrow{BR}=p\,\overrightarrow{RD}$**.
      - Les droites $(AC)$ et $(AD)$ se coupent en $A$. La droite $d$ les coupe en $Q$ et en $R$. On sait que $\overrightarrow{CQ}=q\,\overrightarrow{QA}$. De $A$ vers $C$, le nombre de $Q$ est donc $\dfrac{1}{q}$. De $A$ vers $D$, celui de $R$ est aussi $\dfrac{1}{q}$. On revient dans l'autre sens, de $D$ vers $A$ : **$\overrightarrow{DR}=q\,\overrightarrow{RA}$**.

      Comme $\overrightarrow{RD}=-\overrightarrow{DR}$, on a :

      $$\begin{align*} \overrightarrow{BR} &= p\,\overrightarrow{RD} \\ &= -p\,\overrightarrow{DR} \\ &= -pq\,\overrightarrow{RA} \end{align*}$$

      De plus, $\overrightarrow{AR}=r\,\overrightarrow{RB}$. On prend les opposés des deux membres : $\overrightarrow{RA}=r\,\overrightarrow{BR}$. On remplace :

      $$\overrightarrow{BR}=-pqr\,\overrightarrow{BR}$$

      Le vecteur $\overrightarrow{BR}$ n'est pas nul, car $R$ n'est pas en $B$. Donc ~-pqr=1~, c'est-à-dire **~pqr=-1~**.

      *Remarque.* Le produit ~pqr~ est négatif, donc un seul des trois nombres est négatif, ou bien les trois le sont. Une droite qui ne passe par aucun sommet coupe donc deux côtés du triangle, ou aucun. Elle ne peut pas en couper trois.

      On peut aussi démontrer la réciproque : si ~pqr=-1~, alors $P$, $Q$ et $R$ sont alignés.
