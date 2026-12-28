---
title: "리눅스 기초 5편: 재부팅하면 내 프로그램도 살아나야 해요, systemd 서비스"
folder: "공부한 지식"
mood: cheer
tags: [리눅스, 입문, systemd, 패키지]
date: 2026-12-28
---

연재: 리눅스 기초 6편 중 5편 / 패키지와 서비스

서버를 재부팅했는데 내 프로그램만 안 떠 있어요. 접속해서 직접 다시 실행하면 되긴 하지만, 새벽에 서버가 혼자 재부팅되면 아침까지 서비스가 죽어 있어요. 터미널에서 `./run.sh` 로 띄운 프로그램은 터미널을 닫으면 같이 끝나고, 재부팅하면 아무도 다시 띄워 주지 않아요.

이걸 맡는 게 서비스 관리자예요. 많은 배포판에서 그 이름은 systemd 이고, 켜고 끄고 상태를 보는 명령이 `systemctl` 이에요. 이 글은 프로그램을 설치하는 법(패키지)과 그 프로그램을 계속 살려 두는 법(서비스)을 한 번에 다뤄요. ==서비스의 약속은 두 줄로 줄어요. 지금 돌고 있는가(start), 재부팅 때 켜지는가(enable).==

[4편](/posts/linux-04-shell-pipe-redirect/)의 파이프는 이 글 끝에서 로그를 읽을 때 바로 써요.

## 패키지 관리자: 설치도 명령 한 줄이에요

리눅스에서는 웹사이트에서 설치 파일을 받아 더블 클릭하는 대신, 배포판이 관리하는 저장소에서 패키지 관리자가 내려받아 설치해요. 배포판마다 도구가 달라요. 이 글은 데비안 계열(우분투 포함)의 `apt` 를 기준으로 하고, `apt(8)` 매뉴얼에서 확인한 것만 적어요. 다른 배포판의 패키지 관리자는 이 글에서 다루지 않아요.

| 하고 싶은 일 | 명령 | 매뉴얼의 설명 |
|---|---|---|
| 패키지 목록 새로 받기 | `apt update` | 설정된 모든 저장소에서 패키지 정보를 내려받아요 |
| 설치된 것 업그레이드 | `apt upgrade` | 설치된 패키지의 새 버전을 설치해요. 필요하면 새 패키지는 설치하지만 기존 패키지를 지우지는 않아요 |
| 설치 | `apt install 이름` | 패키지를 설치해요 |
| 지우기 | `apt remove 이름` | 패키지 데이터는 지우고 수정한 설정 파일은 남겨 둬요 |
| 설정까지 지우기 | `apt purge 이름` | 남은 설정 파일까지 지워요 |
| 이름으로 찾기 | `apt search 단어` | 패키지 목록에서 검색해요 |
| 정보 보기 | `apt show 이름` | 의존성, 크기, 설명 등을 보여 줘요 |

헷갈리기 쉬운 두 가지가 있어요.

- `update` 는 프로그램을 바꾸지 않아요. 최신 목록만 받아요. 실제로 올리는 건 `upgrade` 예요.
- `remove` 는 설정 파일을 남겨요. 매뉴얼은 실수로 지웠을 때 다시 설치하면 이전처럼 동작하도록 남겨 두는 것이라고 설명해요. 깨끗이 지우려면 `purge` 를 써요.

패키지를 설치하거나 지우는 건 시스템 전체를 바꾸는 일이라 보통 관리자 권한이 필요해요. 2편의 `sudo` 를 앞에 붙이는 모양으로 자주 써요. 이 부분은 `apt` 매뉴얼에서 문장으로 확인한 게 아니라 일반적인 사용법이에요.

설치 전에 `apt show 이름` 으로 먼저 보는 습관이 도움이 돼요. 매뉴얼도 패키지를 지우기 전이나 새로 설치할 것을 고를 때 이 정보를 보라고 적어요.

## systemd 가 다루는 단위: 유닛

systemd 는 관리 대상을 유닛(unit)이라고 불러요. `systemd.unit(5)` 매뉴얼에 따르면 유닛 이름은 이름과 종류 접미사(`.service`, `.socket`, `.timer`, `.mount` 등)로 이루어져요. 이 글의 주인공은 프로그램 하나를 돌리는 `.service` 예요.

## systemctl 한 줄 사전

`systemctl(1)` 매뉴얼 기준이에요.

| 명령 | 하는 일 |
|---|---|
| `systemctl status 이름` | 실행 상태와 최근 로그를 같이 보여 줘요 |
| `systemctl start 이름` | 서비스를 지금 시작해요 |
| `systemctl stop 이름` | 서비스를 지금 멈춰요 |
| `systemctl restart 이름` | 멈췄다가 다시 시작해요. 돌고 있지 않았다면 그냥 시작해요 |
| `systemctl reload 이름` | 프로그램에게 자기 설정을 다시 읽게 해요 |
| `systemctl enable 이름` | 부팅 때 시작되도록 설정해요 |
| `systemctl disable 이름` | 그 설정을 되돌려요 |
| `systemctl is-active 이름` | 돌고 있으면 종료 코드 0 |
| `systemctl is-enabled 이름` | 켜져 있으면 종료 코드 0 |
| `systemctl daemon-reload` | systemd 에게 유닛 파일을 다시 읽게 해요 |

