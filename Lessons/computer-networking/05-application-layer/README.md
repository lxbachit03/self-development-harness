# Giao thức ứng dụng

[Toàn khóa](../README.md) · [Thuật ngữ nhóm](technical-terms.md)

Lần theo một URL từ truy vấn DNS đến phản hồi và chọn cách cập nhật dữ liệu thời gian thực.

- [Tên miền và DNS](01-dns/README.md) · [Bài tương tác](01-dns/01-dns.html)
- [DNS deep dive — resolver, delegation và cache](02-dns-deep-dive/README.md) · [Bài tương tác](02-dns-deep-dive/dns-deep-dive.html)
- [HTTP/HTTPS: request, response và TLS](03-http-https/README.md) · [Bài tương tác](03-http-https/03-http-https.html)
- [HTTP evolution — từ HTTP/1.1 tới HTTP/3](04-http-evolution/README.md) · [Bài tương tác](04-http-evolution/http-evolution.html)
- [WebSocket và Server-Sent Events](05-websocket-and-sse/README.md) · [Bài tương tác](05-websocket-and-sse/websocket-and-sse.html)
- [Theo dấu một yêu cầu web end-to-end](06-end-to-end-web-request/README.md) · [Bài tương tác](06-end-to-end-web-request/end-to-end-web-request.html)

## Tình huống tự kiểm tra

Một trang tải được HTML nhưng phần thông báo mới không cập nhật. Hãy tách truy vấn DNS, tải tài liệu và kênh nhận sự kiện thành ba bước. Chọn dấu hiệu cần xem ở mỗi bước trước khi quyết định thử lại.
