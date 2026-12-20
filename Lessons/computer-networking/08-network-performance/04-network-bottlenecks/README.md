# Network bottlenecks

[Mở bài tương tác](04-network-bottlenecks.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Bạn sẽ nhận diện bottleneck, hàng đợi và phản hồi congestion để giải thích vì sao gửi nhanh hơn có thể làm toàn hệ thống chậm hơn.

## Nguồn và phạm vi

Nguồn chính: [RFC 2914 — Congestion Control Principles; RFC 5681 — TCP Congestion Control; RFC 6349 — Framework for TCP Throughput Testing](https://www.rfc-editor.org/rfc/rfc2914.html), RFC 2914 (2000), RFC 5681 (2009) and RFC 6349 (2011); accessed 2026-12-20. Chương này dùng các metric và nguyên tắc trong nguồn để xây mô hình chẩn đoán; không thay thế tài liệu triển khai của từng vendor.

## Ý chính

- Bottleneck là tài nguyên hoặc link giới hạn tốc độ end-to-end của path.
- Khi offered load vượt khả năng phục vụ, queue tăng và delay tăng trước khi throughput còn cải thiện.
- Congestion control điều chỉnh sending rate theo phản hồi để tránh làm quá tải mạng.
- Bottleneck có thể nằm ở access link, router queue, server hoặc receiver window; cần đo để phân biệt.

## Hãy tự nhớ

Một nhóm nâng server từ 1 Gbps lên 10 Gbps nhưng link giữa router và client vẫn 100 Mbps. Bạn sẽ giải thích kết quả này bằng khái niệm nào?

## Thực hành 45 phút

Vẽ ba link 1 Gbps, 100 Mbps và 1 Gbps với hai luồng. Đánh dấu bottleneck, hàng đợi khi gửi 200 Mbps và phản hồi cần dùng để điều chỉnh rate.

## Hoàn tất khi

Bạn giải thích được các khái niệm chính bằng sơ đồ path, nhận diện được một nhầm lẫn phổ biến và nêu được cách kiểm tra bằng metric phù hợp.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
