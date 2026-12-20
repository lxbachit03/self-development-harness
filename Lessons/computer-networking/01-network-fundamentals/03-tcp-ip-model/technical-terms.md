# Technical terms — TCP/IP Model

[Quay lại bài](README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **TCP/IP protocol suite** | Tập hợp các protocol phối hợp để host giao tiếp qua Internet, không chỉ gồm riêng TCP và IP. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **Application layer** | Lớp trên cùng phục vụ ứng dụng; Internet suite gộp phần tương ứng với Presentation và Application của OSI. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **Transport layer** | Lớp cung cấp giao tiếp end-to-end giữa các ứng dụng trên host, với TCP và UDP là các protocol chính. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **Internet layer** | Lớp dùng IP để chuyển datagram từ host nguồn đến host đích qua các mạng liên kết. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **Link layer** | Lớp kết nối host với mạng trực tiếp mà host đang gắn vào. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **Network layer** | Tên CNP3 dùng cho lớp trao đổi packet giữa các host không nối trực tiếp; gần tương ứng Internet layer của RFC 1122. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Physical layer** | Lớp truyền bits dưới dạng tín hiệu qua môi trường vật lý; CNP3 tách lớp này khỏi datalink. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **IP datagram** | Đơn vị connectionless của IP; có thể hỏng, trùng, sai thứ tự hoặc không đến đích. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **TCP** | Transport protocol hướng kết nối, cung cấp stream byte đáng tin cậy và đúng thứ tự cho ứng dụng cần dịch vụ đó. | [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) |
| **UDP** | Transport protocol connectionless kiểu datagram, không tự cung cấp cùng dịch vụ reliability như TCP. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **OSI reference model** | Mô hình tham chiếu bảy lớp mà CNP3 dùng làm nền để giản lược thành năm lớp. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
