# Packet loss và jitter

[Mở bài tương tác](02-packet-loss-and-jitter.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Bạn sẽ phân biệt packet loss với delay variation, rồi liên hệ chúng với retransmission và ứng dụng thời gian thực.

## Nguồn và phạm vi

Nguồn chính: [RFC 2680 — A One-way Packet Loss Metric for IPPM; RFC 3393 — IP Packet Delay Variation Metric](https://www.rfc-editor.org/rfc/rfc2680.html), RFC 2680 (1999) and RFC 3393 (2002); accessed 2026-12-20. Chương này dùng các metric và nguyên tắc trong nguồn để xây mô hình chẩn đoán; không thay thế tài liệu triển khai của từng vendor.

## Ý chính

- Packet loss là packet được gửi nhưng không được nhận theo metric đã định nghĩa.
- Jitter là tên thường dùng cho variation in packet delay; RFC 3393 lưu ý thuật ngữ này có nhiều nghĩa.
- Loss và delay variation là hai hiện tượng khác nhau, có thể cùng xuất hiện trên một path.
- Muốn chẩn đoán, cần ghi endpoint, thời điểm, stream và cách lấy mẫu.

## Hãy tự nhớ

Một người nói: “Jitter cao chỉ là packet loss được gọi bằng tên khác.” Hãy phân biệt hai hiện tượng bằng một ví dụ có ba packet.

## Thực hành 45 phút

Vẽ ba packet trên một path. Cho một packet mất, hai packet đến với khoảng thời gian khác nhau. Gắn nhãn loss và delay variation, rồi mô tả ứng dụng sẽ quan sát gì.

## Hoàn tất khi

Bạn giải thích được các khái niệm chính bằng sơ đồ path, nhận diện được một nhầm lẫn phổ biến và nêu được cách kiểm tra bằng metric phù hợp.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
