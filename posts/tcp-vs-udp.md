---
title: "TCP 와 UDP: 확실하게 보낼까, 가볍게 보낼까"
folder: "네트워크 공부"
mood: smile
tags: [네트워크, TCP, UDP]
date: 2026-12-30
---

인터넷으로 데이터를 보내는 대표적인 두 방법이 TCP 와 UDP 예요. 차이는 빠진 것을 누가 챙기느냐예요. 한 장 그림은 [TCP 와 UDP 카드](/cs/tcp-udp/)에 있어요.

## 비교

| 구분 | TCP | UDP |
|---|---|---|
| 연결 | 먼저 맺어요 | 없이 바로 보내요 |
| 도착 | 빠지면 다시 보내요 | 보장하지 않아요 |
| 순서 | 지켜요 | 지키지 않아요 |

[TCP 명세(RFC 9293)](https://www.rfc-editor.org/rfc/rfc9293)는 TCP 를 신뢰할 수 있고 순서를 지키는 바이트 흐름 서비스라고 적어요. [UDP 명세(RFC 768)](https://www.rfc-editor.org/rfc/rfc768)는 ==전달과 중복 방지를 보장하지 않는다==고 적어요.

## 연결 맺기

TCP 는 SYN, SYN-ACK, ACK 세 번을 주고받은 뒤 데이터를 보내요. 과정을 더 보려면 [TCP 핸드셰이크 카드](/cs/tcp-handshake/)를 보세요.

## 어디에 쓰나

웹 페이지(HTTP/1.1, HTTP/2)와 SSH 는 TCP 를 써요. DNS 질의와 실시간 음성은 UDP 를 많이 써요. ==UDP 라고 해서 늘 허술한 건 아니에요.== [QUIC](https://www.rfc-editor.org/rfc/rfc9000)은 UDP 위에서 재전송과 순서 처리를 직접 해요. HTTP/3 가 QUIC 을 써요.
