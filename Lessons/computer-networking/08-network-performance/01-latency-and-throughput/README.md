# Độ trễ và thông lượng

[Mở bài tương tác](01-latency-and-throughput.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Bạn sẽ phân biệt latency, RTT, bandwidth và throughput để đọc đúng một kết quả đo mạng.

## Nguồn và phạm vi

Nguồn chính: [RFC 2679 — A One-way Delay Metric for IPPM; RFC 6349 — Framework for TCP Throughput Testing](https://www.rfc-editor.org/rfc/rfc2679.html), RFC 2679 (1999) and RFC 6349 (2011); accessed 2026-12-20. Chương này dùng các metric và nguyên tắc trong nguồn để xây mô hình chẩn đoán; không thay thế tài liệu triển khai của từng vendor.

## Ý chính

- Latency là thời gian dữ liệu đi từ điểm đo này đến điểm đo kia; RTT là thời gian đi và quay lại.
- Bandwidth là năng lực danh nghĩa của đường truyền, còn throughput là tốc độ thực tế đạt được trong phép đo.
- Một đường có bandwidth cao vẫn có thể có latency cao hoặc throughput thấp khi có mất gói, cửa sổ TCP hay hàng đợi giới hạn.
- Kết quả đo chỉ có ý nghĩa khi biết điểm đầu, điểm cuối, thời gian và điều kiện tải.

## Hãy tự nhớ

Đồng nghiệp nói: “Đường truyền 1 Gbps thì mọi request đều phản hồi trong 1 ms.” Hãy chỉ ra vì sao bandwidth cao không tự bảo đảm latency thấp và throughput thực tế cao.

## Thực hành 45 phút

Vẽ một đường đi gồm client, hai router và server. Ghi latency một chiều, RTT, bandwidth danh nghĩa và throughput đo được vào các vị trí khác nhau. Viết hai lý do khiến throughput thấp hơn bandwidth.

## Hoàn tất khi

Bạn giải thích được các khái niệm chính bằng sơ đồ path, nhận diện được một nhầm lẫn phổ biến và nêu được cách kiểm tra bằng metric phù hợp.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
