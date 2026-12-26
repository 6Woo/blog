---
title: "MCP 연동이란: AI 에게 회의록을 찾아 달라고 하기"
folder: "만든 것들/AI 도구"
mood: smile
tags: [노트이어, MCP, AI도구, CS기초]
date: 2026-12-26
---

"지난주 회의에서 뭐로 정했지?" 를 AI 에게 물어보려면 AI 가 내 회의록을 읽을 방법이 있어야 해요. 그 연결 규격 가운데 하나가 **MCP**(Model Context Protocol)예요.

<figure class="flow"><svg viewBox="0 0 360 100" width="100%" role="img" aria-label="질문이 AI 앱과 MCP 서버를 거쳐 회의록에 닿는 흐름"><style>.fd{animation:fd 4.5s linear infinite}@keyframes fd{from{transform:translateX(0)}to{transform:translateX(316px)}}@media(prefers-reduced-motion:reduce){.fd{animation:none}}</style><rect x="2" y="8" width="80" height="50" rx="12" fill="#3b7ddd" fill-opacity=".16" stroke="#3b7ddd" stroke-width="2"/><text x="42" y="38" text-anchor="middle" font-size="13" fill="currentColor">질문</text><rect x="94" y="8" width="80" height="50" rx="12" fill="#3b7ddd" fill-opacity=".16" stroke="#3b7ddd" stroke-width="2"/><text x="134" y="38" text-anchor="middle" font-size="13" fill="currentColor">AI 앱</text><rect x="186" y="8" width="80" height="50" rx="12" fill="#3b7ddd" fill-opacity=".16" stroke="#3b7ddd" stroke-width="2"/><text x="226" y="38" text-anchor="middle" font-size="13" fill="currentColor">MCP 서버</text><rect x="278" y="8" width="80" height="50" rx="12" fill="#3b7ddd" fill-opacity=".16" stroke="#3b7ddd" stroke-width="2"/><text x="318" y="38" text-anchor="middle" font-size="13" fill="currentColor">회의록</text><line x1="22" y1="80" x2="338" y2="80" stroke="#3b7ddd" stroke-width="3" stroke-dasharray="4 6" stroke-linecap="round"/><circle class="fd" cx="22" cy="80" r="9" fill="#3b7ddd"/></svg></figure>

## 구조: 클라이언트와 서버

AI 프로그램이 **클라이언트**, 자료나 기능을 내주는 쪽이 **서버**예요. 둘은 [JSON-RPC 메시지](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports)를 주고받아요. 서버는 자기가 가진 **도구** 목록을 알려 주고, AI 는 필요한 도구를 골라 불러요. 도구 규격은 [MCP 문서](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)에 있어요.

중요한 것은 ==서버가 내준 도구만큼만 AI 가 할 수 있다는 점==이에요. 읽기 도구만 있으면 고치거나 지울 수 없어요. 다만 읽은 내용은 AI 서비스로 전달돼요.

## 노트이어에서는

노트이어(Noteear)는 이 블로그 주인 그누가 직접 만든 맥 앱이에요. 만든 쪽의 소개라는 점을 감안해서 읽어 주세요.

노트이어의 MCP 는 기본이 꺼짐이고, 설정에서 안내를 읽고 동의해야 켜져요. 읽기 전용 도구는 4개예요(목록, 검색, 요약, 회의록).

- 읽는 것: 회의 목록, 요약, 회의록. 그 안의 이름, 제목, 발언 일부도 함께 읽혀요.
- 읽지 않는 것: 받아쓴 글 원문, 녹음, 메모. 면접 기록은 빠져요.
- 읽은 내용은 연결한 AI 서비스로 가고, 노트이어는 그 뒤를 지울 수 없어요.
- 확인한 프로그램은 Claude Code(2.1.335 기준)예요. 다른 프로그램은 확인하지 못했어요.

MCP 를 쓰는 다른 방식이 궁금하면 [MCP 와 코드 모드를 해 본 글](/posts/mcp-code-mode-measured/)도 있어요.

[노트이어 홈페이지](https://noteear.com/?utm_source=blog)
