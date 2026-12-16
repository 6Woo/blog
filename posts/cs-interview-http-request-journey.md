---
title: "CS 면접 입문: 주소창에 URL 을 치면 일어나는 일"
folder: "공부한 지식"
mood: cheer
tags: [CS, 면접, 네트워크, HTTP]
date: 2026-12-17
---

"주소창에 URL 을 치고 엔터를 누르면 무슨 일이 일어나나요?" CS 면접에서 자주 나오는 질문이에요. 네트워크, 보안, 브라우저를 한 번에 물을 수 있어서예요. [AI 가 만든 코드를 읽으려면 어떤 CS 가 필요한가](/posts/cs-roadmap-read-ai-code/)의 자가 점검 2번도 같은 질문이었어요. 거기서 막혔다면 이 글이 시작점이에요.

답의 뼈대는 여섯 단계예요. 이름 찾기, 연결, 암호화, 요청과 응답, 캐시, 그리기. 이 글은 `https://example.com/` 을 여는 경우를 따라가고, TCP 위에서 도는 HTTP/1.1 과 HTTP/2 기준으로 적어요.

## 먼저 전체 그림

```
[그림] 엔터를 누른 뒤의 순서

 주소 읽기 : https / example.com / 443 / 경로 "/"
     v
 1. DNS 조회 : example.com 의 IP 주소는?
     v
 2. TCP 연결 : SYN -> SYN+ACK -> ACK
     v
 3. TLS 핸드셰이크 : 서버 확인, 암호화 키 합의
     v
 4. HTTP 요청과 응답 : GET / -> 200 OK 와 HTML
     v
 5. 캐시 : 받은 것을 저장, 다음에는 재사용하거나 재검증
     v
 6. 렌더링 : DOM -> CSSOM -> 렌더 트리 -> 레이아웃 -> 페인트
```

## 0. 주소 읽기

브라우저는 먼저 주소를 조각내요. `https://example.com/` 에서 `https` 는 방식(스킴), `example.com` 은 호스트 이름, `/` 는 경로예요. 포트는 안 적었어요. HTTP 표준인 RFC 9110 은 포트가 비어 있으면 `https` 는 TCP 443번, `http` 는 TCP 80번이 기본이라고 정해 뒀어요.

## 1. DNS 조회: 이름을 주소로

네트워크는 이름이 아니라 IP 주소로 길을 찾아요. 그래서 처음 가는 사이트라면 DNS 조회가 먼저 일어나요.

- PC 는 리졸버(보통 공유기나 통신사가 알려 준 DNS 서버)에게 한 번 물어요.
- 리졸버가 루트, TLD(`com`), 권한 서버 순으로 찾아가 답을 받아 와요.
- 답은 레코드에 붙은 TTL 동안 캐시에 남아요. 그래서 두 번째 방문은 이 단계가 짧아요.
- 질의는 보통 UDP 53번 포트로 나가요. RFC 1035 는 UDP 와 TCP 모두 서버 포트 53을 쓴다고 적어요.

면접에서 한 걸음 더 가려면 이 사실을 붙여요. MDN 설명에 따르면 DNS 조회는 호스트 이름마다 한 번이에요. 페이지가 글꼴, 이미지, 스크립트를 서로 다른 호스트에서 불러오면 그 호스트 수만큼 조회가 더 생겨요.

단계별 그림은 [네트워크 공부 5편: DNS, DHCP, NAT](/posts/net-05-dns-dhcp-nat/)에, A 와 CNAME 같은 레코드 종류는 [네트워크 공부 5.5편: 도메인 레코드 타입](/posts/net-05-2-dns-record-types/)에 있어요.

## 2. TCP 연결: 세 번 오가기

IP 주소를 알았으니 서버 443번 포트와 연결을 열어요. TCP 표준인 RFC 9293 은 연결을 맺는 절차를 3-way 핸드셰이크라고 불러요.

1. 클라이언트가 SYN 을 보내요. "이 순서 번호부터 시작할게요."
2. 서버가 SYN 과 ACK 를 함께 보내요. "받았어요. 저는 이 번호부터예요."
3. 클라이언트가 ACK 로 답해요. "받았어요."

서로의 시작 번호를 확인해야 이후에 빠진 데이터를 알아채고 다시 보낼 수 있어요. 이 단계까지는 아무것도 암호화되지 않았어요.

