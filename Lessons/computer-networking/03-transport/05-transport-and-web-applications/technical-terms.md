# Technical terms — Chương 05

Bảng này giải thích các thuật ngữ được dùng trong chương 05. Phần giải thích giữ ngữ cảnh của chương và dẫn tới nguồn đã dùng trong bài. Xem [glossary toàn khóa](../../technical-terms.md) để tra cứu các thuật ngữ xuyên suốt lộ trình.

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **Client-server** | Mô hình trong đó client gửi request và server xử lý rồi trả response. | [Applications](https://beta.computer-networking.info/syllabus/default/principles/transport.html) |
| **HTTP (HyperText Transfer Protocol)** | Giao thức web: client gửi request có URI, server trả response cùng nội dung hoặc trạng thái. | [HTTP](https://beta.computer-networking.info/syllabus/default/protocols/http.html) |
| **HTTP request** | Thông điệp client gửi server; gồm method, URI, phiên bản HTTP, headers và có thể có body. | [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html) |
| **HTTP response** | Thông điệp server gửi lại client; gồm status line, headers và có thể có body. | [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html) |
| **Application layer** | Lớp trên cùng trong mô hình năm lớp, chứa cơ chế và dữ liệu cần cho ứng dụng; trong OSI, lớp này xử lý những cơ chế không thuộc Session hoặc Presentation. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Transport layer** | Lớp nằm giữa application và network; cung cấp dịch vụ truyền dữ liệu giữa các ứng dụng ở hai host. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Segment** | Đơn vị dữ liệu mà transport entities trao đổi; được bọc trong packet. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Port number** | Số giúp transport layer phân biệt nhiều ứng dụng đang chạy trên cùng một host. | [Transport layer](https://beta.computer-networking.info/syllabus/default/principles/transport.html) |
| **TCP (Transmission Control Protocol)** | Transport protocol hướng kết nối, cung cấp byte stream tin cậy trên network service không tin cậy. | [TCP](https://beta.computer-networking.info/syllabus/default/protocols/tcp.html) |
| **UDP (User Datagram Protocol)** | Transport protocol không hướng kết nối; không đảm bảo giao hàng hoặc đúng thứ tự, nhưng có checksum và port numbers. | [UDP](https://beta.computer-networking.info/syllabus/default/protocols/udp.html) |
