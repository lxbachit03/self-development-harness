# Technical terms — ICMP

[Nhóm chủ đề](../README.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **ICMP (Internet Control Message Protocol)** | Giao thức dùng nền IP để truyền thông báo điều khiển và lỗi về việc xử lý datagram. | [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) |
| **Echo Request** | Message yêu cầu host hoặc gateway trả lời để kiểm tra một dạng reachability. | [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html#section-echo-request) |
| **Echo Reply** | Message phản hồi cho Echo Request, thường được công cụ `ping` sử dụng. | [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html#section-echo-reply) |
| **Destination Unreachable** | Message báo rằng datagram không thể tới đích vì một nguyên nhân được biểu diễn bởi type và code. | [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html#section-destination-unreachable-message) |
| **Type** | Trường chỉ loại ICMP message và quyết định cách đọc phần còn lại của message. | [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html#section-message-formats) |
| **Code** | Trường chi tiết hóa nguyên nhân hoặc biến thể trong một loại ICMP message. | [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html#section-destination-unreachable-message) |
| **Reachability** | Khả năng một message hoặc datagram đi tới một endpoint trong điều kiện kiểm tra cụ thể; không đồng nghĩa ứng dụng đã sẵn sàng. | [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) |