## 3. TLS 핸드셰이크: 암호화 약속

주소가 `https` 니까 TCP 연결 위에서 TLS 협상을 한 번 더 해요. TLS 1.3 표준인 RFC 8446 은 이 통로가 주는 것을 세 가지로 적어요.

- 인증: 서버가 진짜 그 서버인지 확인해요. 서버 쪽은 항상 인증하고 클라이언트 인증은 선택이에요.
- 기밀성: 연결이 맺어진 뒤의 데이터는 양 끝만 볼 수 있어요.
- 무결성: 중간에서 고치면 들켜요.

오가는 메시지는 이래요. 클라이언트가 ClientHello 를 보내고, 서버가 ServerHello 에 이어 EncryptedExtensions, 인증서(Certificate)와 서명(CertificateVerify), Finished 를 보내요. 클라이언트가 Finished 로 답하면 끝나요. TLS 1.3 에서는 ServerHello 뒤의 핸드셰이크 메시지부터 이미 암호화돼요.

걸리는 시간은 왕복 횟수로 말해요. MDN 에 따르면 전체 핸드셰이크 기준으로 TLS 1.3 은 왕복 한 번, TLS 1.2 는 두 번이에요. TCP 까지 합치면 요청을 보내기 전에 ==TLS 1.3 은 두 번, TLS 1.2 는 세 번== 왕복해요.

HTTP/3 는 길이 달라요. RFC 9114 는 HTTP/3 를 QUIC 위에 HTTP 를 얹은 것이라고 정의하고, 서버는 UDP 포트로 HTTP/3 를 서비스해요. 그래서 2번의 TCP 핸드셰이크가 없어요. 면접에서는 "제 설명은 TCP 기준입니다"라고 범위를 먼저 밝히면 돼요.

## 4. HTTP 요청과 응답

이제 암호화된 통로로 요청이 나가요. MDN 의 HTTP 개요에 따르면 요청은 메서드, 경로, 프로토콜 버전, 헤더, 그리고 필요하면 본문으로 이뤄져요.

```
GET / HTTP/1.1
Host: example.com
Accept: text/html
```

응답은 프로토콜 버전, 상태 코드, 상태 메시지, 헤더, 본문이에요.

```
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Cache-Control: max-age=3600

<!doctype html> ...
```

위 두 덩어리는 모양을 보여 주려고 줄여 쓴 예시예요. 상태 코드는 첫 자리로 뜻이 갈려요.

| 범위 | 뜻 | 예 |
|---|---|---|
| 100번대 | 정보 | 이 글에서는 다루지 않아요 |
| 200번대 | 성공 | 200 OK |
| 300번대 | 리다이렉션 | 301 Moved Permanently, 304 Not Modified |
| 400번대 | 클라이언트 오류 | 404 Not Found |
| 500번대 | 서버 오류 | 500 Internal Server Error |

HTTP 는 상태가 없어요. 같은 연결에서 이어 보낸 두 요청 사이에도 연결 고리가 없다는 뜻이에요. 로그인 상태가 유지되는 건 쿠키가 요청마다 따라가기 때문이에요.

## 5. 캐시: 다시 받지 않기

받은 응답은 저장해 뒀다가 다시 써요. MDN 의 HTTP 캐싱 문서 기준으로 정리하면 이래요.

- 저장하는 곳은 둘이에요. 브라우저처럼 한 사용자에게 묶인 사설 캐시와, 클라이언트와 서버 사이에서 여러 사용자가 함께 쓰는 공유 캐시(프록시, CDN)예요.
- 저장된 응답은 신선(fresh)하거나 오래됨(stale) 둘 중 하나예요. 기준은 나이예요. `Cache-Control: max-age=3600` 이면 만들어진 지 3,600초까지 신선해요.
- 신선한 동안에는 저장된 응답을 그대로 써요. 서버에 묻지 않아요.
- 오래됐다고 바로 버리지 않아요. `If-None-Match`(ETag 값)나 `If-Modified-Since`(시각)를 붙인 조건부 요청으로 서버에 물어봐요. 이걸 재검증이라고 해요.
- 안 바뀌었으면 서버는 본문 없이 `304 Not Modified` 만 보내요. 전송량이 아주 작고, 저장된 응답은 다시 신선해져요. 바뀌었으면 `200 OK` 와 새 내용이 와요.

