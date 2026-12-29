---
title: ".gitignore 에 적었는데 왜 계속 올라갈까"
folder: "공부한 지식"
mood: smile
tags: [git, gitignore, 협업, 보안]
date: 2026-12-30
---

`.env` 를 `.gitignore` 에 적었는데 변경 목록에 계속 나타난다면 이미 추적 중인 파일이에요. 한 장 그림은 [.gitignore 카드](/cs/gitignore/)에 있어요.

## 규칙의 대상

[gitignore 문서](https://git-scm.com/docs/gitignore)는 ==이미 추적 중인 파일에는 영향을 주지 않는다==고 적어요. 규칙은 아직 추적하지 않는 파일을 걸러요.

```
node_modules/
*.log
.env
!keep.log
```

`!` 는 예외예요. 다만 폴더 전체를 제외했다면 그 안의 파일은 예외로 되살릴 수 없어요.

## 이미 올라간 파일 빼기

```bash
git rm --cached .env
git commit -m "stop tracking env"
```

`--cached` 는 내 컴퓨터의 파일은 남기고 추적만 끊어요. 같은 저장소를 받는 다른 사람의 작업 폴더에서는 그 커밋을 받을 때 파일이 지워질 수 있으니 미리 알려요.

## 비밀값이었다면

추적을 끊어도 지난 커밋에는 값이 남아요. 먼저 ==그 키나 비밀번호를 새로 발급해서 옛 값을 못 쓰게 해요.== 기록 정리는 그다음 일이에요.

## 왜 무시되는지 모를 때

`git check-ignore -v 파일이름` 이 어느 파일의 몇 번째 규칙인지 알려 줘요. 내 컴퓨터에서만 무시할 것은 `.git/info/exclude` 에 적어요.
