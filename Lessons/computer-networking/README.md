# Mạng máy tính — lộ trình học

Nguồn chính: [Computer Networking: Principles, Protocols and Practice](https://beta.computer-networking.info/syllabus/default/index.html), ấn bản thứ ba trực tuyến, đọc ngày 18-12-2026.

Mentor của course: [MENTOR.md](MENTOR.md).

## Học theo mục tiêu

- **Mới bắt đầu** — mở [bài tương tác nền tảng](computer-networking.html) và theo lộ trình bảy ngày ở cuối trang. [Dữ liệu bài nền tảng](lesson-data.json).
- **Học chuyên sâu** — chọn nhóm trong bảng. Cả 51 chương đều có trang HTML riêng, câu hỏi tự giải thích, trắc nghiệm tìm lỗ hổng và kế hoạch bảy ngày để luyện thêm.
- **Tra cứu** — dùng [từ điển toàn khóa](technical-terms.md) hoặc bảng thuật ngữ trong từng bài. Nguồn và phạm vi áp dụng được ghi ngay trong bài.

| Nhóm | Chủ đề | Bạn làm được gì sau khi học? |
| --- | --- | --- |
| 01 | [Nền tảng và mô hình mạng](01-network-fundamentals/README.md) | Vẽ một lần đóng gói từ dữ liệu ứng dụng đến frame và giải thích vai trò từng lớp. |
| 02 | [Thiết bị và liên kết cục bộ](02-physical-and-data-link/README.md) | Giải thích cách một frame tìm đến đúng thiết bị trong LAN và khi nào cần gateway. |
| 03 | [Địa chỉ IP và định tuyến](03-ip-and-routing/README.md) | Chia subnet, chọn next hop rồi theo dấu địa chỉ và port qua NAT. |
| 04 | [Tầng giao vận](04-transport-layer/README.md) | Vẽ vòng đời kết nối từ socket lắng nghe đến khi hai phía đóng kết nối. |
| 05 | [Giao thức ứng dụng](05-application-layer/README.md) | Lần theo một URL từ truy vấn DNS đến phản hồi và chọn cách cập nhật dữ liệu thời gian thực. |
| 06 | [Bảo mật mạng](06-network-security/README.md) | Đánh dấu bên được xác thực, đoạn được mã hóa và điểm áp dụng chính sách truy cập. |
| 07 | [Điều phối lưu lượng](07-traffic-management/README.md) | So sánh đường đi khi cache hit và cache miss, chỉ ra bên chọn máy chủ đích. |
| 08 | [Hiệu năng mạng](08-network-performance/README.md) | Đọc số đo, lập hai giả thuyết về điểm nghẽn và chọn phép đo phân biệt chúng. |
| 09 | [Mạng đám mây và container](09-cloud-and-container-networking/README.md) | Vẽ đường từ Internet đến ứng dụng và cơ sở dữ liệu riêng trong môi trường mô phỏng. |
| 10 | [Chẩn đoán sự cố](10-network-troubleshooting/README.md) | Dùng dấu hiệu từ trình duyệt, dòng lệnh và bản ghi gói tin để thu hẹp phạm vi lỗi. |

## Lộ trình gợi ý trong 12 tuần

Dành 45–60 phút mỗi ngày. Chọn bài tập phù hợp trong kế hoạch của từng chương. Mỗi tuần hãy thử một phép kiểm tra trong nhóm 10 trên dữ liệu mẫu.

| Tuần | Chủ đề | Sản phẩm tự kiểm tra |
| --- | --- | --- |
| 1 | Nhóm 01–02 | Vẽ hai host, switch và router. Chú thích frame, MAC và IP. |
| 2–3 | Nhóm 03 | Chia một mạng mẫu thành các subnet rồi theo dấu một kết nối đi qua NAT. |
| 4 | Nhóm 04 | Vẽ socket hai đầu, thời điểm thiết lập, truyền dữ liệu và đóng kết nối. |
| 5–6 | Nhóm 05 và SSH, TLS, PKI trong nhóm 06 | Giải thích từng bước khi trình duyệt mở một trang HTTPS. |
| 7 | VPN, firewall và nhóm 07 | Phân biệt điểm kết thúc TLS, điểm chọn backend và điểm trả dữ liệu từ cache. |
| 8 | Nhóm 08 | So sánh hai lần tải trang và tìm dấu hiệu phân biệt độ trễ với giới hạn băng thông. |
| 9–10 | Nhóm 09 | Thiết kế mạng mô phỏng cho ứng dụng container và cơ sở dữ liệu riêng. |
| 11–12 | Nhóm 10 và bài tổng hợp | Chẩn đoán một sự cố từ dấu vết, giải thích giới hạn của kết luận. |

## Bài tổng hợp

Vẽ đường đi từ trình duyệt qua DNS, CDN, bộ cân bằng tải và hai backend đến cơ sở dữ liệu riêng. Với từng kết nối, ghi tên đích, địa chỉ, port, bên khởi tạo và nơi kết thúc TLS. Tạo hai bản giả định, một bản DNS lỗi và một bản backend phản hồi chậm. Với mỗi bản, ghi dấu hiệu quan sát được, phép kiểm tra tiếp theo và điều gì sẽ bác bỏ giả thuyết của bạn.

## Lộ trình gốc và tài liệu đối chiếu

Số chương dưới đây giữ theo bài HTML nền tảng. Chương 1–7 tương ứng tuần đầu. Số thư mục phía trên biểu thị vị trí trong từng nhóm chủ đề.

| # | Chương | Trọng tâm |
| --- | --- | --- |
| 1 | [Mạng và kết nối vật lý](01-network-fundamentals/01-network-purpose-and-links/README.md) | Vì sao cần mạng; host, link, physical layer, datalink và frame. |
| 2 | [Mô hình năm lớp](01-network-fundamentals/05-five-layer-model/README.md) | Ranh giới và đơn vị dữ liệu của năm lớp. |
| 3 | [Packet và routing](03-ip-and-routing/05-packets-and-routing/README.md) | Địa chỉ nguồn/đích, router, forwarding table và đường đi từng chặng. |
| 4 | [Tên miền và DNS](05-application-layer/01-dns/README.md) | Ánh xạ tên người nhớ được sang địa chỉ mạng. |
| 5 | [Transport và ứng dụng web](04-transport-layer/01-tcp-and-udp/README.md) | Client-server, HTTP, port, TCP và UDP. |
| 6 | [Độ tin cậy và tắc nghẽn](04-transport-layer/03-reliability-and-congestion/README.md) | ACK, retransmission, bandwidth, bottleneck và congestion control. |
| 7 | [Theo dấu một yêu cầu web](05-application-layer/06-end-to-end-web-request/README.md) | Nối các khái niệm thành một luồng end-to-end. |
| 8 | [OSI model: bảy lớp và mô hình năm lớp](01-network-fundamentals/02-osi-model/README.md) | So sánh mô hình năm lớp CNP3 dùng với bảy lớp OSI, nhất là ba lớp phía trên. |
| 9 | [VPN: đường hầm và ranh giới tin cậy](06-network-security/04-vpn/README.md) | VPN client, VPN server, phần kết nối được mã hóa và giới hạn về riêng tư. |
| 10 | [Proxy và Reverse Proxy](07-traffic-management/01-proxy-reverse-proxy/README.md) | Phân biệt proxy đứng trước client với reverse proxy đứng trước origin server. |
| 11 | [Cloudflare: DNS, CDN và reverse proxy](07-traffic-management/04-cloudflare/README.md) | So sánh record Proxied với DNS-only và lần theo đường tới origin. |
| 12 | [SSH và SSL/TLS: hai kiểu kết nối an toàn](06-network-security/06-ssh-ssl-tls/README.md) | SSH cho remote login và port forwarding; TLS bảo vệ các kết nối ứng dụng như HTTPS. |
| 13 | [HTTP/HTTPS: request, response và TLS](05-application-layer/03-http-https/README.md) | Đọc URI và cấu trúc request/response; phân biệt HTTP với HTTPS. |
| 14 | [Thiết bị mạng: switch, router và các thiết bị lân cận](02-physical-and-data-link/01-network-devices/README.md) | Phân biệt switch, router, access point, modem và firewall theo chức năng. |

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