### start 와 enable 은 서로 다른 약속이에요

가장 흔한 오해예요. 매뉴얼은 `enable` 이 `[Install]` 섹션에 적힌 대로 심볼릭 링크를 만들 뿐 서비스를 시작하지는 않는다고 명시해요. 지금 시작까지 하려면 `--now` 를 붙이거나 `start` 를 따로 해요.

| 하고 싶은 일 | 명령 |
|---|---|
| 지금만 돌리고 싶다 | `start` |
| 재부팅 때부터 돌리고 싶다 | `enable` |
| 둘 다 | `enable --now` |

`stop` 은 지금 멈출 뿐 부팅 때 켜지는 설정(`enable`)은 건드리지 않아요. 그 설정을 끄려면 `disable` 이에요(`disable --now` 는 멈추기도 해요).

### reload 와 daemon-reload 는 달라요

이름이 비슷하지만 대상이 달라요. `reload` 는 서비스 프로그램의 설정(예: 웹 서버 설정)을 다시 읽게 하는 거예요. 유닛 파일 자체를 고쳤다면 `daemon-reload` 로 systemd 가 그 파일을 다시 읽게 해야 해요. 매뉴얼도 두 명령을 혼동하지 말라고 적어요.

## 내 프로그램을 서비스로 만들기

유닛 파일은 짧은 설정 문서예요. `systemd.service(5)` 매뉴얼의 "Simple service" 예시를 그대로 옮겨요.

```
[Unit]
Description=Foo

[Service]
ExecStart=/usr/sbin/foo-daemon

[Install]
WantedBy=multi-user.target
```

- `[Unit]`: 이 유닛이 무엇인지 설명해요.
- `[Service]`: `ExecStart=` 에 실행할 명령을 써요. 경로는 절대경로(1편)로 적어요.
- `[Install]`: `enable` 할 때 어디에 연결할지 정해요. `WantedBy=` 는 `enable` 이 만드는 링크를 어느 유닛 아래에 둘지 뜻해요(`systemd.unit(5)`). `multi-user.target` 은 예시에 쓰인 이름이에요.

`ExecStart=` 만 있고 `Type=` 을 안 쓰면 `simple` 로 처리돼요(매뉴얼은 조건이 붙은 기본값이라고 적고, 보통은 `Type=exec` 이 더 낫다고도 해요). 매뉴얼은 이때 systemd 가 프로그램이 실행되자마자 시작된 것으로 가정한다고 해요. 프로그램이 스스로 백그라운드로 숨는(fork) 종류라면 `Type=forking` 이 필요하다고도 적어요.

멈출 때도 약속이 있어요. 예시 아래 설명에 따르면 `ExecStop=` 이 없으면 systemd 가 이 서비스에서 시작된 프로세스에 SIGTERM 을 보내고, 시간이 지나도 안 끝나면 SIGKILL 을 보내요. 3편의 15번 다음 9번 순서를 systemd 가 대신 해 주는 거예요. 그래서 프로그램이 SIGTERM 을 받았을 때 정리하고 끝나도록 짜 두면 서비스로 멈출 때도 깔끔해요.

### 죽으면 다시 살리기: Restart=

`Restart=` 의 기본값은 `no` 예요. 매뉴얼은 프로세스가 끝나거나 죽거나 시간 초과가 나면 재시작할지를 정하는 설정이고, 기본값 `no` 는 재시작하지 않는다고 적어요. 값은 `no`, `on-success`, `on-failure`, `on-abnormal`, `on-watchdog`, `on-abort`, `always` 중 하나예요. 이 중 자주 고르는 두 가지만 봐요.

- `on-failure`: 0 이 아닌 종료 코드로 끝났거나 시그널로 죽었을 때(앞에서 본 TERM, HUP, INT, PIPE 로 정상 종료한 경우는 제외), 동작 시간 초과나 watchdog 시간 초과가 났을 때 다시 시작해요.
- `always`: 정상 종료든 비정상이든 시간 초과든 다시 시작해요.

단, 매뉴얼은 `systemctl stop` 이나 그와 같은 systemd 작업으로 멈춘 경우에는 재시작하지 않는다고 해요. 내가 일부러 멈췄는데 되살아나는 일은 없어요.

유닛 파일을 만들고 나면 순서는 이래요.

1. 유닛 파일을 둬요. 관리자가 만든 파일은 보통 `/etc/systemd/system/` 에 둬요. 매뉴얼은 패키지가 설치하는 유닛은 `/usr/lib/systemd/system/` 에 있다고 적어요.
2. `systemctl daemon-reload` 로 읽게 해요.
3. `systemctl enable --now 이름` 으로 켜고 시작해요.
4. `systemctl status 이름` 으로 확인해요.

