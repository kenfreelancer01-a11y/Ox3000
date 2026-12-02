OXFORD 3000 – BẢN GÓI MEDIA (ít file, dễ up lên GitHub)

Âm thanh và ảnh đã được gom thành 7 file trong media/pack (a0-a3.bin, i0-i2.bin), nên tổng cộng chỉ còn khoảng 20 file.

CÁCH ĐƯA LÊN GITHUB (giao diện web, không cần Git)
1) Giải nén Oxford3000_App_v4.zip trên máy tính.
2) Vào repo GitHub -> Add file -> Upload files.
3) Kéo TOÀN BỘ nội dung bên trong thư mục (index.html, data.js, mediaidx.js, sw.js, manifest.json, các icon-*.png, và thư mục media) vào ô upload. Chờ upload xong rồi Commit changes.
   Nếu GitHub không nhận kéo thả thư mục: tạo bằng tay: Add file -> Create new file, gõ  media/pack/x  để tạo thư mục, hoặc upload các file .bin ở lượt riêng (7 file).
4) Chờ tab Actions báo xanh (1-3 phút), mở app, vào Cài đặt -> Xóa bộ nhớ đệm -> Kiểm tra.

Chạy trên máy tính: nhấp đúp index.html không phát được âm thanh do trình duyệt chặn đọc file cục bộ; hãy dùng  python3 serve.py  rồi mở http://localhost:8000
