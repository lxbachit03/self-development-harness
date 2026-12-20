# Technical terms — Chương 02

Bảng này giải thích các thuật ngữ được dùng trong chương 02. Phần giải thích giữ ngữ cảnh của chương và dẫn tới nguồn đã dùng trong bài. Xem [glossary toàn khóa](../../technical-terms.md) để tra cứu các thuật ngữ xuyên suốt lộ trình.

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **Five-layer model** | Mô hình tham chiếu CNP3 dùng xuyên suốt: application, transport, network, datalink và physical layer; sách xem đây là phiên bản giản lược của OSI. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Frame Check Sequence (FCS)** | Trường kiểm tra ở cuối frame giúp bên nhận phát hiện lỗi truyền. | [RFC 1662](https://www.rfc-editor.org/rfc/rfc1662.html#section-3.1) |
| **Point-to-Point Protocol (PPP)** | Giao thức đóng gói dữ liệu trên liên kết điểm nối điểm. | [RFC 1662](https://www.rfc-editor.org/rfc/rfc1662.html#section-3.1) |
| **Application layer** | Lớp trên cùng trong mô hình năm lớp, chứa cơ chế và dữ liệu cần cho ứng dụng; trong OSI, lớp này xử lý những cơ chế không thuộc Session hoặc Presentation. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Transport layer** | Lớp nằm giữa application và network; cung cấp dịch vụ truyền dữ liệu giữa các ứng dụng ở hai host. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Network layer** | Lớp giúp các host ở những mạng khác nhau trao đổi dữ liệu qua routers. | [Building a network](https://beta.computer-networking.info/syllabus/default/principles/network.html) |
| **Datalink layer** | Lớp tổ chức luồng bits thành frames để truyền giữa các thiết bị nối trực tiếp. | [Connecting two hosts](https://beta.computer-networking.info/syllabus/default/principles/reliability.html) |
| **Physical layer** | Lớp truyền bits dưới dạng tín hiệu qua môi trường như dây đồng, sợi quang hoặc sóng vô tuyến. | [Connecting two hosts](https://beta.computer-networking.info/syllabus/default/principles/reliability.html) |
| **Segment** | Đơn vị dữ liệu mà transport entities trao đổi; được bọc trong packet. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Packet** | Đơn vị dữ liệu của network layer; mang thông tin cần để chuyển dữ liệu tới đích. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Frame** | Đơn vị dữ liệu mà datalink layer gửi qua một link. | [Connecting two hosts](https://beta.computer-networking.info/syllabus/default/principles/reliability.html) |
