# Technical terms — Networking CLI Tools

[Quay lại nhóm](../README.md) · [Technical terms toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **ICMP Echo Request** | Gói thăm dò mà `ping` gửi để yêu cầu host hoặc gateway trả lời bằng Echo Response. | [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html) |
| **RTT (round-trip time)** | Thời gian đo từ lúc gửi probe đến lúc nhận phản hồi; đây là một phép đo đường đi, không phải băng thông. | [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html) |
| **IP TTL (time to live)** | Trường IP được `traceroute` tăng dần để nhận phản hồi từ từng gateway trên đường đi. | [traceroute(8)](https://man7.org/linux/man-pages/man8/traceroute.8.html) |
| **Socket** | Điểm kết nối mà `ss` hiển thị cùng trạng thái TCP/UDP, địa chỉ và cổng. | [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html) |
| **DNS lookup** | Truy vấn name server để nhận câu trả lời cho tên hoặc loại bản ghi DNS. | [BIND 9 `dig`](https://bind9.readthedocs.io/en/latest/manpages.html) |
| **HTTP response** | Phản hồi mà `curl` có thể hiển thị cùng header, status và nội dung khi kiểm tra endpoint. | [curl manual](https://curl.se/docs/manpage.html) |
| **Route trace** | Phép kiểm tra theo dõi tuyến IP bằng các probe có TTL nhỏ và phản hồi ICMP Time Exceeded. | [traceroute(8)](https://man7.org/linux/man-pages/man8/traceroute.8.html) |