헷갈리기 쉬운 두 지시어가 있어요.

| 지시어 | 뜻 |
|---|---|
| `no-cache` | 저장은 하되, 다시 쓰기 전에 매번 재검증 |
| `no-store` | 아예 저장하지 않음 |

순서에 대해 하나 덧붙여요. 이 글은 처음 방문을 따라가느라 캐시를 다섯 번째에 뒀어요. 다시 방문할 때는 캐시가 먼저예요. 저장된 응답이 신선하면 요청 자체가 나가지 않으니 1번부터 4번까지를 건너뛰어요.

## 6. 렌더링: 바이트를 화면으로

HTML 이 도착하기 시작하면 브라우저는 다 받기를 기다리지 않고 읽기 시작해요. MDN 은 이 과정을 다섯 걸음으로 설명해요.

1. HTML 을 읽어 DOM 트리를 만들어요. 페이지의 내용 전부가 여기 있어요.
2. CSS 를 읽어 CSSOM 트리를 만들어요. 어떻게 꾸밀지가 여기 있어요.
3. 둘을 합쳐 렌더 트리를 만들어요. 화면에 보이는 것만 들어가요.
4. 레이아웃: 요소마다 크기와 위치를 계산해요.
5. 페인트: 픽셀을 칠해요. 겹치는 층이 있으면 합성(compositing)으로 순서를 맞춰요.

여기서 면접 꼬리 질문이 두 개 나와요.

- CSS 는 렌더링을 막아요. 브라우저는 CSS 를 받아 처리할 때까지 화면을 그리지 않아요.
- `async` 나 `defer` 가 없는 `<script>` 는 HTML 읽기를 멈춰 세워요.

파싱이 멈춰 있는 동안에도 브라우저는 기다리기만 하지 않아요. 프리로드 스캐너가 HTML 을 미리 훑어 CSS, 스크립트, 글꼴 같은 자원을 먼저 요청해요. 그 자원이 다른 호스트에 있으면 1번 DNS 조회부터 다시 시작해요. 한 페이지를 여는 일은 이 여섯 단계가 여러 번 겹쳐 도는 일이에요.

## 직접 재 보기

