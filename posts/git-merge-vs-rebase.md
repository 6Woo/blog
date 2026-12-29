---
title: "git merge 와 rebase: 같은 결과, 다른 기록"
folder: "공부한 지식"
mood: smile
tags: [git, merge, rebase, 협업]
date: 2026-12-29
---

브랜치에서 일하는 동안 기본 브랜치에도 새 커밋이 쌓여요. 두 갈래를 합치는 방법이 merge 와 rebase 예요. 코드 내용은 비슷하게 나와도 남는 기록이 달라요.

## 차이 한눈에

| 구분 | merge | rebase |
|---|---|---|
| 하는 일 | 두 기록을 잇는 커밋을 만들어요 | 내 커밋을 새 밑동 위에 다시 적용해요 |
| 기록 모양 | 갈라졌다 합쳐진 모양 | 한 줄로 이어진 모양 |
| 기존 커밋 ID | 그대로 | 바뀌어요 |

내 쪽에 새 커밋이 없으면 [merge 는 fast-forward](https://git-scm.com/docs/git-merge) 로 위치만 옮기고 합치는 커밋을 만들지 않아요.

## 지켜야 할 한 가지

[Pro Git 의 rebase 장](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)은 ==내 저장소 밖에 이미 있고 남이 그 위에서 작업했을 수 있는 커밋은 rebase 하지 말라==고 적어요. 커밋 ID 가 바뀌기 때문에 다른 사람의 기록과 어긋나요.

## 충돌이 났을 때

merge 는 `git merge --abort` 로 합치기 전으로 돌아가요. [rebase](https://git-scm.com/docs/git-rebase) 는 파일을 고친 뒤 `git rebase --continue`, 그만두려면 `git rebase --abort` 예요.

## 어느 쪽을 고를까

아직 나만 쓰는 브랜치를 정리할 때는 rebase 가 읽기 편해요. 함께 쓰는 브랜치에는 merge 가 안전해요. 팀에 정해 둔 방식이 있으면 그것을 따라요. 브랜치 운영 방식은 [git 브랜치 전략 카드](/cs/git-branch-strategy/)도 참고해요.
