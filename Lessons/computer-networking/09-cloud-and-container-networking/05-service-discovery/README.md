# Service discovery

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

## Mục tiêu

Bạn sẽ học cách hệ thống dùng identity, catalog, DNS và health check để tìm dịch vụ động thay vì hard-code IP và port.

## Nguồn và phạm vi

- [Nguồn chính thức 1](https://developer.hashicorp.com/consul/docs/use-case/service-discovery), đọc ngày 2026-12-20.
- [Nguồn chính thức 2](https://developer.hashicorp.com/consul/docs/concept/catalog), đọc ngày 2026-12-20.
- [Nguồn chính thức 3](https://developer.hashicorp.com/consul/docs/discover/dns), đọc ngày 2026-12-20.
- [Nguồn chính thức 4](https://kubernetes.io/docs/concepts/services-networking/service/), đọc ngày 2026-12-20.

Bài học dùng các tài liệu trên làm nguồn duy nhất. Đây là mô phỏng kiến trúc và luồng. Không chạy lệnh, không tạo tài nguyên cloud, không triển khai cluster.

## Ý chính

- Service discovery thay địa chỉ tĩnh bằng service identity và catalog động.
- Instance đăng ký cùng health check; consumer truy vấn DNS/API để tìm endpoint khỏe.
- Client-side và server-side discovery đặt trách nhiệm chọn instance ở nơi khác nhau.
- DNS giảm thay đổi ứng dụng, nhưng cache và consistency tạo trade-off.

## Hãy tự nhớ

Lần theo flow khi instance bị unhealthy sau khi consumer đã cache kết quả.

## Thực hành 45 phút

Vẽ consumer gọi `payments` khi có ba instance, một instance unhealthy. So sánh client-side discovery với server-side discovery và đánh dấu catalog, health check, DNS.

## Hoàn tất khi

Bạn giải thích được sáu lăng kính trong bài, vẽ được flow chính và nêu được một trade-off có điều kiện.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

## Bài tương tác

Mở [lesson-data.json](lesson-data.json) hoặc [05-service-discovery.html](05-service-discovery.html).