안전한 읽기 명령 하나로 단계별 시간을 볼 수 있어요.

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} tcp=%{time_connect} tls=%{time_appconnect} ttfb=%{time_starttransfer}\n' https://example.com/
```

제가 2026년 12월 16일에 이 맥에서 세 번 돌린 것 가운데 한 번의 값이에요(curl 8.7.1, 응답은 HTTP/2 200).

| 항목 | 누적 시간 | 여기까지 끝난 단계 |
|---|---|---|
| dns | 0.008초 | 이름 찾기 |
| tcp | 0.041초 | TCP 연결 |
| tls | 0.078초 | TLS 핸드셰이크 |
| ttfb | 0.117초 | 응답 첫 바이트 도착 |

숫자는 시작부터의 누적이에요. 그러니 각 단계에 든 시간은 앞 값을 뺀 차이예요. 이름 찾기가 유독 짧은 건 같은 이름을 방금 조회해서 캐시에 있었기 때문으로 보여요. 세 번 모두 0.002초에서 0.008초 사이였어요. 값은 장소와 회선에 따라 달라지니 순서와 비율만 보세요.

## 면접에서는 이렇게 답해요

30초 안에 뼈대부터 말하고, 면접관이 묻는 단계만 깊게 들어가요.

"브라우저가 주소에서 호스트 이름을 꺼내 DNS 로 IP 주소를 찾습니다. 그 주소의 443번 포트로 TCP 3-way 핸드셰이크를 해서 연결을 열고, 그 위에서 TLS 핸드셰이크로 서버 인증서를 확인하고 암호화 키를 합의합니다. 그다음 HTTP GET 요청을 보내 상태 코드와 HTML 을 받습니다. 브라우저는 HTML 로 DOM 을, CSS 로 CSSOM 을 만들고, 둘을 합친 렌더 트리로 레이아웃과 페인트를 해서 화면을 그립니다. 다시 방문할 때는 캐시가 신선하면 요청을 생략하고, 오래됐으면 조건부 요청으로 재검증합니다."

모르는 단계가 나오면 지어내지 말고 아는 범위를 말하는 쪽이 나아요. "TCP 기준으로만 공부했고 HTTP/3 는 QUIC 을 쓴다는 것까지 압니다"처럼요.

## 함께 읽기

- [네트워크 공부 1편: OSI 7계층과 TCP/IP](/posts/net-01-osi-tcpip/): 이 여섯 단계가 계층으로는 어디인지, 헤더를 입고 벗는 이야기
- [네트워크 공부 5편: DNS, DHCP, NAT](/posts/net-05-dns-dhcp-nat/): 재귀 질의와 반복 질의, `dig` 출력 읽기
- [네트워크 공부 5.5편: 도메인 레코드 타입](/posts/net-05-2-dns-record-types/): A, AAAA, CNAME 을 비롯한 열 가지
- [AI 가 만든 코드를 읽으려면 어떤 CS 가 필요한가](/posts/cs-roadmap-read-ai-code/): 이 주제가 12주 순서에서 어디에 놓이는지
- 그림 카드: [DNS](/cs/dns/), [TCP 핸드셰이크](/cs/tcp-handshake/), [HTTPS 와 TLS](/cs/https-tls/), [캐싱](/cs/caching/), [HTTP 메서드](/cs/http-methods/)

## 확인 문제

소리 내어 답해 보세요. 면접은 말로 하니까요.

1. `https://example.com/` 처럼 포트를 적지 않았을 때 브라우저는 몇 번 포트로 연결하나요? `http` 였다면요?
2. TCP 3-way 핸드셰이크에서 오가는 세 가지를 순서대로 말하고, TLS 핸드셰이크와 무엇이 다른지 한 문장으로 설명해 보세요.
3. 새 TCP 연결에서 TLS 1.3 전체 핸드셰이크를 한다면, 브라우저가 HTTP 요청을 보내기 전에 서버와 몇 번 왕복하나요?
4. `Cache-Control: no-cache` 와 `no-store` 의 차이는 무엇인가요? 서버가 `304 Not Modified` 를 보내는 건 어떤 경우인가요?
5. 페이지 맨 위에 `async` 도 `defer` 도 없는 `<script>` 가 있으면 화면이 늦게 뜨는 이유는 무엇인가요?

## 정답과 해설

1. `https` 는 TCP 443번, `http` 는 TCP 80번이에요. RFC 9110 이 포트가 비어 있을 때의 기본값으로 정해 둔 값이에요.
2. SYN, SYN+ACK, ACK 예요. TCP 핸드셰이크는 서로의 순서 번호를 맞춰 연결을 여는 절차이고, TLS 핸드셰이크는 그 연결 위에서 서버를 인증하고 암호화 키를 합의하는 별도 절차예요. TCP 연결이 열렸다고 암호화된 건 아니에요.
3. 두 번이에요. TCP 핸드셰이크에 한 번, TLS 1.3 에 한 번이에요. TLS 1.2 였다면 세 번이에요.
4. `no-cache` 는 저장은 하지만 다시 쓰기 전에 반드시 재검증하라는 뜻이고, `no-store` 는 저장 자체를 하지 말라는 뜻이에요. `304` 는 캐시가 조건부 요청(`If-None-Match` 나 `If-Modified-Since`)으로 물었는데 내용이 바뀌지 않았을 때 와요. 본문이 없어서 가볍고, 저장해 둔 응답을 계속 써요.
5. 그런 스크립트는 HTML 파싱을 멈추기 때문이에요. 스크립트를 받아 실행할 때까지 그 아래 HTML 로 DOM 을 만드는 일이 밀려요. 그래서 `defer` 나 `async` 속성이 있는지가 꼬리 질문으로 이어져요.

## 근거로 삼은 자료

- MDN [Populating the page: how browsers work](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work): 전체 순서, 왕복 횟수, 프리로드 스캐너
- MDN [Critical rendering path](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Critical_rendering_path): DOM, CSSOM, 렌더 트리, 레이아웃, 페인트
- MDN [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview): 요청과 응답의 구성, 무상태
- MDN [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching): 신선과 오래됨, 재검증, `no-cache` 와 `no-store`
- MDN [HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status): 상태 코드 다섯 범위
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)(HTTP 의미 규칙, 기본 포트), [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111)(HTTP 캐싱), [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293)(TCP), [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446)(TLS 1.3), [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035)(DNS), [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114)(HTTP/3)
