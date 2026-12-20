# End-to-End Debugging — đi từ triệu chứng đến nguyên nhân

Mục tiêu của chương là ghép các phép kiểm tra ở client, DNS, route, TCP, HTTP và
server thành một chuỗi giả thuyết có thể bác bỏ. Bạn sẽ phân biệt `timeout`,
`refused`, lỗi DNS, lỗi TLS và lỗi gateway thay vì thử lệnh ngẫu nhiên.

Nguồn chính được đọc ngày 20-12-2026:

- [Computer Networking: Principles, Protocols and Practice — naming](https://beta.computer-networking.info/syllabus/default/principles/naming.html)
- [CNP3 — network](https://beta.computer-networking.info/syllabus/default/principles/network.html)
- [CNP3 — transport](https://beta.computer-networking.info/syllabus/default/principles/transport.html)
- [Microsoft `Test-NetConnection`](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection?view=windowsserver2025-ps)
- [Chrome Network panel](https://developer.chrome.com/docs/devtools/network)

Xem [technical terms toàn khóa](../../technical-terms.md). Bài tương tác nằm ở
[`end-to-end-debugging.html`](end-to-end-debugging.html) và dữ liệu ở
[`lesson-data.json`](lesson-data.json).

## Quy tắc điều tra

Ghi triệu chứng nguyên văn, chọn một phép đo nhỏ nhất có thể phân biệt hai giả
thuyết, chạy trên hệ thống bạn được phép kiểm tra, rồi ghi kết quả trước khi đổi
cấu hình. Một phép kiểm tra thành công chỉ loại trừ một số giả thuyết.

[Thuật ngữ bài này](technical-terms.md)

## Tình huống mở rộng

Hãy so sánh một kết nối bị từ chối ngay khi mở với một kết nối đang truyền dữ liệu thì bị reset. Tìm thời điểm kết nối được thiết lập và thời điểm bị ngắt trên sơ đồ. Nếu chỉ có log máy khách, bạn có thể khẳng định tiến trình nào đã gửi RST không?

Đối chiếu câu trả lời với [thuật ngữ và nguồn của bài](technical-terms.md).
