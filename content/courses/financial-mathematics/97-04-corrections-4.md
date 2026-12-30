---
chapter: Review Notes
title: Corrections in Chapter 4
---
:::fix 4.1 The Itô Integral of a Simple Process
노트의 구간은 \([t_i,t_{i-1})\)로 적혀 있는데 \([t_i,t_{i+1})\)이다.
:::

:::fix 4.1 The Itô Integral Is a Martingale
노트의 증명은 \(s\)와 \(t\)가 서로 다른 구간에 있는 경우(\(t_l<t_k\))만 다룬다. 같은 구간인 경우를 마지막 줄에 덧붙였다.
:::

:::fix 4.1 The Itô Integral Is a Martingale
노트는 \(\mathbb E\big[\sum\alpha(t_i)\Delta_iW\big]=\sum\alpha(t_i)\,\mathbb E[\Delta_iW]\)로 적었다. \(\alpha(t_i)\)는 random variable이라 기댓값 밖으로 꺼낼 수 없다. independence로 곱의 기댓값을 나누어야 한다.
:::

:::fix 4.1 Examples of Itô Integrals
노트에는 \(f\)의 조건이 없다. 정규분포라는 결론은 \(f\)가 deterministic(그리고 \(L^2\))일 때의 것이다.
:::

:::fix 4.1 Examples of Itô Integrals
노트는 마지막 극한을 "\(L^2([0,T])\)에서"라고 적었다. 적분값의 수렴은 \(L^2(\Omega)\)에서이다.
:::

:::fix 4.2 Itô Processes
노트는 \(\sigma(t)\,dW(t)\sim N(0,\sigma^2(t)dt)\)라고 적었다. \(\sigma(t)\)가 random이면 이 분포는 \(\mathcal F(t)\)를 **조건으로 한** 분포이다.
:::

:::fix 4.2 The Itô–Doeblin Formula
노트는 product rule을 \(f(t,x)=tx\)의 따름정리로 적었다. \(f(t,x)=tx\)로는 \(tW(t)\)만 나온다. 두 Itô process의 곱 공식은 2변수 Itô 공식을 \(f(x,y)=xy\)에 적용해야 한다.
:::

:::fix 4.2 The Itô–Doeblin Formula
노트는 \([X,X]_t=b_t^2\,dt\)라고 적었다. 좌변이 누적량이면 \(\int_0^tb_s^2\,ds\)이고, 미분 표기는 \(d[X,X]_t=b_t^2\,dt\)이다.
:::

:::fix 4.2 Applications of the Itô Formula
노트의 문제 문장은 우변이 \(-\int f'\,dW\)이고 \(f\)는 연속이라고만 했다. 우변은 \(-\int f'(t)W(t)\,dt\)이고 \(f\)는 \(C^1\)이어야 한다(풀이의 결론은 맞다).
:::

:::fix 4.2 Applications of the Itô Formula
노트의 마지막 계산은 좌변이 \(W(T)\)로 적혀 있는데 \(\mathbb E[W^6(T)]\)이다.
:::

:::fix 4.2 Applications of the Itô Formula
노트의 마지막 줄은 좌변이 \(T\,dW(T)\)인데 \(\int_0^Tt\,dW(t)\)이다.
:::

:::fix 4.2 Applications of the Itô Formula
노트의 첫 줄 \(d(\ln S_t)=dS_t/S_t\)는 Itô 보정항이 빠진 식이라 성립하지 않는다. 올바른 식은 아래 계산의 결과이다.
:::

:::fix 4.2 Multi-dimensional Itô Processes
노트는 \((dX)^2=\big(\sum\alpha_i\big)^2dt\)라고 적었다. \(i\ne j\)인 교차항은 \(0\)이므로 \(\sum\alpha_i^2\,dt\)이다.
:::

:::fix 4.2 Lévy's Theorem
노트의 \(dB_i\,dB_j\) 식은 분자가 \(\sigma_{ik}\sigma_{i\ell}\)로 적혀 있는데 \(\sigma_{ik}\sigma_{jk}\)이다. 또 \(\sigma_i>0\)이 필요하다.
:::

:::fix Exercise: Forward Price, and Kolmogorov's Extension Theorem
노트는 \(\mathbb P\)가 \((\mathbb R^n,\mathcal B(\mathbb R^n))\) 위의 measure라고 적었는데 무한 곱공간 \(\mathbb R^{\mathbb N}\) 위의 measure이다.
:::
