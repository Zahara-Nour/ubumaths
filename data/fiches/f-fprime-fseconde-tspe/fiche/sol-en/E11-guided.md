The four lines of reasoning make the same mistake: they read one level for another. The variations of ~f~ are read **only** from the sign of ~f'~.

1. **Mistake:** the student reads the curve of ~f'~ as if it were the curve of ~f~. ~f'~ decreasing tells how the gradient changes, not whether ~f~ goes up or down.

   **Correct conclusion:** ~f'~ is decreasing on $[0\,;2]$, so ~f~ is **concave** on $[0\,;2]$.

   **Counterexample:** ~f(x)=3x-x^2/2~. Then ~f'(x)=3-x~ is decreasing, but ~f'(x)>=1>0~ on $[0\,;2]$: ~f~ is **increasing** on $[0\,;2]$.

2. **Mistake:** the sign of ~f''~ gives the variations of ~f'~, not those of ~f~: the student skips a level.

   **Correct conclusion:** ~f'~ is decreasing on $[1\,;3]$, so ~f~ is **concave** on $[1\,;3]$.

   **Counterexample:** ~f(x)=-(x-4)^2~. Then ~f''(x)=-2<0~, but ~f'(x)=-2(x-4)=8-2x~ satisfies ~f'(x)>=2>0~ on $[1\,;3]$: ~f~ is **increasing** on $[1\,;3]$.

3. **Mistake:** ~f'(2)=0~ only says that the tangent at the point with ~x~-coordinate ~2~ is **horizontal**. A point of inflection is read from ~f''~ (zero and changing sign), or from an extremum of ~f'~.

   **Correct conclusion:** the curve of ~f~ has a horizontal tangent at the point with ~x~-coordinate ~2~ (and if ~f'~ changes sign at ~2~, ~f~ has an extremum there).

   **Counterexample:** ~f(x)=(x-2)^2~. Then ~f'(2)=0~, but ~f''(x)=2>0~: ~f~ is convex on $\mathbb{R}$, with no point of inflection; at ~2~, it has a **minimum**.

4. **Mistake:** convexity is read from the **variations** of ~f'~ (~f'~ increasing), not from its sign. A convex function can decrease.

   **Correct conclusion:** ~f'~ is increasing on $[0\,;5]$; the curve of ~f~ lies above its tangents on $[0\,;5]$.

   **Counterexample:** ~f(x)=(x-3)^2~ is convex (~f''(x)=2>0~), but ~f'(x)=2(x-3)<0~ on $[0\,;3[$: ~f~ is **decreasing** on $[0\,;3]$.
