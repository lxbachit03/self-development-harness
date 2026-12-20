# Kiến trúc mạng cloud

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

## Mục tiêu

Bạn sẽ nối các khái niệm VPC thành một kiến trúc cloud có phân vùng, đường đi và chính sách rõ ràng, chỉ mô phỏng trên giấy.

## Nguồn và phạm vi

- [Nguồn chính thức 1](https://docs.cloud.google.com/vpc/docs/overview), đọc ngày 2026-12-20.
- [Nguồn chính thức 2](https://docs.cloud.google.com/architecture/best-practices-vpc-design), đọc ngày 2026-12-20.
- [Nguồn chính thức 3](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-getting-started.html), đọc ngày 2026-12-20.

Bài học dùng các tài liệu trên làm nguồn duy nhất. Đây là mô phỏng kiến trúc và luồng. Không chạy lệnh, không tạo tài nguyên cloud, không triển khai cluster.

## Ý chính

- VPC network, subnet, route và firewall là các lớp kiểm soát khác nhau.
- Cloud có thể dùng vùng và zone để đặt tài nguyên theo mục tiêu sẵn sàng.
- Public ingress, private east-west và outbound egress cần được vẽ riêng.
- Kiến trúc tốt bắt đầu từ ranh giới và luồng, rồi mới chọn dịch vụ.

## Hãy tự nhớ

Lần theo request vào public load balancer rồi tới private backend và response quay ra.

## Thực hành 45 phút

Thiết kế mạng cho web, application và database. Vẽ public ingress, private subnets, routes, firewall boundaries và một kết nối tới on-premises.

## Hoàn tất khi

Bạn giải thích được sáu lăng kính trong bài, vẽ được flow chính và nêu được một trade-off có điều kiện.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

## Bài tương tác

Mở [lesson-data.json](lesson-data.json) hoặc [02-cloud-network-architecture.html](02-cloud-network-architecture.html).
