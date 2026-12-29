---
title: "환경 변수와 .env: 코드에 값을 박아 두지 않는 법"
folder: "공부한 지식"
mood: smile
tags: [환경변수, 설정, 보안, 터미널]
date: 2026-12-30
---

개발 컴퓨터와 서버에서 데이터베이스 주소가 다른데 코드에 직접 적어 두면 배포할 때마다 고쳐야 해요. 값을 코드 밖에서 넣는 방법이 환경 변수예요. 한 장 그림은 [환경 변수 카드](/cs/env-variables/)에 있어요.

## 환경 변수란

프로세스가 갖고 있는 이름과 값의 쌍이에요. ==자식 프로세스는 부모의 값을 복사해 받아요.== 그래서 터미널에서 `export` 한 값을 거기서 실행한 프로그램이 읽어요. 형식은 [POSIX 문서](https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap08.html)에 정리돼 있어요.

```bash
export APP_ENV=dev
printenv APP_ENV        # dev
APP_ENV=test npm test   # 이번 명령에만 적용
```

## .env 파일

`.env` 는 운영체제가 자동으로 읽는 파일이 아니에요. 프레임워크나 라이브러리, 실행 도구가 읽어서 환경 변수로 넣어 줘요. 어떤 도구가 읽는지 모르면 값이 비어 있는 이유를 찾기 어려워요.

## 지킬 것

- 비밀값이 든 `.env` 는 `.gitignore` 에 넣어요. 방법은 [.gitignore 글](/posts/gitignore-basics/)에 있어요.
- 필요한 이름은 값 없이 `.env.example` 에 적어 두면 처음 받는 사람이 헤매지 않아요.
- 화면에서 도는 코드에 들어간 값은 누구나 볼 수 있어요. 예를 들어 [Vite 는 `VITE_` 로 시작하는 값을 클라이언트 코드에 노출해요](https://vite.dev/guide/env-and-mode).

설정을 환경 변수에 두자는 원칙은 [The Twelve-Factor App](https://12factor.net/config)에서도 볼 수 있어요.
