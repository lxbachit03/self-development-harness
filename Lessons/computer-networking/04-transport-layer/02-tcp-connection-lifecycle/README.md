# TCP connection lifecycle

[Mở bài tương tác](tcp-connection-lifecycle.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích được TCP mở, duy trì và đóng một kết nối; đọc được vai trò của SYN,
ACK, FIN, RST và các trạng thái như `LISTEN`, `SYN-SENT`, `ESTABLISHED` và
`TIME-WAIT`.

## Nguồn và phạm vi

Nguồn chính là [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293.html),
đọc ngày 20-12-2026. Bài tập trung vào vòng đời kết nối và không đi sâu vào
thuật toán congestion control.

## Ý chính

- TCP duy trì state của mỗi connection trong một transmission control block.
- Three-way handshake đồng bộ sequence number trước khi dữ liệu được giao cho ứng dụng.
- Hai phía có thể đóng độc lập bằng FIN; RST hủy kết nối khi có lỗi hoặc yêu cầu bất thường.
- `TIME-WAIT` giữ trạng thái đủ lâu để xử lý ACK bị trễ và tránh nhầm segment cũ với kết nối mới.

## Thực hành 45 phút

Vẽ hai cột client/server cho chuỗi `SYN`, `SYN-ACK`, `ACK`, dữ liệu, `FIN` và
ACK cuối. Đánh dấu trạng thái của mỗi phía sau từng gói, rồi giải thích vì sao
phía đã gửi FIN vẫn có thể nhận dữ liệu từ phía kia.

## Hoàn tất khi

Bạn phân biệt được mở kết nối, truyền dữ liệu, đóng một phía và reset; bạn chỉ
ra được một lý do tồn tại của `TIME-WAIT` bằng lời của mình.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md).

[Nhóm chủ đề](../README.md)
