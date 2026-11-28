# Mẫu 11: Phong bì hoa nở (phongbi, nhóm Sinh nhật)

## Kịch bản
1. Mở thiệp: phong bì kín (thân + nắp trang trí) nằm trên bàn gỗ. Sau 6 giây không chạm: chữ nhắc + vòng sáng.
2. Chạm phong bì: nắp lật lên, lộ mặt trong màu kem trơn, thiệp ló lên một phần rồi dừng.
3. Chờ nắp mở hết (+0,5 giây), chạm lần nữa (sau 6 giây nhắc lần hai): thiệp trượt lên, 7 bông hoa nở lần lượt kèm tiếng chuông.
4. Hoa nở xong: lấp lánh vàng, nhạc Happy Birthday bằng chuông, chữ hiện trên thiệp: lời chúc, tên người nhận, lời nhắn riêng, "Thương gửi" + link tải app + nút Xem lại.

## Hình
- Anh gửi: nắp (`flap`), thân phong bì (`body`), nền bàn (`bg`), 6 loại hoa (lily, cẩm chướng kem, mẫu đơn, cosmos, hồng, oải hương). Oải hương dùng 2 lần (một bên lật gương) để đủ 7 bông.
- Tự làm: mặt trong nắp (`flapback`, kem trơn cùng màu nắp), mặt trong phong bì (CSS).
- Thiệp có lời chúc: `card3.webp` của mẫu birthday.

## Chỉnh nhanh (`docs/phongbi/index.html`)
- Hoa: mảng `FL` (w/h/cx/cy theo khung 360x640, `r` độ nghiêng, `z` lớp, `t` độ trễ nở).
- Vị trí phong bì: biến CSS `--ex --ey --ew --eh` ở `.stage`.
- Độ cao thiệp cuối: `topEnd` trong `rise()`; thiệp ló lúc đầu: `34*s` trong `openFlap()`.
- Chữ trên thiệp: `#tx` (left/right/top); vùng tối đa cho `fit()` là 38,5cqw.
