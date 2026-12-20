# Technical terms — QUIC

[Glossary nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **QUIC connection** | Trạng thái chia sẻ giữa hai endpoint, có handshake, flow control và một tập connection ID. | [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) |
| **QUIC stream** | Byte stream nhẹ, có thứ tự trong một connection; có thể một chiều hoặc hai chiều. | [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) |
| **Connection ID** | Định danh giúp endpoint nhận ra connection khi địa chỉ tầng dưới thay đổi. | [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) |
| **QUIC-TLS handshake** | Handshake TLS được mang trực tiếp bởi QUIC để tạo secret và khóa bảo vệ packet. | [RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html) |
| **Stream multiplexing** | Chạy nhiều stream đồng thời trên một connection và tách việc quản lý dữ liệu của chúng. | [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) |
| **Path migration** | Di chuyển connection sang đường mạng mới mà không nhất thiết tạo connection mới. | [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) |
