# DHCP

[Mục lục Computer Networking](../../README.md) · [Nhóm IP và routing](../README.md) · [Technical terms](technical-terms.md)

## Mục tiêu

Bạn sẽ theo dấu DHCP client-server flow, phân biệt address allocation với option cấu hình và hiểu lease, renewal cùng relay.

## Nguồn và phạm vi

IETF RFC 2131 và RFC 2132, đọc ngày 20-12-2026. Nội dung tập trung vào DORA, lease, relay và configuration options của DHCPv4.

## Khái niệm chính

- DHCP truyền host configuration parameters và cấp network address có thể tái sử dụng.
- DHCP dùng client-server model. Discover, Offer, Request và ACK tạo flow khởi tạo phổ biến.
- Lease, renewal và relay quyết định address sống bao lâu và cách client đến server khác network.

## Thực hành

Vẽ client chưa có địa chỉ, DHCP server và một relay. Theo dấu Discover, Offer, Request và ACK, ghi option network configuration và lúc lease được renew.

## Học tương tác

Bài tương tác nằm trong [lesson-data.json](lesson-data.json) và [03-dhcp.html](03-dhcp.html).
