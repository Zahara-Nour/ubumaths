On trouve une formule explicite grâce à une suite géométrique, puis on choisit l'annuité pour que la somme due soit nulle au bout de ~5~ ans.

1. Chaque année, la somme due est multipliée par ~1.05~, puis on retire ~a~ : ~u_{n+1}=1.05u_n-a~, avec ~u_0=12000~.

   On pose ~v_n=u_n-20a~. Comme ~21a=1.05*20a~ :

   $$\begin{align*} v_{n+1} &= 1.05u_n-a-20a \\ &= 1.05u_n-21a \\ &= 1.05(u_n-20a) \\ &= 1.05v_n \end{align*}$$

   La suite ~(v_n)~ est géométrique de raison ~1.05~ et ~v_0=12000-20a~. Donc ~v_n=1.05^n(12000-20a)~ et :

   $$u_n=1.05^n(12000-20a)+20a$$

2. L'emprunt est remboursé après ~5~ annuités : ~u_5=0~.

   $$1.05^5(12000-20a)+20a=0$$

   On développe et on isole ~a~ :

   $$\begin{align*} 20a(1.05^5-1) &= 12000\times1.05^5 \\ a &= \dfrac{600\times1.05^5}{1.05^5-1} \end{align*}$$

   Donc **$a\approx2771.70$ €**. On verse en tout environ ~5*2771.70=13858.50~ € : l'emprunt coûte environ **~1858.50~ €**.

3. Les intérêts sont ~5~ % de la somme encore due ; le reste de l'annuité rembourse l'emprunt.

   ```python
   a = 600 * 1.05**5 / (1.05**5 - 1)
   C = 12000
   for k in range(1, 6):
       interets = 0.05 * C
       rembourse = a - interets
       C = C - rembourse
       print(k, round(interets, 2),
             round(rembourse, 2), round(C, 2))
   ```

   On obtient, en euros :

   | An | Intérêts | Remboursé | Reste dû |
   | ----- | -------- | --------------- | --------- |
   | $1$ | $600.00$ | $2171.70$ | $9828.30$ |
   | $2$ | $491.42$ | $2280.28$ | $7548.02$ |
   | $3$ | $377.40$ | $2394.30$ | $5153.72$ |
   | $4$ | $257.69$ | $2514.01$ | $2639.71$ |
   | $5$ | $131.99$ | $2639.71$ | $0.00$ |

   **La part des intérêts baisse chaque année**, car la somme encore due diminue.
