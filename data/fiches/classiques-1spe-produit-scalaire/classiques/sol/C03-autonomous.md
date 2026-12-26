On fait apparaître le point ~G~ dans chaque vecteur avec la relation de Chasles : la somme $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}$, qui est nulle, simplifie alors tous les calculs.

1. D'après la relation de Chasles :

   $$\begin{align*} &\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC} \\ &= 3\overrightarrow{GA}+\overrightarrow{AB}+\overrightarrow{AC} \end{align*}$$

   Cette somme est nulle si et seulement si $\overrightarrow{AG}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$. Ce vecteur est connu, donc **le point ~G~ existe et il est unique**.

   Soit $A'$ le milieu de $[BC]$. On a $\overrightarrow{A'B}+\overrightarrow{A'C}=\vec{0}$, donc $\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AA'}$ et :

   $$\overrightarrow{AG}=\dfrac{2}{3}\overrightarrow{AA'}$$

   ~G~ est donc sur la médiane issue de ~A~. Les trois sommets jouent le même rôle dans l'égalité qui définit ~G~ : le même calcul à partir de ~B~, puis de ~C~, montre que ~G~ est aussi sur les deux autres médianes. **Les trois médianes se coupent en ~G~, placé aux deux tiers de chacune à partir du sommet.**

2. On écrit $\overrightarrow{MA}=\overrightarrow{MG}+\overrightarrow{GA}$ et on développe $\|\overrightarrow{MG}+\overrightarrow{GA}\|^2$ :

   $$MA^2=MG^2+2\,\overrightarrow{MG}\cdot\overrightarrow{GA}+GA^2$$

   On fait de même pour ~MB^2~ et ~MC^2~, puis on ajoute. Les doubles produits se regroupent :

   $$2\,\overrightarrow{MG}\cdot\left(\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\right)=2\,\overrightarrow{MG}\cdot\vec{0}=0$$

   Il reste **$MA^2+MB^2+MC^2=3MG^2+GA^2+GB^2+GC^2$**. Seul ~3MG^2~ dépend de ~M~ ; ce nombre est positif ou nul, et il est nul seulement si ~M=G~. La somme est la plus petite possible **quand ~M~ est en ~G~**.

3. Comme $\overrightarrow{AB}=\overrightarrow{GB}-\overrightarrow{GA}$, on a $AB^2=GA^2+GB^2-2\,\overrightarrow{GA}\cdot\overrightarrow{GB}$, et de même pour ~BC^2~ et ~CA^2~. On pose $s=\overrightarrow{GA}\cdot\overrightarrow{GB}+\overrightarrow{GB}\cdot\overrightarrow{GC}+\overrightarrow{GC}\cdot\overrightarrow{GA}$. En ajoutant :

   $$\begin{align*} &AB^2+BC^2+CA^2 \\ &= 2(GA^2+GB^2+GC^2)-2s \end{align*}$$

   D'autre part, $\|\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\|^2=GA^2+GB^2+GC^2+2s$. Ce vecteur est nul, donc ~-2s=GA^2+GB^2+GC^2~. Ainsi ~AB^2+BC^2+CA^2=3(GA^2+GB^2+GC^2)~, d'où :

   $$GA^2+GB^2+GC^2=\dfrac{1}{3}(AB^2+BC^2+CA^2)$$

4. Il faut placer le relais au centre de gravité. ~A~ est l'origine du repère et $\overrightarrow{AG}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$, donc **$G(2\,;3)$**. De plus ~AB^2=36~, ~CA^2=81~ et ~BC^2=36+81=117~, donc d'après la question 3) :

   $$GA^2+GB^2+GC^2=\dfrac{36+117+81}{3}=78$$

   D'après la question 2), ~MA^2+MB^2+MC^2=3MG^2+78~.

   - La somme est égale à ~90~ quand ~3MG^2=12~, soit ~MG=2~ : les points ~M~ forment **le cercle de centre ~G~ et de rayon ~2~**.
   - Elle est égale à ~78~ quand ~MG=0~ : **seul le point ~G~** convient.
   - Elle est égale à ~60~ quand ~3MG^2=-18~, ce qui est impossible : **aucun point** ne convient.

   Attention : on a rendu minimale la somme des **carrés** des distances. Rendre minimale la somme des distances est un autre problème.
