# Mẫu 12: Bồ câu mừng sinh nhật (bocausn, nhóm Sinh nhật)

## Kịch bản
1. Chim bồ câu ngậm bìa thiệp (bìa của thiệp nen) bay qua bay lại trên nền vàng, hoa rơi nhẹ và thưa. Sau 8 giây không chạm: chữ nhắc chạm vào tấm thiệp.
2. Chạm chim: bìa thiệp rơi khỏi mỏ, phóng to vừa khít màn hình, thành bìa "Gửi: {to}". Chờ 2 giây mới chạm được; sau 6 giây không chạm: nhắc + vòng sáng.
3. Chạm bìa: lật trang sang thiệp sinh nhật có bánh, ngọn nến cháy sáng. Sau 6 giây không chạm: nhắc chạm nến.
4. Chạm ngọn nến: pháo giấy kim tuyến nổ, che gần kín màn hình rồi tan.
5. Hoa nở viền kín quanh thiệp, rồi chuông, nhạc Happy Birthday, chữ chúc, tên người nhận, lời nhắn riêng, "Thương gửi" + link tải + nút Xem lại.

## Hình (toàn bộ lấy lại, không có hình tạm)
Chim (bocau), hoa (phongbi), bìa (nen/cover), nền vàng (birthday), thiệp bánh + nến (nen/s1).

## Chỉnh nhanh (`docs/bocausn/index.html`)
- Vị trí ngọn nến: hằng `FLAME` (và nhãn chạm bán kính 38).
- Pháo giấy: `launchConf()` (số mảnh, tốc độ), thời gian `5.2` giây trong `cframe()`.
- Hoa viền: khối `BORD` (`STEP`, kích thước `w`), tốc độ nở `per` trong `pop()`.
- Hoa rơi: số bông (vòng `pspawn`), tốc độ `v`.
