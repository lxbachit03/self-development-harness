# Technical terms — WebSocket và Server-Sent Events

[Thuật ngữ nhóm](../technical-terms.md) · [glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **WebSocket** | Giao thức hai chiều trên TCP, gồm opening handshake rồi message framing để client và server trao đổi liên tục. | [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455.html) |
| **Opening handshake** | HTTP Upgrade request/response dùng để thương lượng chuyển từ HTTP sang WebSocket. | [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455.html) |
| **Frame** | Đơn vị mang dữ liệu hoặc tín hiệu điều khiển trong WebSocket message. | [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455.html) |
| **Masking** | Cơ chế bắt buộc với frame từ client tới server để tránh việc intermediary diễn giải nhầm dữ liệu. | [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455.html) |
| **SSE (Server-Sent Events)** | Cơ chế server đẩy event một chiều tới trang web qua một HTTP stream. | [WHATWG HTML](https://html.spec.whatwg.org/multipage/server-sent-events.html) |
| **EventSource** | Web API mở và quản lý một kết nối SSE, phát event cho mã JavaScript của trang. | [WHATWG HTML](https://html.spec.whatwg.org/multipage/server-sent-events.html) |
| **text/event-stream** | MIME type của luồng SSE, trong đó dữ liệu được phân tách thành các event text. | [WHATWG HTML](https://html.spec.whatwg.org/multipage/server-sent-events.html) |
| **Reconnection** | Việc EventSource thử kết nối lại sau khi stream đóng, trừ khi server chỉ thị dừng. | [WHATWG HTML](https://html.spec.whatwg.org/multipage/server-sent-events.html) |
| **ws / wss** | Hai URI scheme cho WebSocket, trong đó wss chạy qua TLS. | [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455.html) |
