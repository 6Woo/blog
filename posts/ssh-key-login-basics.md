---
title: "SSH 키 로그인: 공개 키와 개인 키의 역할"
folder: "공부한 지식"
mood: smile
tags: [SSH, 보안, 리눅스, GitHub]
date: 2026-12-29
---

서버나 GitHub 에 접속할 때 SSH 키를 쓰면 비밀번호를 보내지 않아도 돼요. 키는 두 개가 한 쌍이에요. 한 장 그림은 [SSH 키 카드](/cs/ssh-keys/)에 있어요.

## 두 키의 역할

| 키 | 어디에 | 공유 |
|---|---|---|
| 개인 키 | 내 컴퓨터 | 절대 안 해요 |
| 공개 키(.pub) | 서버나 GitHub | 괜찮아요 |

서버는 [`~/.ssh/authorized_keys`](https://man.openbsd.org/ssh.1) 에 적힌 공개 키를 보고, 접속하는 쪽이 짝이 되는 개인 키를 가졌는지 확인해요. ==개인 키 자체는 서버로 가지 않아요.==

## 만들기

```bash
ssh-keygen -t ed25519
```

[GitHub 안내](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)도 Ed25519 를 예로 들어요. 만들 때 passphrase 를 걸면 키 파일이 새 나가도 바로 쓰지 못해요.

## 자주 하는 실수

- `.pub` 이 아닌 파일 내용을 붙여 넣기. 붙이는 것은 공개 키예요.
- 개인 키를 메신저나 저장소에 올리기. 올렸다면 그 키는 버리고 새로 만들어요.
- 처음 접속할 때 나오는 호스트 확인 문구를 읽지 않고 넘기기.
