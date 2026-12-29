---
title: "인코딩, 암호화, 해시: 셋을 섞어 쓰면 안 되는 이유"
folder: "공부한 지식"
mood: smile
tags: [보안, 인코딩, 암호화, 해시]
date: 2026-12-29
---

`aGk=` 를 보고 "암호화됐다" 고 하면 안 돼요. 그건 `hi` 를 Base64 로 바꾼 것이라 누구나 되돌려요. 한 장 그림은 [차이 카드](/cs/hash-encrypt-encode/)에 있어요.

## 목적이 달라요

| 방법 | 목적 | 되돌리기 |
|---|---|---|
| 인코딩 | 전송과 저장에 맞는 형식으로 바꾸기 | 누구나 |
| 암호화 | 내용 숨기기 | 키가 있어야 |
| 해시 | 같은 내용인지 확인하기 | 용도가 아니에요 |

[RFC 4648](https://www.rfc-editor.org/rfc/rfc4648) 도 Base 인코딩은 알아보기 어렵게 보일 뿐 ==계산상의 기밀성을 주지 않는다==고 적어요.

## 비밀번호는 어떻게

[OWASP 비밀번호 저장 안내](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)는 Argon2id, bcrypt, PBKDF2 같은 느린 해시를 쓰고 사용자마다 다른 salt 를 더하라고 해요. SHA-256 처럼 빠른 해시는 비밀번호 저장에 맞지 않아요.

## 파일 확인에는

SHA-256 결과는 16진수 64글자예요. 내려받은 파일의 해시가 배포한 쪽이 적은 값과 같은지 비교하면 전송 중에 바뀌었는지 알 수 있어요.
