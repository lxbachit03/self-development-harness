# Chương 5 — Transport và ứng dụng web

[Mở bài tương tác](tcp-and-udp.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Phân biệt việc của ứng dụng với việc của transport layer, rồi hiểu một browser/server request ở mức khái niệm.

## Ý chính

- Trong client-server model, client gửi request và server xử lý rồi trả response. [Applications](https://beta.computer-networking.info/syllabus/default/principles/transport.html)
- HTTP mô tả request/response của ứng dụng web. [HTTP](https://beta.computer-networking.info/syllabus/default/protocols/http.html)
- Transport layer phân biệt các ứng dụng bằng port numbers; nó cũng có thể cải thiện network-layer service cho ứng dụng. [Transport layer](https://beta.computer-networking.info/syllabus/default/principles/transport.html)
- TCP cung cấp một byte stream tin cậy theo kết nối; UDP là dịch vụ không hướng kết nối và không đảm bảo giao hàng hoặc thứ tự. [TCP](https://beta.computer-networking.info/syllabus/default/protocols/tcp.html) · [UDP](https://beta.computer-networking.info/syllabus/default/protocols/udp.html)

## Hãy tự nhớ

Nếu IP address đưa dữ liệu tới đúng host, vì sao port number vẫn hữu ích cho server có nhiều ứng dụng?

## Thực hành 45 phút

Vẽ browser và server. Thêm một HTTP request/response, một transport segment, địa chỉ hai host và hai port. Viết một câu so sánh TCP với UDP dựa trên dịch vụ mà nguồn mô tả.

## Hoàn tất khi

Bạn chỉ ra được request, response, segment và port; bạn giải thích được điểm khác nhau cơ bản giữa TCP và UDP mà không gọi chúng là cùng một service.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): Client-server, HTTP, HTTP request, HTTP response, Application layer, Transport layer, Segment, Port number, TCP, UDP.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
