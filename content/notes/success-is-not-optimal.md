---
id: success-is-not-optimal
project: etf_estimator
title: 최적화가 성공을 반환해도 최적해가 아닌 경우
date: 2026-12-29
updated: 2026-12-29
stage: 수정안 검증, 운영 미반영
verification: 정상 조건 300건 결과 변화 없음, 극단 조건 60건 중 34건 개선
version: 2026-12-29
commit: 798da4a8c3
public: yes
---
비중 추정의 벌점 계수를 아주 크게 두고 변동이 큰 자료를 넣으면, 최적화기가 출발점을 거의 그대로 돌려주면서 성공이라고 했다. 운영에서 쓰는 계수는 이 조건과 멀다.

이미 알고 있는 실행 가능한 점보다 나쁜 해는 최적해일 수 없다. 그 경우 그 점에서 다시 풀고, 그래도 나쁘면 실패로 돌려주게 했다.

```python
if objective(result.x) > objective(anchor) * (1 + 1e-6):
    result = solve(anchor)
```

정상 수익률 300건은 결과가 그대로였다. 실패 경로를 실제로 지나가는 테스트는 아직 없다. 수정안은 운영에 반영하지 않았다.
