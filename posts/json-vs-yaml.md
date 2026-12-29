---
title: "JSON 과 YAML: 설정 파일에서 자주 틀리는 것들"
folder: "공부한 지식"
mood: smile
tags: [JSON, YAML, 설정]
date: 2026-12-30
---

설정 파일을 고쳤는데 프로그램이 안 뜨면 쉼표 하나나 공백 한 칸이 원인일 때가 많아요. 자주 만나는 두 형식을 비교해요. 한 장 그림은 [JSON 과 YAML 카드](/cs/yaml-json/)에 있어요.

## 같은 내용

```
{"name": "app", "ports": [80, 443]}
```

```yaml
name: app
ports:
  - 80
  - 443
```

## JSON

[RFC 8259](https://www.rfc-editor.org/rfc/rfc8259) 문법에서 문자열은 큰따옴표로 감싸고, `true` `false` `null` 은 소문자예요. 주석 문법이 없고 마지막 항목 뒤 쉼표도 허용하지 않아요.

## YAML

[YAML 1.2 명세](https://yaml.org/spec/1.2.2/)는 들여쓰기에 ==탭 문자를 쓰면 안 된다==고 적어요. 1.2 는 JSON 을 그대로 품는 것을 목표로 만들었어요.

## yes 와 no 의 함정

[YAML 1.1 의 참 거짓 정의](https://yaml.org/type/bool.html)에는 `yes` `no` `on` `off` 가 들어 있어요. 이 규칙을 따르는 도구에서는 국가 코드 `NO` 를 적었는데 거짓으로 읽힐 수 있어요. ==글자로 읽혀야 하는 값은 따옴표로 감싸요.==

```yaml
country: "NO"
version: "1.10"
```

`1.10` 도 따옴표가 없으면 숫자 1.1 이 돼요. 버전 번호를 읽는 법은 [버전 번호 글](/posts/semantic-versioning/)에 있어요.
