# Technical terms — TLS

[Glossary nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **TLS (Transport Layer Security)** | Giao thức bảo vệ giao tiếp client/server chống nghe lén, sửa đổi và giả mạo thông điệp. | [RFC 9846](https://datatracker.ietf.org/doc/html/rfc9846.html) |
| **Handshake** | Giai đoạn thương lượng và thiết lập cryptographic context trước application data. | [RFC 9846](https://datatracker.ietf.org/doc/html/rfc9846.html) |
| **Endpoint** | Một đầu của kết nối TLS, là client hoặc server. | [RFC 9846](https://datatracker.ietf.org/doc/html/rfc9846.html) |
| **Key share** | Dữ liệu giúp hai endpoint thiết lập khóa chung trong TLS 1.3. | [RFC 9846](https://datatracker.ietf.org/doc/html/rfc9846.html) |
| **Certificate** | Bằng chứng khóa công khai gắn với danh tính, được dùng trong profile xác thực endpoint. | [RFC 9846](https://datatracker.ietf.org/doc/html/rfc9846.html) |
| **CertificateVerify** | Thông điệp chứng minh endpoint sở hữu private key tương ứng với certificate. | [RFC 9846](https://datatracker.ietf.org/doc/html/rfc9846.html) |
| **Application data** | Dữ liệu ứng dụng truyền sau khi TLS đã thiết lập traffic keys. | [RFC 9846](https://datatracker.ietf.org/doc/html/rfc9846.html) |
| **0-RTT data** | Dữ liệu gửi sớm khi resumption, giảm độ trễ nhưng cần xem xét replay. | [RFC 9846](https://datatracker.ietf.org/doc/html/rfc9846.html) |
