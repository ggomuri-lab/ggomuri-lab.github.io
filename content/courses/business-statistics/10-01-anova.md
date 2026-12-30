---
chapter: Chapter 10. Analysis of Variance
title: 10.1 Basics of ANOVA
---
| scale | meaning | example |
|---|---|---|
| nominal | only distinguishes | gender, region |
| ordinal | gives an order | market share rank |
| interval | equal distances | satisfaction score |
| ratio | has a true zero | purchase amount, visits |

**ANOVA** tests the difference of means among three or more groups, given by a nominal variable, for an interval or ratio variable.

The idea is to compare the variance **between** groups with the variance **within** groups. If the groups are far apart compared with their own spread, their means differ; if the distributions overlap a lot, they may not.

| kind | purpose |
|---|---|
| one-way ANOVA | one factor |
| two-way ANOVA | two factors |
| MANOVA | two or more dependent variables |
| ANCOVA | group differences after removing the effect of a covariate |

:::def Post-hoc comparisons
After ANOVA rejects equality, post-hoc tests find which pairs differ.

1. **Fisher's LSD**: assumes equal variances; used after a significant \(F\); group sizes may differ.
2. **Tukey's HSD**: controls the error over all pairs, so it is stricter than LSD (Tukey–Kramer for unequal sizes).
3. **Scheffé**: conservative, allows unequal sizes and general contrasts.
4. **Duncan**: assumes equal variances and equal sizes; separates groups most easily, with a higher risk of type I error.
:::

:::def Errors of a test
| | keep H0 | reject H0 |
|---|---|---|
| H0 true | correct \((1-\alpha)\) | type I error \((\alpha)\) |
| H0 false | type II error \((\beta)\) | correct \((1-\beta)\) |
:::

:::thm The F statistic
With \(k\) groups of sizes \(n_j\), group means \(\bar X_j\), grand mean \(\bar X\) and \(n=\sum n_j\),

$$
F=\frac{\sum_{j}n_j(\bar X_j-\bar X)^2/(k-1)}{\sum_{j}\sum_{i}(X_{ij}-\bar X_j)^2/(n-k)} .
$$

It tells how many times the between-group variance is the within-group variance.
:::

:::note
노트는 "\(F\)검정 통계량" 제목에서 끝난다. 위 식은 덧붙인 것이며, 분석 내용은 노트에 없다.
:::
