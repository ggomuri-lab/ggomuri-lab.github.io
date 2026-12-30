---
chapter: Chapter 5. Examples of Banach Space Techniques
title: 5.4 The Hahn–Banach Theorem
---
:::thm 5.16 Hahn–Banach
If \(M\) is a subspace of a normed linear space \(X\) and \(f\) is a bounded linear functional on \(M\), then \(f\) can be extended to a bounded linear functional \(F\) on \(X\) with \(\|F\|=\|f\|\).
:::

:::note Motivation: the projection theorem (4.11)
Let \(M\) be a closed subspace of a Hilbert space \(H\). Every \(x\in H\) has a unique decomposition \(x=Px+Qx\) with \(Px\in M\), \(Qx\in M^{\perp}\); these are the nearest points to \(x\) in \(M\) and \(M^\perp\); \(P\) and \(Q\) are linear; and \(\|x\|^2=\|Px\|^2+\|Qx\|^2\).

Can something of this kind be done in a normed space, which has no inner product? In \(H\), \(v\mapsto(w,v)\) is a linear map, and \((w,v)=0\) means \(w\perp v\). So in a normed space a linear functional \(f\) may play the role of \(w\): read \(f(v)=0\) as "\(f\perp v\)". The Hahn–Banach theorem supplies enough such functionals.
:::

:::fix 교정
노트는 "projection theorem이 normed space로 확장되는가? Yes"라고 적었다. 일반 normed space에서는 가장 가까운 점이 없거나 여러 개일 수 있다. Hahn–Banach가 옮겨 주는 것은 projection 자체가 아니라 orthogonality를 대신할 functional이다(5.8의 minimum norm 문제 참조).
:::

:::proof Real case: one more dimension
Let \(X\) be a real normed space. If \(\|f\|=0\) take \(F=0\); otherwise we may assume \(\|f\|=1\). Take \(x_0\notin M\) and let \(M_1=\operatorname{span}\{M,x_0\}\), the set of all \(x+\lambda x_0\) with \(x\in M\). For any real \(\alpha\),

$$
f_1(x+\lambda x_0)=f(x)+\lambda\alpha
$$

is a well defined linear extension of \(f\). We want \(\|f_1\|=1\), that is,

$$
|f(x)+\lambda\alpha|\le\|x+\lambda x_0\|\qquad(x\in M,\ \lambda\in\mathbb R).
$$

For \(\lambda\ne0\), replacing \(x\) by \(-\lambda x\), this becomes \(|f(x)-\alpha|\le\|x-x_0\|\), that is, \(A_x\le\alpha\le B_x\), where

$$
A_x=f(x)-\|x-x_0\|,\qquad B_x=f(x)+\|x-x_0\| .
$$

Such an \(\alpha\) exists iff \(A_x\le B_y\) for all \(x,y\in M\). And indeed

$$
f(x)-f(y)=f(x-y)\le\|x-y\|\le\|x-x_0\|+\|y-x_0\| .
$$

So \(\|f_1\|\le1\). Since \(f_1\) extends \(f\), \(\|f_1\|\ge\|f\|=1\). Hence \(\|f_1\|=1\).
:::

:::proof 보충 풀이: from one dimension to all of X
Let \(\mathcal P\) be the set of pairs \((M',f')\), where \(M'\supset M\) is a subspace and \(f'\) is a linear extension of \(f\) to \(M'\) with \(\|f'\|=1\). Order it by extension. The union of a chain is again in \(\mathcal P\), so by Zorn's lemma \(\mathcal P\) has a maximal element \((M',F)\). If \(M'\ne X\), the step above extends \(F\) further, which contradicts maximality. So \(M'=X\).
:::

:::proof 보충 풀이: complex case
Let \(X\) be complex and \(u=\operatorname{Re}f\). Then \(u\) is real linear, \(f(x)=u(x)-iu(ix)\), and \(\|u\|=\|f\|\). Extend \(u\) to a real linear \(U\) on \(X\) with the same norm and put \(F(x)=U(x)-iU(ix)\). \(F\) is complex linear and extends \(f\). Given \(x\), take \(|\theta|=1\) with \(\theta F(x)=|F(x)|\). Then \(|F(x)|=F(\theta x)=U(\theta x)\le\|f\|\,\|x\|\). ∎
:::

:::fix 교정
노트는 한 차원을 늘리는 단계에서 "항상 확장 가능"으로 끝냈다. 차원이 무한하면 Zorn's lemma(Rudin은 Hausdorff maximality theorem)가 필요하고, 복소 공간은 real part를 써서 따로 다뤄야 한다. 또 \(B_y\)는 \(f(y)+\|y-x_0\|\)이다(노트에는 부호가 \(-\)).
:::
