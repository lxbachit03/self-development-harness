# Tầng giao vận

[Toàn khóa](../README.md) · [Thuật ngữ nhóm](technical-terms.md)

Vẽ vòng đời kết nối từ socket lắng nghe đến khi hai phía đóng kết nối.

- [TCP và UDP trong ứng dụng web](01-tcp-and-udp/README.md) · [Bài tương tác](01-tcp-and-udp/tcp-and-udp.html)
- [TCP connection lifecycle](02-tcp-connection-lifecycle/README.md) · [Bài tương tác](02-tcp-connection-lifecycle/tcp-connection-lifecycle.html)
- [Độ tin cậy và tắc nghẽn](03-reliability-and-congestion/README.md) · [Bài tương tác](03-reliability-and-congestion/reliability-and-congestion.html)
- [Sockets and ports](04-sockets-and-ports/README.md) · [Bài tương tác](04-sockets-and-ports/sockets-and-ports.html)
- [QUIC](05-quic/README.md) · [Bài tương tác](05-quic/quic.html)

## Tình huống tự kiểm tra

Hai tab trình duyệt tạo hai kết nối TCP riêng tới cùng địa chỉ và port 443. Chỉ ra giá trị nào có thể khác giữa hai kết nối. Vẽ thêm một trường hợp hai yêu cầu dùng chung kết nối. Bạn cần quan sát gì để phân biệt?
