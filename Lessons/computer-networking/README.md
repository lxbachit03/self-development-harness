# Mạng máy tính — lộ trình học

Nguồn chính: [Computer Networking: Principles, Protocols and Practice](https://beta.computer-networking.info/syllabus/default/index.html), ấn bản thứ ba trực tuyến, đọc ngày 18-12-2026.

## Mục tiêu

Sau một tuần, bạn có thể vẽ và giải thích đường đi từ lúc nhập tên website đến khi trình duyệt nhận nội dung: tên miền, ứng dụng, các lớp giao thức, packet, router, phản hồi và tắc nghẽn. Bạn cũng phân biệt được mô hình năm lớp CNP3 dùng với mô hình tham chiếu bảy lớp OSI.

## Bắt đầu

- [Mở bài học tương tác](computer-networking.html)
- [Tra cứu technical terms](technical-terms.md)
- [Xem dữ liệu bài học](lesson-data.json)

Học các chương theo thứ tự dưới đây. Mỗi thư mục chương có một `README.md` với mục tiêu, ý chính, câu hỏi hồi tưởng, bài thực hành và tiêu chí hoàn tất. Bài HTML/JSON ở thư mục gốc cung cấp phần hỏi đáp tương tác và kế hoạch 7 ngày.

## Các chương

| # | Chương | Trọng tâm |
| --- | --- | --- |
| 1 | [Mạng và kết nối vật lý](01-network-purpose-and-links/README.md) | Vì sao cần mạng; host, link, physical layer, datalink và frame. |
| 2 | [Mô hình năm lớp](02-five-layer-model/README.md) | Ranh giới và đơn vị dữ liệu của năm lớp. |
| 3 | [Packet và routing](03-packets-and-routing/README.md) | Địa chỉ nguồn/đích, router, forwarding table và đường đi từng chặng. |
| 4 | [Tên miền và DNS](04-names-and-dns/README.md) | Ánh xạ tên người nhớ được sang địa chỉ mạng. |
| 5 | [Transport và ứng dụng web](05-transport-and-web-applications/README.md) | Client-server, HTTP, port, TCP và UDP. |
| 6 | [Độ tin cậy và tắc nghẽn](06-reliability-and-congestion/README.md) | ACK, retransmission, bandwidth, bottleneck và congestion control. |
| 7 | [Theo dấu một yêu cầu web](07-end-to-end-web-request/README.md) | Nối các khái niệm thành một luồng end-to-end. |
| 8 | [OSI model: bảy lớp và mô hình năm lớp](08-osi-model/README.md) | So sánh mô hình năm lớp CNP3 dùng với bảy lớp OSI, nhất là ba lớp phía trên. |

Chương 8 là phần mở rộng sau lộ trình bảy ngày. Bài tương tác đặt một câu so sánh
OSI ở mức nền tảng; chương này dành riêng để hiểu sâu và thực hành đối chiếu hai
mô hình.

## Phạm vi tuần đầu

Lộ trình xây nền tảng. Nó để dành tính subnet chi tiết, mã hóa tín hiệu, thuật toán OSPF/BGP, định dạng header đầy đủ, lịch sử chuẩn hóa OSI và mật mã cho các chặng sau.
