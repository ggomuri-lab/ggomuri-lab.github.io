---
id: restore-drill-hidden-paths
project: roundtable
title: 코드만 복사해 빈 폴더에서 복원해 보기
date: 2026-12-28
updated: 2026-12-29
stage: 시스템 구조 점검
verification: Windows에서만 확인
public: yes
---
코드만 빈 폴더에 복사해 설치하고 테스트를 돌렸다. 원본 폴더 접근은 감사 훅으로 막았다. 복원본이 원본 폴더를 읽으려다 걸렸다.

| 문제 | 원본에서 안 보인 이유 |
|---|---|
| 코드와 설정의 고정 경로 | 그 경로에 파일이 있다 |
| 선언하지 않은 패키지(`tzdata`, `onnxruntime`, `tokenizers`) | 이미 설치돼 있다 |
| 다른 프로젝트 DB가 필요한 테스트 | 옆 폴더에 있다 |

복원할 때 경로를 새 위치로 바꾸면 원본 접근은 없어진다. 원본 코드가 환경변수로 경로를 받게 고치는 일은 남아 있다.
