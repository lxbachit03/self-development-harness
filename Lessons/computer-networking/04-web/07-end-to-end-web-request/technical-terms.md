# Technical terms — Chương 07

Bảng này giải thích các thuật ngữ được dùng trong chương 07. Phần giải thích giữ ngữ cảnh của chương và dẫn tới nguồn đã dùng trong bài. Xem [glossary toàn khóa](../../technical-terms.md) để tra cứu các thuật ngữ xuyên suốt lộ trình.

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **DNS (Domain Name System)** | Hệ thống phân tán lưu ánh xạ giữa domain names và addresses; các nameservers giữ từng phần dữ liệu. | [Naming and addressing](https://beta.computer-networking.info/syllabus/default/principles/naming.html) |
| **Domain name** | Tên phân cấp dễ đọc, như `www.example.net`, dùng để tìm địa chỉ của một dịch vụ. | [Naming and addressing](https://beta.computer-networking.info/syllabus/default/principles/naming.html) |
| **HTTP (HyperText Transfer Protocol)** | Giao thức web: client gửi request có URI, server trả response cùng nội dung hoặc trạng thái. | [HTTP](https://beta.computer-networking.info/syllabus/default/protocols/http.html) |
| **HTTP status code** | Mã ba chữ số trong response cho biết kết quả xử lý request; ví dụ `200 OK` hoặc `404 Not Found`. | [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html) |
| **TCP (Transmission Control Protocol)** | Transport protocol hướng kết nối, cung cấp byte stream tin cậy trên network service không tin cậy. | [TCP](https://beta.computer-networking.info/syllabus/default/protocols/tcp.html) |
| **Segment** | Đơn vị dữ liệu mà transport entities trao đổi; được bọc trong packet. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Packet** | Đơn vị dữ liệu của network layer; mang thông tin cần để chuyển dữ liệu tới đích. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Router** | Thiết bị trung gian đọc thông tin packet và chuyển packet qua một outgoing interface. | [Building a network](https://beta.computer-networking.info/syllabus/default/principles/network.html) |
| **ACK (acknowledgment)** | Thông báo xác nhận dữ liệu đã được nhận đúng theo giao thức truyền tin. | [Connecting two hosts](https://beta.computer-networking.info/syllabus/default/principles/reliability.html) |
| **Congestion control** | Cơ chế điều chỉnh tốc độ gửi theo feedback của mạng để tránh quá tải và dùng link hiệu quả, công bằng hơn. | [Sharing resources](https://beta.computer-networking.info/syllabus/default/principles/sharing.html) |
| **End-to-end** | Cách nhìn một luồng dữ liệu từ ứng dụng gửi tới ứng dụng nhận qua các lớp và thiết bị trung gian. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
