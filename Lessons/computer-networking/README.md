# Mạng máy tính — lộ trình học

Nguồn chính: [Computer Networking: Principles, Protocols and Practice](https://beta.computer-networking.info/syllabus/default/index.html), ấn bản thứ ba trực tuyến, đọc ngày 18-12-2026.

Mentor của course: [MENTOR.md](MENTOR.md).

## Mục tiêu

Sau một tuần, bạn có thể vẽ và giải thích đường đi từ lúc nhập tên website đến khi trình duyệt nhận nội dung: tên miền, ứng dụng, các lớp giao thức, packet, router, phản hồi và tắc nghẽn. Bạn cũng phân biệt được mô hình năm lớp CNP3 dùng với mô hình tham chiếu bảy lớp OSI.

## Bắt đầu

- [Mở bài học tương tác](computer-networking.html)
- [Tra cứu technical terms](technical-terms.md)
- [Xem dữ liệu bài học](lesson-data.json)

Học các chương theo thứ tự dưới đây. Mỗi thư mục chương có một `README.md` với mục tiêu, ý chính, câu hỏi hồi tưởng, bài thực hành và tiêu chí hoàn tất. Bài HTML/JSON ở thư mục gốc cung cấp phần hỏi đáp tương tác và kế hoạch 7 ngày.

## Tra cứu theo chủ đề

- [Nền tảng và mô hình mạng](01-foundations/README.md) · 01, 02, 08
- [Thiết bị mạng và định tuyến](02-routing/README.md) · 03, 14
- [Giao vận, độ tin cậy và tắc nghẽn](03-transport/README.md) · 05, 06
- [Từ DNS đến HTTP và HTTPS](04-web/README.md) · 04, 07, 13
- [Kết nối an toàn với VPN, SSH và TLS](05-secure-connections/README.md) · 09, 12
- [Proxy, reverse proxy và Cloudflare](06-proxies/README.md) · 10, 11

## Các chương

| # | Chương | Trọng tâm |
| --- | --- | --- |
| 1 | [Mạng và kết nối vật lý](01-foundations/01-network-purpose-and-links/README.md) | Vì sao cần mạng; host, link, physical layer, datalink và frame. |
| 2 | [Mô hình năm lớp](01-foundations/02-five-layer-model/README.md) | Ranh giới và đơn vị dữ liệu của năm lớp. |
| 3 | [Packet và routing](02-routing/03-packets-and-routing/README.md) | Địa chỉ nguồn/đích, router, forwarding table và đường đi từng chặng. |
| 4 | [Tên miền và DNS](04-web/04-names-and-dns/README.md) | Ánh xạ tên người nhớ được sang địa chỉ mạng. |
| 5 | [Transport và ứng dụng web](03-transport/05-transport-and-web-applications/README.md) | Client-server, HTTP, port, TCP và UDP. |
| 6 | [Độ tin cậy và tắc nghẽn](03-transport/06-reliability-and-congestion/README.md) | ACK, retransmission, bandwidth, bottleneck và congestion control. |
| 7 | [Theo dấu một yêu cầu web](04-web/07-end-to-end-web-request/README.md) | Nối các khái niệm thành một luồng end-to-end. |
| 8 | [OSI model: bảy lớp và mô hình năm lớp](01-foundations/08-osi-model/README.md) | So sánh mô hình năm lớp CNP3 dùng với bảy lớp OSI, nhất là ba lớp phía trên. |
| 9 | [VPN: đường hầm và ranh giới tin cậy](05-secure-connections/09-vpn/README.md) | VPN client, VPN server, phần kết nối được mã hóa và giới hạn về riêng tư. |
| 10 | [Proxy và Reverse Proxy](06-proxies/10-proxy-reverse-proxy/README.md) | Phân biệt proxy đứng trước client với reverse proxy đứng trước origin server. |
| 11 | [Cloudflare: DNS, CDN và reverse proxy](06-proxies/11-cloudflare/README.md) | So sánh record Proxied với DNS-only và lần theo đường tới origin. |
| 12 | [SSH và SSL/TLS: hai kiểu kết nối an toàn](05-secure-connections/12-ssh-ssl-tls/README.md) | SSH cho remote login và port forwarding; TLS bảo vệ các kết nối ứng dụng như HTTPS. |
| 13 | [HTTP/HTTPS: request, response và TLS](04-web/13-http-https/README.md) | Đọc URI và cấu trúc request/response; phân biệt HTTP với HTTPS. |
| 14 | [Thiết bị mạng: switch, router và các thiết bị lân cận](02-routing/14-network-devices/README.md) | Phân biệt switch, router, access point, modem và firewall theo chức năng. |

Các chương 8–14 là phần mở rộng sau lộ trình bảy ngày. Bài tương tác luyện nền tảng
trong tuần đầu; những chương này giúp bạn đối chiếu mô hình mạng và lần theo các
dịch vụ mạng thường gặp.

## Nguồn bổ sung

Các chương 9–14 dùng nguồn bổ sung được liệt kê theo chương; đã đọc ngày 18-12-2026.
Tài liệu kỹ thuật Cloudflare ghi lần cập nhật gần nhất là 20–21-04-2026.

- Chương 9: [What is a VPN?](https://www.cloudflare.com/learning/access-management/what-is-a-vpn/)
- Chương 10: [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/), [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/)
- Chương 11: [How Cloudflare DNS works](https://developers.cloudflare.com/fundamentals/concepts/how-cloudflare-works/), [Proxy status](https://developers.cloudflare.com/dns/proxy-status/), [What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/), [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/)
- Chương 12: [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/), [RFC 4251 — SSH Protocol Architecture](https://datatracker.ietf.org/doc/rfc4251/), [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/)
- Chương 13: CNP3, [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html), và Cloudflare Learning Center, [What is HTTPS?](https://www.cloudflare.com/learning/ssl/what-is-https/); đã đọc ngày 18-12-2026.
- Chương 14: Cisco, [What is computer networking?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-computer-networking.html), [What is Network Switching?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-network-switching.html), [How does a switch work?](https://www.cisco.com/site/us/en/learn/topics/small-business/network-switch-how.html), [What is a router?](https://www.cisco.com/site/us/en/learn/topics/small-business/what-is-a-router.html), [How does a router work?](https://www.cisco.com/site/us/en/learn/topics/small-business/how-does-a-router-work.html), [What is a wireless access point?](https://www.cisco.com/site/us/en/learn/topics/small-business/what-is-an-access-point.html), [What is Wi-Fi?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-wi-fi.html) và [What is a firewall?](https://www.cisco.com/site/us/en/learn/topics/security/what-is-a-firewall.html); đã đọc ngày 18-12-2026.

## Phạm vi tuần đầu

Lộ trình xây nền tảng. Nó để dành tính subnet chi tiết, mã hóa tín hiệu, thuật toán OSPF/BGP, định dạng header đầy đủ, lịch sử chuẩn hóa OSI và mật mã cho các chặng sau.
