import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
# Tạo dữ liệu
data = {
    "Ho_ten": ["Vy", "Ngọc", "Nhi", "Yến", "Phát",
               "Hiền", "Trí", "Thiên", "Thư", "Trúc"],
    "Chuyen_can" : [8, 9, 8.5, 8, 6, 7.5, 7, 6.5, 9.5, 8],
    "Giua_ky" : [9.5, 8, 9, 7.5, 6, 7, 6.5, 9, 8.5, 7],
    "Cuoi_ky" : [9, 8.5, 7.5, 8, 7, 8, 6, 6.5, 9.5, 9],
    "Tong_ket" : [8.95, 8.45, 8.15, 7.85, 6.5, 7.6, 6.35, 7.25, 9.2, 8.2]
    }
df = pd.DataFrame(du_lieu)
# Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# Xếp loại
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

# Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")

st.dataframe(
    df.rename(columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại"
    }),
    use_container_width=True,
    hide_index=True
)

# Thống kê
st.subheader("Thống kê kết quả")

st.metric("Điểm trung bình lớp",
          round(df["Tong_ket"].mean(), 2))

st.metric("Số sinh viên đạt",
          int((df["Tong_ket"] >= 5).sum()))

sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]

st.write("Sinh viên cao nhất:",
         sv_max["Ho_ten"], sv_max["Tong_ket"])

st.write("Sinh viên thấp nhất:",
         sv_min["Ho_ten"], sv_min["Tong_ket"])

# Chọn sinh viên
st.subheader("Tra cứu thông tin sinh viên")

ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])

sv = df[df["Ho_ten"] == ten].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")

ax.set_xlim(0, 10)
ax.invert_yaxis()

st.pyplot(fig)

# Thông tin người thực hiện
st.markdown("---")

st.caption(
    "Võ Nguyễn Tường Vy"
    " | MSSV: 082308013986"
)
