# IPv4 và IPv6

[Mục lục Computer Networking](../../README.md) · [Nhóm IP và routing](../README.md) · [Technical terms](technical-terms.md)

## Mục tiêu

Bạn sẽ phân biệt IPv4 với IPv6, đọc vai trò của địa chỉ nguồn và đích, rồi giải thích host, router, datagram cùng giới hạn của lớp IP.

## Nguồn và phạm vi

IETF RFC 791 và RFC 8200, đọc ngày 20-12-2026. Nội dung tập trung vào datagram, source và destination, host, router, IPv4 header, IPv6 header, address size và Hop Limit.

## Khái niệm chính

- IP chuyển datagram từ source tới destination qua các mạng liên kết và không tự cung cấp reliability hay flow control.
- IPv4 dùng địa chỉ 32-bit. IPv6 mở rộng lên 128-bit và có header cùng extension header riêng.
- Router chuyển packet không dành cho chính nó. Host gửi và nhận packet của mình.

## Thực hành

Vẽ host A, hai router và host B. Ghi source và destination vào packet, đánh dấu từng bước chuyển tiếp và giải thích vì sao IP không bảo đảm dữ liệu đến đủ.

## Học tương tác

Bài tương tác nằm trong [lesson-data.json](lesson-data.json) và [01-ipv4-and-ipv6.html](01-ipv4-and-ipv6.html).

## Ví dụ đối chiếu

Bạn mở ứng dụng trên laptop qua `127.0.0.1`. Nếu nhập địa chỉ này trên điện thoại cùng Wi-Fi, bạn đang hỏi thiết bị nào? Hãy giải thích trước khi xem [RFC 1122 §3.2.1.3](https://www.rfc-editor.org/rfc/rfc1122.html#section-3.2.1.3) và bảng thuật ngữ.

- **Private IPv4 address** — Ba dải dùng riêng là `10.0.0.0/8`, `172.16.0.0/12` và `192.168.0.0/16`. Nhiều mạng riêng có thể dùng lại cùng địa chỉ. [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html)
- **Public IP address** — Địa chỉ được cấp cho định tuyến toàn cầu. Việc một dịch vụ có truy cập được hay không còn phụ thuộc đường đi và chính sách lọc. [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html)
- **Loopback** — Địa chỉ trỏ về chính máy đang chạy ứng dụng. Ví dụ IPv4 `127.0.0.1` và IPv6 `::1`. [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html)
