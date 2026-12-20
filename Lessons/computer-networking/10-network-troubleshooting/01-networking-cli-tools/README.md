# Networking CLI Tools — quan sát trước khi sửa

Mục tiêu của chương là chọn phép đo đúng cho một triệu chứng mạng. Bạn sẽ dùng
`ping`, `traceroute`, `dig`, `ss`, `curl` và trên Windows có thể dùng
`Test-NetConnection` trong một lab mô phỏng. Mỗi lệnh trả lời một câu hỏi khác
nhau, nên một lệnh thành công không chứng minh toàn bộ đường đi đã hoạt động.

Nguồn chính được đọc ngày 20-12-2026:

- [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html)
- [traceroute(8)](https://man7.org/linux/man-pages/man8/traceroute.8.html)
- [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html)
- [BIND 9 `dig`](https://bind9.readthedocs.io/en/latest/manpages.html)
- [curl manual](https://curl.se/docs/manpage.html)
- [Microsoft `Test-NetConnection`](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection?view=windowsserver2025-ps)

Xem [technical terms toàn khóa](../../technical-terms.md). Bài tương tác nằm ở
[`networking-cli-tools.html`](networking-cli-tools.html) và dữ liệu của bài ở
[`lesson-data.json`](lesson-data.json).

## Lab an toàn

Chỉ dùng `localhost`, một service do bạn tự khởi động hoặc hostname công khai mà
bạn được phép kiểm tra. Ghi lại câu hỏi, lệnh, kết quả rút gọn và giả thuyết kế
tiếp. Không dùng lệnh để quét mạng hoặc thu thập dữ liệu của người khác.

[Thuật ngữ bài này](technical-terms.md)
