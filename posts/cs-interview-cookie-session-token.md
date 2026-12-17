---
title: "CS 면접 입문: 쿠키, 세션, 토큰은 뭐가 달라요"
folder: "공부한 지식"
mood: cheer
tags: [CS, 면접, HTTP, 인증, 보안]
date: 2026-12-17
---

"쿠키, 세션, 토큰의 차이를 설명해 보세요." [CS 면접 입문: 주소창에 URL 을 치면 일어나는 일](/posts/cs-interview-http-request-journey/)의 4단계에서 HTTP 는 상태가 없다고 적었어요. 이 글은 그 한 줄에서 이어져요. 서버가 방금 그 사람을 어떻게 다시 알아보는지예요.

## 출발점: HTTP 는 기억하지 않아요

MDN 은 HTTP 가 기본적으로 무상태이고, 쿠키가 상태를 기억하게 해 준다고 설명해요. 쓰임새는 세 가지로 적어요. 세션 관리(로그인 상태, 장바구니), 개인화(언어, 테마), 추적이에요.

셋은 같은 층의 선택지가 아니에요. 쿠키는 브라우저가 값을 보관하고 실어 보내는 수단이고, 세션과 토큰은 그 값에 무엇을 담느냐의 차이예요.

## 쿠키: 브라우저가 대신 들고 다니는 값

서버가 응답에 `Set-Cookie` 헤더를 넣으면 브라우저가 저장해 두었다가 이후 요청의 `Cookie` 헤더에 붙여 보내요.

```
Set-Cookie: sid=FAKE-0000; Max-Age=3600; Path=/; Secure; HttpOnly; SameSite=Lax
```

`FAKE-0000` 은 설명용 가짜 값이에요. 속성의 뜻은 MDN 의 Set-Cookie 문서 기준이에요.

| 속성 | 뜻 |
|---|---|
| `Max-Age` | 만료까지 남은 초. 0 이하면 바로 만료. `Expires` 와 같이 있으면 `Max-Age` 가 우선 |
| `Secure` | `https:` 요청에만 실어 보냄(localhost 예외) |
| `HttpOnly` | 자바스크립트(`Document.cookie`)가 읽지 못함 |
| `SameSite` | 다른 사이트에서 시작된 요청에 쿠키를 실을지. `Strict`, `Lax`, `None` |

- `Max-Age` 도 `Expires` 도 없으면 세션 쿠키예요. 브라우저가 현재 세션이 끝났다고 볼 때 지워져요.
- `HttpOnly` 쿠키도 같은 출처로 가는 `fetch()` 요청에는 그대로 실려요. MDN 의 표현은 XSS 공격을 "완화"한다예요.
- `Lax` 는 같은 사이트 요청과, 주소창이 바뀌는 최상위 이동이면서 안전한 메서드인 교차 사이트 요청에만 실어요. `None` 은 `Secure` 가 함께 있어야 해요.
- `SameSite` 를 안 적었을 때 `Lax` 로 다루는 건 MDN 표현으로 "일부 브라우저"예요.

## 서버 세션: 쿠키에는 번호표만

세션 방식은 사용자 정보를 서버에 두고, 쿠키에는 그 정보를 찾는 세션 ID 만 넣어요.

```
[그림] 세션 방식
 로그인 성공 -> 서버가 세션 저장소에 { ID: 사용자 정보 } 기록
            -> Set-Cookie 로 ID 만 전달
 다음 요청   -> Cookie 의 ID 로 저장소 조회 -> 누구인지 확인
```

OWASP 의 Session Management Cheat Sheet 는 세션 ID 값 자체에는 의미가 없어야 하고, 뜻과 사용자 데이터는 서버 쪽에 두라고 적어요. 로그인처럼 권한 수준이 바뀌면 세션 ID 를 새로 발급하라고도 해요. MDN 도 세션 고정 공격을 막는 데 도움이 된다며 같은 내용을 안내해요.

서버가 기록을 지우면 그 ID 는 곧바로 쓸모없어져요. 대신 요청마다 저장소를 조회하고, 서버가 여러 대면 저장소를 함께 봐야 해요.

## 토큰: 내용과 서명을 통째로

토큰 방식은 사용자 정보를 토큰 안에 담아 클라이언트에 맡겨요. 대표 형식이 JWT 예요. RFC 7519 는 JWT 를 두 당사자 사이에 클레임을 전달하는, 작고 URL 에 안전한 표현이라고 정의해요. 서명된 JWT 는 점으로 나뉜 세 부분이에요.

```
<헤더>.<페이로드>.<서명>

헤더     {"typ":"JWT","alg":"HS256"}
페이로드 {"sub":"user-0000","exp":1300819380}
```

위 값은 모양만 보여 주는 가짜 예시예요.

- 헤더: 토큰 종류와 서명 알고리즘
- 페이로드: 클레임. `exp` 는 만료 시각이고, 이 시각부터는 받아들이면 안 돼요.
- 서명: 헤더와 페이로드를 키로 계산한 값. 내용이 바뀌면 검증에서 드러나요.

