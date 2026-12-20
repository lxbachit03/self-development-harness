# Technical terms — TCP connection lifecycle

[Glossary nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **TCP connection** | Trạng thái logic giữa hai TCP endpoint, có sequence number và state riêng để truyền byte stream. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) |
| **SYN** | Segment control dùng để bắt đầu đồng bộ sequence number khi mở kết nối. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) |
| **ACK** | Xác nhận sequence number hoặc dữ liệu đã nhận theo quy tắc của TCP. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) |
| **FIN** | Tín hiệu một phía không còn byte để gửi và bắt đầu đóng hướng truyền của mình. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) |
| **RST** | Reset bất thường một connection thay vì đóng theo quy trình bình thường. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) |
| **TIME-WAIT** | Trạng thái chờ sau khi đóng để ACK cuối có thể được lặp lại và segment cũ hết hiệu lực. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) |