## 로그 보기: journalctl

`status` 아래쪽에 나오는 최근 로그는 systemd 의 저널(journal)에서 와요. 전체를 보려면 `journalctl(1)` 을 써요. 옵션 없이 치면 접근 가능한 저널을 가장 오래된 항목부터 보여 주고 `less` 로 넘겨 봐요.

| 명령 | 뜻 |
|---|---|
| `journalctl -u 이름` | 그 유닛의 메시지만 |
| `journalctl -u 이름 -n 50` | 최근 50개 항목만 (`-n` 의 기본값은 10) |
| `journalctl -u 이름 -f` | 새 항목이 생길 때마다 이어서 보여 줘요. `Ctrl-C` 로 끝내요 |
| `journalctl -u 이름 -r` | 최신 항목부터 거꾸로 |
| `journalctl -p err` | 우선순위 필터. `0`(emerg)부터 `7`(debug)까지 숫자나 이름으로 지정하고, 하나만 쓰면 그 수준과 더 중요한 수준을 모두 보여 줘요 |

`-f` 는 1편의 `tail -f` 와 같은 감각이에요. 4편의 파이프도 그대로 이어져요. 예를 들어 `journalctl -u 이름 -n 200 | grep -i error` 는 최근 200개 항목에서 `error` 가 들어간 줄만 골라요.

서비스가 안 뜰 때 보는 순서는 이래요. `systemctl status 이름` 으로 상태와 마지막 로그를 보고, 부족하면 `journalctl -u 이름 -e` 로 끝부분까지 가서(`-e` 는 저널 끝으로 바로 이동) 이유를 찾아요.

## 다시 정리해요

| 상황 | 쓰는 것 |
|---|---|
| 프로그램 설치, 삭제 | `apt install`, `apt remove`, `apt purge` |
| 목록 갱신과 업그레이드 | `apt update` 다음 `apt upgrade` |
| 서비스 켜고 끄기 | `systemctl start`, `stop`, `restart` |
| 재부팅 때 자동 시작 | `systemctl enable` (`--now` 를 붙이면 즉시 시작) |
| 상태 확인 | `systemctl status 이름` |
| 유닛 파일을 고쳤을 때 | `systemctl daemon-reload` |
| 죽으면 되살리기 | 유닛 파일에 `Restart=on-failure` |
| 로그 | `journalctl -u 이름 -f` |

다음 마지막 6편은 네트워크 기본이에요. 서비스가 떠 있어도 밖에서 안 보이면 포트와 주소를 봐야 해요.

## 이어 읽기

- 그림 한 장 요약: [리눅스 패키지와 서비스 한 장](/cs/linux-systemd/)
- 이전 편: [리눅스 기초 4편: 로그 6줄을 명령 다섯 개로 접속자 순위로 바꿔요](/posts/linux-04-shell-pipe-redirect/)
- [네트워크 공부 5.6편 실습: 돈 한 푼 안 들이고 맨땅에서 서버 띄우기](/posts/net-05-3-server-from-scratch/): 서버를 띄우는 실습
- [CS 면접 입문: 프로세스와 스레드, 뭐가 다른가요](/posts/cs-interview-process-thread/): 서비스도 결국 프로세스예요

## 근거로 삼은 자료

2026년 12월 28일에 직접 열어 본문과 대조했어요.

- [apt(8)](https://manpages.debian.org/bookworm/apt/apt.8.en.html) (Debian bookworm 게시본): `update`, `upgrade`, `install`, `remove`, `purge`, `search`, `show`
- [systemctl(1)](https://man7.org/linux/man-pages/man1/systemctl.1.html): `status`, `start`, `stop`, `restart`, `reload`, `enable`, `disable`, `is-active`, `is-enabled`, `daemon-reload`, `--now`
- [systemd.service(5)](https://man7.org/linux/man-pages/man5/systemd.service.5.html): 예시 유닛 파일, `Type=`, `ExecStart=`, `Restart=`
- [systemd.unit(5)](https://man7.org/linux/man-pages/man5/systemd.unit.5.html): 유닛 이름, `WantedBy=`
- [journalctl(1)](https://man7.org/linux/man-pages/man1/journalctl.1.html): `-u`, `-n`, `-f`, `-r`, `-p`, `-e`

맥에는 systemd 가 없어서 이 편의 명령은 직접 실행하지 못했어요. 위 매뉴얼의 설명과 예시만 옮겼어요. `/etc/systemd/system/` 이 관리자가 유닛을 두는 곳이라는 설명은 `systemctl(1)` 의 `mask` 설명(로컬에서 만든 유닛이 보통 놓이는 위치)에서 가져왔고, `journalctl -u 이름 -e` 와 `-n 200 | grep` 조합은 옵션 설명을 이어 만든 예시예요. `sudo` 를 붙이는 관례는 매뉴얼에서 확인한 게 아니에요.
