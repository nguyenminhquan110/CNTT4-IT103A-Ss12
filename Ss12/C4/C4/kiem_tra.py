"""Bài C4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
Script đọc mã như đã viết. Bố cục thật (số phần tử mỗi dòng, bề rộng, cuộn ngang) xem bằng chế độ thiết bị của trình duyệt.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C4")
k.bo_khung(tieu_de="Chợ phiên đồ cũ Góc Phố")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s11()
k.nhom("Khối truy vấn phương tiện")
k.co_khoi_s11("Có khối @media (min-width: 768px) hợp lệ, không thêm điều kiện khác", (768,))
k.khoi_sau_goc_s11()
k.uu_tien_dien_thoai_s11()
k.nhom("Bản điện thoại (390 px)")
with k.be_rong(390):
    k.hop_huong_dong(".stall-list", "Ở 390 px bốn khu xếp thành cột", huong="column")
    k.kieu_thang_s10(".market-title", {"font-size": "1.75rem"}, "Ở 390 px tiêu đề chợ cỡ 1.75rem")
k.nhom("Từ 768 px")
for w in (768, 1280):
    with k.be_rong(w):
        k.hop_huong_dong(".stall-list", f"Ở {w} px bốn khu nằm một hàng", huong="row")
        k.phan_tu_co_gian(".stall", f"Ở {w} px bốn khu chia đều bề ngang (hệ số giãn 1)", gian_toi_thieu=1, so=4)
        k.kieu_thang_s10(".market-title", {"font-size": "2.5rem"}, f"Ở {w} px tiêu đề chợ cỡ 2.5rem")
k.ket_luan()
