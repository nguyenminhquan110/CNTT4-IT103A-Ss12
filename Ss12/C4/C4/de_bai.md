## C4. Khối truy vấn không chạy ở chợ phiên đồ cũ

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: điều kiện có đơn vị, thứ tự viết khối `@media` so với quy tắc gốc (Lesson 02, Session 05)

**Bối cảnh.** Chợ phiên đồ cũ Góc Phố đã có sẵn khối truy vấn cho màn hình rộng: bốn khu của chợ nằm một hàng chia đều, tiêu đề chợ to hơn. Nhưng mở ở 1280 px, trang vẫn y như trên điện thoại. Trình kiểm CSS báo một lỗi, trình duyệt không báo gì.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C4, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu C4, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu C4, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Tìm và sửa các chỗ làm khối không có tác dụng trong `css/style.css`; không thêm điều kiện mới, không dùng `!important`:

| Bề rộng | Hiển thị cần có |
|---|---|
| Dưới 768 px | Bốn khu xếp thành cột; tiêu đề chợ cỡ 1.75rem |
| Từ 768 px | Bốn khu một hàng, rộng bằng nhau; tiêu đề chợ cỡ 2.5rem |

Tệp phát: `C4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở chế độ thiết bị: ở 390 px bốn khu nằm bốn dòng, tiêu đề cao 72.8 px (hai dòng chữ cỡ 28 px); ở 768 px bốn khu cùng `y`, mỗi khu rộng 172 px; ở 1280 px mỗi khu rộng 300 px, tiêu đề cỡ 40 px.

**Tự kiểm.** Trong thư mục `C4`, chạy `python kiem_tra.py`.
