# VPC và các ranh giới mạng ảo

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

## Mục tiêu

Bạn sẽ nhìn Virtual Private Cloud như một mạng ảo có ranh giới, địa chỉ, route table và đường ra ngoài được thiết kế rõ ràng.

## Nguồn và phạm vi

- [Nguồn chính thức 1](https://docs.aws.amazon.com/vpc/latest/userguide/how-it-works.html), đọc ngày 2026-12-20.
- [Nguồn chính thức 2](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html), đọc ngày 2026-12-20.
- [Nguồn chính thức 3](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html), đọc ngày 2026-12-20.

Bài học dùng các tài liệu trên làm nguồn duy nhất. Đây là mô phỏng kiến trúc và luồng. Không chạy lệnh, không tạo tài nguyên cloud, không triển khai cluster.

## Ý chính

- VPC là mạng ảo được cô lập logic trong cloud.
- Subnet chia dải địa chỉ của VPC và gắn với route table.
- Route table quyết định đích và target của traffic.
- Internet gateway và NAT gateway tạo hai kiểu đường ra với ranh giới khác nhau.

## Hãy tự nhớ

Lần theo một kết nối từ private subnet tới API bên ngoài qua NAT và quay về.

## Thực hành 45 phút

Vẽ một VPC có public subnet chứa load balancer, private subnet chứa application và database. Đánh dấu route table, internet gateway, NAT gateway và chiều khởi tạo của từng kết nối.

## Hoàn tất khi

Bạn giải thích được sáu lăng kính trong bài, vẽ được flow chính và nêu được một trade-off có điều kiện.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

## Bài tương tác

Mở [lesson-data.json](lesson-data.json) hoặc [01-vpc.html](01-vpc.html).
