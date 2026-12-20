# Chương 6 — Độ tin cậy và tắc nghẽn

[Mở bài tương tác](reliability-and-congestion.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Phân biệt mất dữ liệu trên một link với tắc nghẽn ở tài nguyên dùng chung, rồi nhận ra cách phản hồi giúp giao thức điều chỉnh.

## Ý chính

- Reliable transfer có thể dùng acknowledgment và timer; khi frame chưa được xác nhận đúng lúc, sender có thể truyền lại. [Connecting two hosts](https://beta.computer-networking.info/syllabus/default/principles/reliability.html)
- Nhiều luồng cùng dùng một bottleneck link có thể làm hàng đợi, độ trễ và retransmissions tăng. [Sharing resources](https://beta.computer-networking.info/syllabus/default/principles/sharing.html)
- Congestion control điều chỉnh transmission rate theo feedback để tránh quá tải, dùng link hiệu quả và chia sẻ công bằng hơn. [Sharing resources](https://beta.computer-networking.info/syllabus/default/principles/sharing.html)

## Hãy tự nhớ

Một frame bị mất trên link và một link đang quá tải có triệu chứng nào giống nhau, và khác nhau ở điểm nào?

## Thực hành 45 phút

Vẽ một sender, một router có buffer, một link nhanh và một link chậm. Đánh dấu ACK, timeout, retransmission và bottleneck. Viết một câu nêu phản hồi nào giúp sender đổi hành vi.

## Hoàn tất khi

Bạn phân biệt được retransmission để phục hồi dữ liệu với congestion control để điều chỉnh tốc độ gửi.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): ACK, Retransmission, Bandwidth, Bottleneck link, Congestion, Congestion control.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
