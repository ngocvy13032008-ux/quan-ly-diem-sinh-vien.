import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# TIÊU ĐỀ
st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê kết quả học tập")

# TẠO DỮ LIỆU
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10],
    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# XẾP LOẠI
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# HIỂN THỊ BẢNG ĐIỂM
st.subheader("1. Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# THỐNG KÊ
st.subheader("2. Thống kê kết quả học tập")

col1, col2, col3 = st.columns(3)

col1.metric("Điểm trung bình", round(df["Tong_ket"].mean(), 2))

cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]

col2.metric("Điểm cao nhất", cao_nhat["Tong_ket"])
col3.metric("Điểm thấp nhất", thap_nhat["Tong_ket"])

so_dat = (df["Tong_ket"] >= 5).sum()

st.write("Số sinh viên đạt:", so_dat, "/ 10")

st.write("Sinh viên cao nhất:", cao_nhat["Ho_ten"])
st.write("Sinh viên thấp nhất:", thap_nhat["Ho_ten"])

# CHỌN SINH VIÊN
st.subheader("3. Tra cứu thông tin sinh viên")

ten = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sinh_vien = df[df["Ho_ten"] == ten].iloc[0]

st.write("**Họ tên:**", sinh_vien["Ho_ten"])
st.write("**Điểm chuyên cần:**", sinh_vien["Chuyen_can"])
st.write("**Điểm giữa kỳ:**", sinh_vien["Giua_ky"])
st.write("**Điểm cuối kỳ:**", sinh_vien["Cuoi_ky"])
st.write("**Điểm tổng kết:**", sinh_vien["Tong_ket"])
st.write("**Xếp loại:**", sinh_vien["Xep_loai"])

# BIỂU ĐỒ
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)

st.pyplot(fig)

# THÔNG TIN NGƯỜI TẠO
st.markdown("---")
st.caption("Người thực hiện: [HUỲNH PHẠM NGỌC VỸ] - MSSV: []")
