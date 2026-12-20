# ARP — ánh xạ IP sang MAC

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

## Mục tiêu

Giải thích được khi nào host cần ARP, request và reply đi qua LAN ra sao, và vì sao ARP cache có thể cũ hoặc nguy hiểm.

## Nguồn và phạm vi

- [RFC 826 — Address Resolution Protocol](https://www.rfc-editor.org/info/rfc826/), đọc ngày 20-12-2026.
- [RFC 5227 — IPv4 Address Conflict Detection](https://www.rfc-editor.org/info/rfc5227/), đọc ngày 20-12-2026.

## Ý chính

- ARP tìm Ethernet address tương ứng với protocol address trong cùng phạm vi Ethernet.
- Host có thể broadcast request hỏi ai giữ protocol address, rồi nhận reply chứa MAC address.
- ARP mapping được giữ trong bảng tạm. Entry cũ cần được làm mới hoặc xóa khi không còn đúng.
- ARP chỉ giải quyết next hop trên liên kết cục bộ. Nó không tìm MAC của máy ở xa qua toàn Internet.

## Chuyên đề

- [Mở bài học tương tác](arp.html)
- [Bảng thuật ngữ](technical-terms.md)
- [Dữ liệu bài học](lesson-data.json)
