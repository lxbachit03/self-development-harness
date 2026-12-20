# Ethernet và MAC address

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

## Mục tiêu

Giải thích được Ethernet đưa một frame qua LAN như thế nào, MAC address dùng để nhận diện interface ra sao, và switch học bảng MAC để chuyển frame.

## Nguồn và phạm vi

- [IEEE 802.3 — Ethernet](https://standards.ieee.org/ieee/802.3/10422/), đọc ngày 20-12-2026.
- [RFC 894 — IP Datagrams over Ethernet](https://www.rfc-editor.org/info/rfc894/), đọc ngày 20-12-2026.

## Ý chính

- Ethernet mô tả cả phần MAC và physical cho LAN có dây. Frame chứa địa chỉ MAC nguồn, MAC đích, loại payload và kiểm tra lỗi.
- MAC address thuộc interface trong LAN. Nó phục vụ một liên kết cục bộ, còn IP address phục vụ việc định tuyến giữa các mạng.
- Switch quan sát MAC nguồn để học interface, rồi dùng MAC đích để chuyển frame trong LAN. Nếu chưa biết đích, switch có thể flood trong broadcast domain.
- IP datagram được đóng gói trong Ethernet frame. Mỗi hop có thể có frame mới dù packet vẫn giữ đích lớp mạng.

## Chuyên đề

- [Mở bài học tương tác](ethernet-and-mac.html)
- [Bảng thuật ngữ](technical-terms.md)
- [Dữ liệu bài học](lesson-data.json)
