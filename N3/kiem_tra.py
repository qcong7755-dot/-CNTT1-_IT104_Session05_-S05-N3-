"""Bài N3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DanhSachPhong
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

# Các cách viết đều chấp nhận cho từng nhóm mục của lịch (chỉ chạm danh sách lịch thi đấu)
CAP_1 = (".schedule > li", ".schedule li")
CAP_2 = (".schedule ul", ".schedule li ul", ".schedule > li > ul", ".schedule ul li", ".schedule li li", ".schedule ul > li",
         ".schedule > li > ul > li", ".schedule li ul li", ".schedule li > ul", ".schedule li > ul > li", "li li", "ul ul li", "ul ul",
         "li ul", "li ul li", "ul li ul", "ul li li")

k = BaiKiemCss(__file__, "N3")
k.bo_khung(tieu_de="Ngày hội thể thao khu phố Cầu Tre")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.lien_ket_trong_trang()
k.nhom("Tệp CSS")
k.co_lop("schedule", "Danh sách lịch thi đấu giữ lớp schedule", the="ul", so=1)
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.kiem_tep_css()
k.nhom("Các phần đề yêu cầu")
k.quy_tac_nhom(["h1", "h2"], {"font-family": DanhSachPhong("Tahoma", "sans-serif", can_co_san=False), "color": "#1b4f72"},
               "Một quy tắc nhóm h1, h2: Tahoma, họ chung sans-serif; màu #1b4f72")
k.quy_tac(CAP_1, {"font-weight": "700", "color": "#1b4f72"}, "Mốc giờ (mục cấp 1 của lịch): đậm 700, màu #1b4f72")
k.quy_tac(CAP_2, {"font-weight": "400", "color": "#3d3d3d"}, "Trận đấu (mục cấp 2 của lịch): chữ thường 400, màu #3d3d3d")
k.khong_quy_tac(("li", "ul li", "ul > li", "ul"), "font-weight", "Không đổi độ đậm của mọi danh sách (li, ul li, ul > li, ul)",
                "Bộ chọn này đổi cả danh sách giải thưởng và lưu ý; đề yêu cầu giữ nguyên hai danh sách đó.")
k.ket_luan()
