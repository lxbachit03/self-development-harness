# Thuật ngữ — Chẩn đoán từ đầu đến cuối

[Bài học](README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Technical term | Giải thích | Nguồn |
| --- | --- | --- |
| **DNS resolution failure** | Máy khách không phân giải được tên máy chủ. Chưa thể kết luận máy chủ ứng dụng đã ngừng hoạt động. | [libcurl 6](https://curl.se/libcurl/c/libcurl-errors.html) |
| **Connection failure** | Máy khách không thiết lập được kết nối tới máy chủ hoặc proxy. Xem chi tiết lỗi để phân biệt bị từ chối và hết thời gian chờ. | [libcurl 7](https://curl.se/libcurl/c/libcurl-errors.html) |
| **Timeout** | Thao tác vượt giới hạn thời gian đã đặt. Cần xem bước nào đang chờ trước khi quy lỗi cho mạng. | [libcurl 28](https://curl.se/libcurl/c/libcurl-errors.html) |
| **TLS handshake failure** | Lỗi xảy ra khi thiết lập kết nối bảo mật. Xem thông báo chi tiết để phân biệt lỗi chứng chỉ với các lỗi bắt tay khác. | [libcurl 35, 60](https://curl.se/libcurl/c/libcurl-errors.html) |
| **502 Bad Gateway** | Gateway hoặc proxy nhận phản hồi không hợp lệ từ máy chủ mà nó gọi để xử lý yêu cầu. | [RFC 9110 §15.6.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.3) |
| **503 Service Unavailable** | Máy chủ tạm thời không thể xử lý yêu cầu, chẳng hạn do quá tải hoặc bảo trì. | [RFC 9110 §15.6.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4) |
| **504 Gateway Timeout** | Gateway hoặc proxy không nhận được phản hồi kịp thời từ máy chủ phía sau. Khác với việc chính máy khách hết thời gian chờ. | [RFC 9110 §15.6.5](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.5) |
| **Connection refused** | Yêu cầu mở kết nối TCP bị từ chối, ví dụ phía gọi nhận RST hợp lệ khi đang chờ bắt tay. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.10.7.3) |
| **Connection reset** | Một kết nối TCP đang hoạt động bị hủy đột ngột khi nhận reset hợp lệ. Trạng thái TCP lúc nhận RST giúp phân biệt với lỗi từ chối mở kết nối. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.10.7.4) |
