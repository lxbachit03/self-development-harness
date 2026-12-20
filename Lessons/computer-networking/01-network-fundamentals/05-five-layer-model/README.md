# Chương 2 — Mô hình năm lớp

[Mở bài tương tác](05-five-layer-model.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Nhìn mạng như các lớp dịch vụ nối tiếp nhau, thay vì một khối duy nhất.

## Ý chính

- Mô hình của CNP3 có năm lớp: application, transport, network, datalink và physical. [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html)
- Mỗi lớp trao đổi một đơn vị dữ liệu quen thuộc: application data, segment, packet, frame hoặc bits. [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html)
- Transport layer nằm giữa application và network, giúp ứng dụng dùng dịch vụ mạng bên dưới. [Transport layer](https://beta.computer-networking.info/syllabus/default/principles/transport.html)

## Hãy tự nhớ

Nếu một yêu cầu web được bọc lần lượt qua các lớp, lớp nào tạo segment, lớp nào tạo packet, và lớp nào truyền bits?

## Thực hành 45 phút

Vẽ năm lớp theo thứ tự. Dưới mỗi lớp, ghi một việc chính và đơn vị dữ liệu của lớp đó. Dùng một câu HTTP request làm ví dụ để đánh dấu dữ liệu đi xuống rồi đi lên.

## Hoàn tất khi

Bạn nêu đúng năm lớp theo thứ tự và phân biệt được đơn vị dữ liệu giữa ít nhất bốn lớp.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): Five-layer model, Application layer, Transport layer, Network layer, Datalink layer, Physical layer, Segment, Packet, Frame.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
