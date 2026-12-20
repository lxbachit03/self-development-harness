# WebSocket và Server-Sent Events

[Mở bài tương tác](websocket-and-sse.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Chọn đúng cơ chế cho dữ liệu thời gian thực bằng cách phân biệt WebSocket hai chiều với Server-Sent Events một chiều, và lần theo handshake, framing, reconnect cùng ranh giới bảo mật.

## Nguồn và phạm vi

- [RFC 6455 — The WebSocket Protocol](https://www.rfc-editor.org/rfc/rfc6455.html), đọc ngày 20-12-2026.
- [WHATWG HTML — Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html), đọc ngày 20-12-2026.
- [MDN — Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events.), đọc ngày 20-12-2026.

## Luồng học

1. WebSocket bắt đầu bằng HTTP Upgrade rồi chuyển sang kết nối hai chiều với message frames trên TCP.
2. Client phải mask frame gửi tới server; server không mask frame gửi tới client.
3. SSE dùng EventSource và HTTP stream text/event-stream để server đẩy event một chiều.
4. EventSource tự reconnect khi kết nối đóng, còn ứng dụng phải thiết kế xác thực, giới hạn kết nối và xử lý mất trạng thái.

## Hãy tự nhớ

Một dashboard chỉ cần server gửi số liệu mới xuống trình duyệt. Một người đề xuất WebSocket vì “real-time luôn cần hai chiều”. Hãy so sánh hướng dữ liệu, khả năng reconnect và chi phí vận hành trước khi chọn.

## Thực hành 45 phút

Vẽ handshake WebSocket từ HTTP GET tới 101 Switching Protocols, rồi vẽ một kết nối SSE với EventSource và text/event-stream. Ghi mũi tên dữ liệu ở mỗi sơ đồ.

## Hoàn tất khi

Bạn chọn được WebSocket hoặc SSE cho một tình huống, giải thích được lý do, và chỉ ra một rủi ro khi proxy, timeout hoặc reconnect xuất hiện.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

[Quay lại nhóm](../README.md)
