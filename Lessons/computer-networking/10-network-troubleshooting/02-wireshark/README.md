# Wireshark — đọc capture để tìm bằng chứng

Mục tiêu của chương là phân biệt capture filter với display filter, đọc một
packet theo lớp giao thức và nối các packet thành một stream. Wireshark là kính
hiển vi quan sát traffic, không tự chứng minh nguyên nhân của mọi lỗi.

Nguồn chính được đọc ngày 20-12-2026:

- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html/index)
- [Capture filters](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html)
- [Display filters](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html)
- [Follow TCP stream](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)

Xem [technical terms toàn khóa](../../technical-terms.md). Bài tương tác nằm ở
[`wireshark.html`](wireshark.html) và dữ liệu ở [`lesson-data.json`](lesson-data.json).

## Lab an toàn

Mở một capture do bạn tạo trên `localhost` hoặc file mẫu công khai. Tránh capture
traffic của người khác. Khi chia sẻ HAR hoặc pcap, loại bỏ cookie, token và dữ
liệu nhận dạng trước khi lưu.

[Thuật ngữ bài này](technical-terms.md)
