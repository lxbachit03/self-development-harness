# Technical terms — IPv4 và IPv6

[Quay lại nhóm](../README.md) · [Technical terms toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **IPv4 (Internet Protocol version 4)** | Giao thức IP dùng địa chỉ 32-bit để chuyển datagram giữa source và destination. | [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) |
| **IPv6 (Internet Protocol version 6)** | Phiên bản IP dùng địa chỉ 128-bit, header mới và extension headers. | [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) |
| **Datagram** | Khối dữ liệu IP được chuyển qua mạng mà IP không tự bảo đảm reliability end-to-end. | [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) |
| **Host** | Node không làm vai trò router trong mô hình IPv6. | [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) |
| **Router** | Node chuyển tiếp packet không dành cho chính nó qua các link tiếp theo. | [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) |
| **Hop Limit** | Trường IPv6 giảm ở mỗi node forwarding để giới hạn lifetime của packet. | [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) |
| **Private IPv4 address** | Ba dải dùng riêng là `10.0.0.0/8`, `172.16.0.0/12` và `192.168.0.0/16`. Nhiều mạng riêng có thể dùng lại cùng địa chỉ. | [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html) |
| **Public IP address** | Địa chỉ được cấp cho định tuyến toàn cầu. Việc một dịch vụ có truy cập được hay không còn phụ thuộc đường đi và chính sách lọc. | [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html) |
| **Loopback** | Địa chỉ trỏ về chính máy đang chạy ứng dụng. Ví dụ IPv4 `127.0.0.1` và IPv6 `::1`. | [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html) |