==서명은 암호화가 아니에요.== RFC 7519 는 각 부분이 base64url 로 인코딩된 값이라고 적어요. 인코딩은 되돌릴 수 있으니 서명만 된 JWT 의 페이로드는 받은 쪽이 읽을 수 있어요. RFC 12절은 민감한 정보를 JWT 에서 빼는 것이 가장 단순한 방법이라고 해요.

서버는 서명과 `exp` 만 확인하면 되니 저장소 조회가 없어요. 대신 발급한 토큰을 만료 전에 무르려면 별도 장치가 필요해요. 이 대목은 표준 문구가 아니라 구조에서 따라 나오는 성질이에요.

| | 서버 세션 | 토큰(JWT) |
|---|---|---|
| 클라이언트가 가진 것 | 뜻 없는 ID | 내용과 서명 |
| 사용자 정보 위치 | 서버 저장소 | 토큰 안 |
| 요청마다 서버가 하는 일 | 저장소 조회 | 서명과 만료 검증 |
| 즉시 무효화 | 서버 기록 삭제 | 별도 장치 필요 |

## 어디에 둘까: XSS 와 CSRF

- XSS: 공격자의 스크립트가 내 사이트 안에서 실행되는 것. 자바스크립트가 읽을 수 있는 값이 넘어가요.
- CSRF: OWASP 정의로, 다른 사이트가 로그인된 사용자의 브라우저를 속여 신뢰하는 사이트에 원치 않는 동작을 하게 만드는 공격이에요. 쿠키는 브라우저가 알아서 붙이기 때문에 생겨요.

OWASP 는 인증 토큰, 세션 ID, JWT 를 localStorage 와 sessionStorage 에 두지 말라고 권고해요. 그 출처에서 도는 모든 자바스크립트가 읽을 수 있어서예요. 대안으로 `HttpOnly; Secure; SameSite` 속성을 붙인 쿠키를 들어요(문서는 `Strict` 를 선호한다고 적어요).

쿠키에 두면 CSRF 가 남아요. OWASP 는 `SameSite` 를 심층 방어로는 쓸모 있지만 대부분의 배포에서 제대로 된 CSRF 방어를 대신하지 못한다고 적고, XSS 가 모든 CSRF 완화 기법을 무력화할 수 있다고 경고해요. 어느 자리도 하나로 끝나지 않으니, 면접에서도 "이렇게 하면 안전합니다"보다 "이 위험이 남습니다"로 말하는 편이 정확해요.

## 면접에서는 이렇게 답해요

"HTTP 는 무상태라서 서버가 요청만으로는 사용자를 구분하지 못합니다. 쿠키는 서버가 Set-Cookie 로 준 값을 브라우저가 이후 요청마다 보내는 수단입니다. 세션은 사용자 정보를 서버에 두고 쿠키로는 세션 ID 만 주고받는 방식이고, 토큰은 정보와 서명을 토큰에 담아 서버가 서명과 만료만 검증하는 방식입니다. JWT 의 서명은 내용이 바뀌었는지 확인하는 용도이지 암호화가 아니라서 페이로드에 민감한 정보를 넣지 않습니다. 세션은 즉시 무효화가 쉽고, 토큰은 저장소 조회가 없는 대신 만료 전 무효화에 추가 장치가 필요합니다."

## 함께 읽기

- [로그인이 전부 400이 된 이유는 Referrer-Policy였어요](/posts/referrer-policy-origin-null/): CSRF 방어로 `Origin` 을 확인하다 생긴 일
- [데스크톱 앱 OAuth 로그인은 이렇게 돌아가요: 루프백, PKCE, 7일 만료](/posts/oauth-desktop-loopback/): 토큰을 발급받는 쪽의 흐름
- [CS 면접 입문: 프로세스와 스레드, 뭐가 다른가요](/posts/cs-interview-process-thread/): 같은 시리즈의 운영체제 편
- [DB 공부 6편: 인덱스, 책 뒤의 색인과 같은 이야기](/posts/db-06-index/): 조회가 빨라지는 원리
- 그림 카드: [쿠키 vs 세션](/cs/cookie-session/), [JWT 란?](/cs/jwt/)

## 근거로 삼은 자료

아래 문서는 모두 2026년 12월 17일에 직접 열어 본문과 대조했어요.

- MDN [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies): 무상태, 세 가지 쓰임새, 세션 쿠키, 로그인 시 재발급
- MDN [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie): 속성별 정의
- [RFC 6265](https://www.rfc-editor.org/rfc/rfc6265): 현재 발행된 쿠키 표준(2011년 4월). `SameSite` 는 여기에 없어요.
- [draft-ietf-httpbis-rfc6265bis](https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/): RFC 6265 를 대체하려는 초안. 확인한 날 22판이었고 IESG 상태는 "RFC Ed Queue", RFC 번호는 아직 없었어요.
- [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519): JWT 정의, base64url 인코딩, `exp`, 12절
- OWASP [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html): 세션 ID, 재발급, 웹 스토리지 권고
- OWASP [CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html): CSRF 정의, `SameSite` 의 한계, XSS 경고
