# Technical terms — Encapsulation và Decapsulation

[Quay lại bài](README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **Encapsulation** | Mỗi lớp thêm thông tin điều khiển vào dữ liệu nhận từ lớp trên trước khi chuyển xuống lớp dưới. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Decapsulation** | Máy nhận xử lý thông tin của từng lớp và chuyển phần payload còn lại lên lớp trên. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **Application data** | Dữ liệu do ứng dụng tạo ra trước khi transport thêm cấu trúc của mình. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Segment** | Đơn vị dữ liệu của transport layer, được mang bên trong một hoặc nhiều packet. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Packet** | Đơn vị dữ liệu của network layer, thường chứa thông tin nguồn và đích để đi qua các router. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Frame** | Đơn vị dữ liệu của datalink layer được trao đổi giữa các thiết bị nối trực tiếp trên một link. | [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) |
| **Bit** | Đơn vị thông tin được physical layer truyền dưới dạng tín hiệu trên môi trường vật lý. | [Connecting two hosts](https://beta.computer-networking.info/syllabus/default/principles/reliability.html) |
| **Payload** | Phần dữ liệu mà lớp hiện tại chuyển cho lớp dưới hoặc lớp trên sau khi bỏ phần điều khiển của mình. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
| **Link** | Một kết nối trực tiếp giữa các thiết bị mà datalink và physical layer sử dụng ở một chặng. | [Connecting two hosts](https://beta.computer-networking.info/syllabus/default/principles/reliability.html) |
| **Router** | Thiết bị trung gian chuyển packet giữa các mạng, có thể nhận frame ở một link và tạo frame mới ở link kế tiếp. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
