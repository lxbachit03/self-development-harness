# Technical terms — HTTP evolution

[Thuật ngữ nhóm](../technical-terms.md) · [glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **HTTP semantics** | Ý nghĩa chung của request, response, method, status và representation được các phiên bản HTTP dùng lại. | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) |
| **HTTP/1.1** | Phiên bản HTTP mô tả message syntax, parsing và connection management trên transport TCP. | [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html) |
| **HTTP/2** | Phiên bản HTTP dùng binary framing, stream và multiplexing để nhiều exchange cùng dùng một connection TCP. | [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) |
| **HTTP/3** | Mapping của HTTP semantics lên QUIC, cho phép các stream có tính độc lập cao hơn so với nhiều message trên TCP. | [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html) |
| **Frame** | Đơn vị binary nhỏ của HTTP/2 dùng để mang header hoặc data trong một stream. | [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) |
| **Stream** | Luồng hai chiều của frames trong một HTTP/2 connection hoặc QUIC connection. | [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) |
| **Multiplexing** | Cho phép nhiều message hoặc stream tiến hành đồng thời trên cùng connection. | [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) |
| **QUIC** | Transport chạy trên UDP, cung cấp streams, flow control, thiết lập độ trễ thấp và bảo mật tích hợp. | [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) |
| **Head-of-line blocking** | Tình trạng dữ liệu phía sau phải chờ dữ liệu trước bị mất hoặc chậm, làm giảm tính đồng thời. | [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) |
