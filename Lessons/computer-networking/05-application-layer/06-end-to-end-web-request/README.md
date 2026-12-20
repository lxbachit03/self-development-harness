# Chương 7 — Theo dấu một yêu cầu web end-to-end

[Mở bài tương tác](end-to-end-web-request.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Kết nối các chương trước thành một mô hình giải thích được đường đi của request và response.

## Luồng tổng hợp

1. Browser bắt đầu với domain name; name service ánh xạ tên sang address. [Naming and addressing](https://beta.computer-networking.info/syllabus/default/principles/naming.html)
2. Ứng dụng tạo HTTP request trong client-server model. [HTTP](https://beta.computer-networking.info/syllabus/default/protocols/http.html)
3. Transport layer gắn dữ liệu ứng dụng vào segment; network layer đặt segment trong packet; datalink layer đặt packet trong frame. [Transport layer](https://beta.computer-networking.info/syllabus/default/principles/transport.html)
4. Router tra destination address và chuyển packet từng chặng. [Building a network](https://beta.computer-networking.info/syllabus/default/principles/network.html)
5. Server trả response; ACKs và congestion feedback mô tả cách sender và mạng xử lý kết quả truyền. [TCP](https://beta.computer-networking.info/syllabus/default/protocols/tcp.html) · [Sharing resources](https://beta.computer-networking.info/syllabus/default/principles/sharing.html)

## Hãy tự nhớ

Nếu trang không mở ra, hãy tách câu hỏi theo lớp: tên có phân giải được không, packet có đường đi không, transport có kết nối được không, và ứng dụng đã trả response nào?

## Thực hành 45 phút

Vẽ browser → name service → router(s) → server rồi vẽ đường response quay lại. Trên mỗi đoạn ghi layer, đơn vị dữ liệu và địa chỉ hoặc tên có liên quan. Cuối cùng, giải thích một trường hợp DNS không trả địa chỉ và một trường hợp HTTP response có status code `404`.

## Hoàn tất khi

Bạn có thể giải thích cả request lẫn response bằng sơ đồ và chỉ ra ít nhất ba lớp khác nhau trong luồng đó.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): DNS, Domain name, HTTP, HTTP status code, TCP, Segment, Packet, Router, ACK, Congestion control.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
