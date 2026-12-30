---
chapter: Chapter 5. Examples of Banach Space Techniques
title: 5.3 The Bounded Inverse Theorem
---
:::thm 5.10
Let \(X,Y\) be Banach spaces and \(\Lambda\) a bounded linear map of \(X\) **onto** \(Y\) which is one-to-one. Then there is \(\delta>0\) with

$$
\|\Lambda x\|\ge\delta\|x\|\qquad(x\in X).
$$

In other words, \(\Lambda^{-1}\) is a bounded linear map of \(Y\) onto \(X\).
:::

:::fix 교정
노트의 가정에는 "one-to-one"만 있다. onto가 없으면 open mapping theorem을 쓸 수 없고 결론도 거짓일 수 있다. 예: \(\ell^2\)에서 \((x_n)\mapsto(x_n/n)\).
:::

:::proof The inequality
Take \(\delta\) as in 5.9. Since \(\Lambda\) is bijective, \(\Lambda(U)\supset\delta V\) says that \(\|\Lambda x\|<\delta\) implies \(\|x\|<1\). That is, \(\|x\|\ge1\) implies \(\|\Lambda x\|\ge\delta\). For \(x\ne0\) apply this to \(x/\|x\|\):

$$
\Big\|\Lambda\frac{x}{\|x\|}\Big\|\ge\delta,
$$

that is, \(\|\Lambda x\|\ge\delta\|x\|\).
:::

:::proof The inverse
\(\Lambda^{-1}: Y\to X\) is linear: if \(y_1=\Lambda x_1\), \(y_2=\Lambda x_2\), then

$$
\Lambda^{-1}(\alpha y_1+\beta y_2)=\Lambda^{-1}\big(\Lambda(\alpha x_1+\beta x_2)\big)=\alpha\Lambda^{-1}y_1+\beta\Lambda^{-1}y_2 .
$$

By the inequality, \(\|y\|\ge\delta\|\Lambda^{-1}y\|\). Hence \(\|\Lambda^{-1}\|\le1/\delta\). ∎
:::
