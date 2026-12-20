# Chương 8 — OSI model: bảy lớp và mô hình năm lớp

[Mở bài tương tác](02-osi-model.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích bảy lớp OSI theo thứ tự, nhận ra bốn lớp dưới gần với bốn lớp dưới trong mô hình năm lớp CNP3 dùng, và nói được vì sao OSI tách thêm Session layer cùng Presentation layer.

## Vị trí trong lộ trình

Đây là chương mở rộng sau lộ trình bảy ngày. CNP3 dùng mô hình năm lớp làm khung chính; chương này giúp bạn so sánh khung đó với mô hình OSI. [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html)

## Ý chính

- Các mô hình tham chiếu giúp mô tả giao thức và dịch vụ trong mạng. OSI là một trong những mô hình có ảnh hưởng lớn, gắn với công việc chuẩn hóa mạng của ISO. [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html)
- CNP3 xem mô hình năm lớp của mình là phiên bản giản lược của OSI. Bốn lớp dưới của OSI gần với Physical, Datalink, Network và Transport; phía trên, OSI tách phần ứng dụng thành Session, Presentation và Application. [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html)
- Từ dưới lên, bảy lớp là Physical → Datalink → Network → Transport → Session → Presentation → Application. Khi so với mô hình năm lớp, điểm khác chính của phần trên là hai chức năng Session và Presentation được trình bày thành lớp riêng. [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html)
- Session layer tổ chức và đồng bộ hội thoại, quản lý trao đổi dữ liệu cho Presentation layer; Presentation layer cung cấp cách biểu diễn chung cho dữ liệu giữa các máy có cách lưu trữ khác nhau. Application layer chứa các cơ chế không thuộc hai lớp đó. [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html)

## Hãy tự nhớ

Một bạn nói: “Mô hình năm lớp CNP3 chính là OSI nhưng bỏ hai lớp.” Phần nào trong câu đó có cơ sở, và bạn cần sửa cách nói ở điểm nào? Hãy trả lời bằng lời của bạn trước khi đọc lại phần ý chính.

## Thực hành 45 phút

Vẽ hai cột: mô hình năm lớp CNP3 và mô hình bảy lớp OSI. Xếp các lớp từ dưới lên, nối bốn lớp dưới gần tương ứng, rồi chỉ ra lớp ứng dụng năm lớp được phân thành ba lớp nào trong OSI. Viết thêm một câu về vai trò của Session layer và một câu về Presentation layer.

## Hoàn tất khi

Bạn kể đúng bảy lớp OSI từ dưới lên, phân biệt được mô hình năm lớp CNP3 với OSI, và nêu được chức năng riêng của Session layer cùng Presentation layer theo nguồn.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): Reference model, OSI (Open Systems Interconnection) model, ISO, Five-layer model, Session layer, Presentation layer, Application layer.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
