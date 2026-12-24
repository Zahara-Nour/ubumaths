On traduit le remboursement par une relation de récurrence, on trouve une formule explicite grâce à une suite géométrique, puis on choisit l'annuité pour que la somme due soit nulle au bout de ~5~ ans.

1.
   a. Augmenter une somme de ~5~ % revient à la multiplier par ~1.05~. Après une annuité, ~u_1=1.05*12000-a=12600-a~.
   b. Chaque année, la somme due ~u_n~ augmente de ~5~ % : elle devient ~1.05u_n~. On retire ensuite l'annuité ~a~. Donc ~u_{n+1}=1.05u_n-a~.

2.
   a. Pour tout entier naturel ~n~ :

      $$\begin{align*} v_{n+1} &= u_{n+1}-20a \\ &= 1.05u_n-a-20a \\ &= 1.05u_n-21a \\ &= 1.05(u_n-20a) \\ &= 1.05v_n \end{align*}$$

      car ~1.05*20a=21a~. La suite ~(v_n)~ est géométrique de raison ~1.05~.

   b. ~v_0=u_0-20a=12000-20a~, donc ~v_n=1.05^n(12000-20a)~. Comme ~u_n=v_n+20a~ :

      $$u_n=1.05^n(12000-20a)+20a$$

3.
   a. L'emprunt est remboursé après ~5~ annuités : ~u_5=0~. Donc :

      $$1.05^5(12000-20a)+20a=0$$

      On développe et on isole ~a~ :

      $$\begin{align*} 12000\times1.05^5 &= 20a\times1.05^5-20a \\ 12000\times1.05^5 &= 20a(1.05^5-1) \\ 600\times1.05^5 &= a(1.05^5-1) \end{align*}$$

      Comme ~1.05^5-1~ n'est pas nul, $a=\dfrac{600\times1.05^5}{1.05^5-1}$. À la calculatrice, **$a\approx2771.70$ €**.

   b. La somme totale versée est environ ~5*2771.70=13858.50~ €. L'emprunt coûte donc environ ~13858.50-12000=1858.50~ €.

4.
   a. Les intérêts sont ~5~ % de la somme encore due, et la somme due diminue de la part remboursée.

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

   b. Le programme donne, en euros :

      | An | Intérêts | Remboursé | Reste dû |
      | ----- | -------- | --------------- | --------- |
      | $1$ | $600.00$ | $2171.70$ | $9828.30$ |
      | $2$ | $491.42$ | $2280.28$ | $7548.02$ |
      | $3$ | $377.40$ | $2394.30$ | $5153.72$ |
      | $4$ | $257.69$ | $2514.01$ | $2639.71$ |
      | $5$ | $131.99$ | $2639.71$ | $0.00$ |

   c. **La part des intérêts baisse chaque année**, de ~600~ € à ~131.99~ €. En effet, les intérêts sont proportionnels à la somme encore due, qui diminue. L'annuité est constante, donc la part qui rembourse l'emprunt augmente.

5. Avec ~a=2771.70~, la formule donne pour ~u_5~ :

   $$1.05^5(12000-20\times2771.70)+20\times2771.70\approx-0.01$$

   L'annuité a été arrondie par excès : on verse à peu près un centime de trop, ce qui est négligeable. En pratique, la banque calcule aussi les intérêts au centime et ajuste au besoin la dernière annuité.
