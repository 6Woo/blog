---
title: "외워두면 좋은 특별한 IP 주소: 보이면 바로 뜻이 떠올라야 하는 것들"
folder: "네트워크 공부"
mood: smile
tags: [네트워크, IP주소, localhost, 사설IP]
date: 2026-12-28
---

로그에 `10.0.2.2` 가 찍혔을 때 뜻이 바로 떠오르면 문제를 훨씬 빨리 좁혀요. 자주 만나는 특별한 주소를 모았어요. 한 장 그림은 [특별한 IP 주소 카드](/cs/special-ips/)에 있어요.

## 내 컴퓨터를 가리키는 주소

| 주소 | 뜻 |
|---|---|
| 127.0.0.1 | 루프백. 127.0.0.0/8 전체가 내 컴퓨터 안이에요 |
| ::1 | IPv6 의 루프백 |
| 0.0.0.0 | 서버를 이 주소에 열면 모든 인터페이스에서 받아요 |
| 127.0.0.53 | systemd-resolved 가 여는 로컬 DNS 창구 |

==127.0.0.1 에만 연 서버와 0.0.0.0 에 연 서버는 다르게 동작해요.== 앞은 같은 컴퓨터에서만 접속되고, 뒤는 방화벽이 허용하면 다른 기기에서도 접속돼요. ([ip(7) 문서](https://man7.org/linux/man-pages/man7/ip.7.html), [systemd-resolved 문서](https://man7.org/linux/man-pages/man8/systemd-resolved.service.8.html))

## 사설망 세 대역

[RFC 1918](https://www.rfc-editor.org/rfc/rfc1918) 이 정한 사설 주소예요. 인터넷에서 그대로는 닿지 않아요.

| 대역 | 범위 |
|---|---|
| 10.0.0.0/8 | 10.0.0.0 ~ 10.255.255.255 |
| 172.16.0.0/12 | 172.16.0.0 ~ 172.31.255.255 |
| 192.168.0.0/16 | 192.168.0.0 ~ 192.168.255.255 |

172.17.x.x 는 따로 표준이 정한 주소가 아니라 두 번째 대역의 일부예요. Docker 의 [기본 주소 풀](https://docs.docker.com/engine/network/)이 172.17.0.0/16 부터 시작해서 컨테이너에서 자주 보여요. 설정에 따라 달라질 수 있어요.

## 특별한 쓰임

| 주소 | 뜻 |
|---|---|
| 10.0.2.2 | [안드로이드 에뮬레이터](https://developer.android.com/studio/run/emulator-networking-address)에서 개발 PC 의 127.0.0.1 로 가는 별명 |
| 169.254.0.0/16 | [링크 로컬](https://www.rfc-editor.org/rfc/rfc3927). DHCP 로 주소를 못 받은 기기가 스스로 붙이곤 해요 |
| 169.254.169.254 | EC2 [인스턴스 메타데이터](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instancedata-data-retrieval.html)를 조회하는 주소 |
| 0.0.0.0/0 | 모든 IPv4 주소. [라우팅 표](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html)의 기본 경로로 써요. IPv6 는 ::/0 을 따로 적어요 |

내 노트북 주소가 169.254 로 시작한다면 공유기에서 주소를 못 받은 상태일 수 있어요. 와이파이 연결부터 다시 확인해 보세요.

## 공개 DNS

| 주소 | 운영 |
|---|---|
| 8.8.8.8, 8.8.4.4 | [Google Public DNS](https://developers.google.com/speed/public-dns/docs/using) |
| 1.1.1.1, 1.0.0.1 | [Cloudflare 1.1.1.1](https://developers.cloudflare.com/1.1.1.1/) |

이름이 안 풀리는 것 같을 때 DNS 서버를 이 주소로 지정해 비교해 볼 수 있어요. 주소 체계가 궁금하면 [IP 주소와 서브넷 편](/posts/net-02-ip-subnet/)을, 이름이 주소가 되는 과정은 [DNS, DHCP, NAT 편](/posts/net-05-dns-dhcp-nat/)을 보세요.
