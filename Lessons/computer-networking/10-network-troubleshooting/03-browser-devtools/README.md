# Browser DevTools — nối request với trải nghiệm trang

Mục tiêu của chương là dùng Network panel để biết request nào được gửi, response
nào thất bại, initiator nào tạo request và thời gian nằm ở bước nào. DevTools là
bằng chứng từ phía trình duyệt, vì vậy cần kết hợp với log server và phép đo mạng.

Nguồn chính được đọc ngày 20-12-2026:

- [Inspect network activity](https://developer.chrome.com/docs/devtools/network)
- [Network panel overview](https://developer.chrome.com/docs/devtools/network/overview)
- [Network panel reference](https://developer.chrome.com/docs/devtools/network/reference/)
- [HAR export and sanitized data](https://developer.chrome.com/docs/devtools/network/reference/)

Xem [technical terms toàn khóa](../../technical-terms.md). Bài tương tác nằm ở
[`browser-devtools.html`](browser-devtools.html) và dữ liệu ở
[`lesson-data.json`](lesson-data.json).

## Lab an toàn

Dùng một trang local hoặc ứng dụng bạn sở hữu. Khi export HAR, chọn bản sanitized
và kiểm tra lại trước khi chia sẻ vì log mạng có thể chứa header nhạy cảm.

[Thuật ngữ bài này](technical-terms.md)
