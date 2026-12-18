## N3. Lịch thi đấu ngày hội thể thao khu phố

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: nhóm bộ chọn, bộ chọn hậu duệ, bộ chọn con trực tiếp, độ ưu tiên (Lesson 03); kế thừa (Lesson 02)

**Bối cảnh.** Tổ dân phố số 5 khu Cầu Tre đăng lịch ngày hội lên trang. Lịch là danh sách hai cấp: mốc giờ, bên dưới là các trận. Người xem cần lướt thấy ngay mốc giờ; các trận đọc như chữ thường. Trang còn hai danh sách khác (giải thưởng, lưu ý) phải giữ nguyên như hiện tại.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N3, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Viết `css/style.css` (đã nối sẵn). Không sửa HTML; không dùng id dù trang có id cho liên kết trong trang.

- `h1`, `h2` viết chung một quy tắc: phông Tahoma, dự phòng họ chung không chân; màu `#1b4f72`.
- Mốc giờ (mục cấp 1 của lịch): đậm 700, màu `#1b4f72`.
- Các trận (mục cấp 2 của lịch): chữ thường 400, màu `#3d3d3d`.
- Danh sách giải thưởng và lưu ý: không đổi.

Tệp phát: `N3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** `css/style.css` và `tra_loi.md`: với mỗi quy tắc, ghi bộ chọn, số phần tử khớp trên trang, và một câu vì sao không dùng bộ chọn rộng hơn. Kiểm ở ngăn Computed:

| Phần tử | Kiểu tính toán |
|---|---|
| "7 giờ 30: Kéo co" | `font-weight: 700`, `color: rgb(27, 79, 114)` |
| "Tổ 1 gặp Tổ 2" | `font-weight: 400`, `color: rgb(61, 61, 61)` |
| "Đội nhất kéo co..." | `font-weight: 400`, `color: rgb(0, 0, 0)` |

**Tự kiểm.** Trong thư mục `N3`, chạy `python kiem_tra.py` (macOS, Linux: `python3 kiem_tra.py`).
