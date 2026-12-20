# VLAN và 802.1Q

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

## Mục tiêu

Phân biệt LAN vật lý với VLAN logic, access port với trunk, và hiểu vì sao VLAN tạo broadcast domain riêng mà vẫn cần routing giữa VLAN.

## Nguồn và phạm vi

- [IEEE 802.1Q-2022 — Bridges and VLAN Bridges](https://standards.ieee.org/ieee/802.1q/10323/), đọc ngày 20-12-2026.
- [IEEE 802.1Q overview](https://www.ieee802.org/1/pages/802.1Q.html), đọc ngày 20-12-2026.

## Ý chính

- VLAN chia một hạ tầng bridge thành các mạng logic riêng.
- VLAN tag mang VLAN identifier trên đường trunk để switch biết frame thuộc broadcast domain nào.
- Access port thường nối end host vào một VLAN. Trunk mang nhiều VLAN giữa các switch hoặc giữa switch và thiết bị định tuyến.
- VLAN cô lập broadcast ở lớp liên kết. Muốn hai VLAN trao đổi, cần thiết bị hoặc interface làm inter-VLAN routing.

## Chuyên đề

- [Mở bài học tương tác](vlan.html)
- [Bảng thuật ngữ](technical-terms.md)
- [Dữ liệu bài học](lesson-data.json)
