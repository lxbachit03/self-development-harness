# Technical terms — SSH

[Glossary nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **SSH (Secure Shell)** | Giao thức cho remote login và các dịch vụ mạng an toàn trên mạng không tin cậy. | [RFC 4251](https://datatracker.ietf.org/doc/html/rfc4251.html) |
| **Transport layer protocol** | Phần SSH xác thực server và cung cấp confidentiality, integrity cho tunnel. | [RFC 4251](https://datatracker.ietf.org/doc/html/rfc4251.html) |
| **User authentication protocol** | Phần xác thực user phía client sau khi transport đã được thiết lập. | [RFC 4252](https://datatracker.ietf.org/doc/html/rfc4252.html) |
| **Connection protocol** | Phần tạo session, chạy lệnh và mở các channel trên tunnel đã mã hóa. | [RFC 4254](https://datatracker.ietf.org/doc/html/rfc4254.html) |
| **Host key** | Khóa công khai gắn với danh tính server để client kiểm tra đang nói chuyện với đúng host. | [RFC 4251](https://datatracker.ietf.org/doc/html/rfc4251.html) |
| **Channel** | Kênh logic được multiplex trong một SSH connection, như shell hoặc forwarding. | [RFC 4254](https://datatracker.ietf.org/doc/html/rfc4254.html) |
| **Port forwarding** | Chuyển tiếp một kết nối TCP/IP qua channel SSH, không biến toàn bộ thiết bị thành VPN. | [RFC 4254](https://datatracker.ietf.org/doc/html/rfc4254.html) |
