---
id: audit-hook-misses-curl
project: financial_data
title: Python 감사 훅으로는 yfinance 통신이 막히지 않는다
date: 2026-12-28
updated: 2026-12-29
stage: 방법의 한계
verification: 차단한 상태에서 81행 수집
public: yes
---
수집 실패 후 복구를 시험하려고 `sys.addaudithook`으로 `socket.connect`를 막고 수집기를 실행했는데 81행이 들어왔다.

`yfinance`는 curl 기반 C 확장으로 통신해서 Python 감사 훅에 잡히지 않는다. 막으려면 방화벽 규칙이나 격리 VM, 컨테이너가 필요하다.

이 때문에 실패·복구 시험은 아직 실행하지 못한 상태다.
