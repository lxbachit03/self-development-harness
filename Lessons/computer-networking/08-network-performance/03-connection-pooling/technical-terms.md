# Technical terms — Connection pooling

Giải thích thuật ngữ trong ngữ cảnh chương này. Xem [glossary toàn khóa](../../technical-terms.md) để tra cứu xuyên suốt lộ trình.

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **Connection pool** | Nhóm connection được caller quản lý để request mượn và trả lại. | [RFC/source](https://www.rfc-editor.org/rfc/rfc9112.html) |
| **Persistent connection** | Connection HTTP được giữ lại để phục vụ nhiều request/response. | [RFC/source](https://www.rfc-editor.org/rfc/rfc9112.html) |
| **Stream** | Luồng hai chiều độc lập trong một HTTP/2 connection. | [RFC/source](https://www.rfc-editor.org/rfc/rfc9113.html) |
| **Multiplexing** | Nhiều stream cùng được truyền trên một connection HTTP/2. | [RFC/source](https://www.rfc-editor.org/rfc/rfc9113.html) |
| **Pool exhaustion** | Trạng thái không còn connection rảnh cho request mới. | [RFC/source](https://www.rfc-editor.org/rfc/rfc9112.html) |
