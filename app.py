import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cau hinh trang web
st.set_page_config(page_title="Quan ly diem sinh vien")

# Tieu de
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tao du lieu
data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha",
               "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 8, 7, 9, 10]
}

df = pd.DataFrame(data)

# 2. Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 3. Xep loai
def xep_loai(d):
    if d >= 8.5:
        return "Gioi"
    elif d >= 7:
        return "Kha"
    elif d >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. Hien thi bang diem
st.subheader("BANG DIEM SINH VIEN")
st.dataframe(df, use_container_width=True)

# 5. Thong ke
st.subheader("THONG KE KET QUA")

st.metric(
    "Diem trung binh lop",
    round(df["Tong_ket"].mean(), 2)
)

cao = df.loc[df["Tong_ket"].idxmax()]
thap = df.loc[df["Tong_ket"].idxmin()]

st.write("Sinh vien cao nhat:", cao["Ho_ten"],
         round(cao["Tong_ket"], 2))

st.write("Sinh vien thap nhat:", thap["Ho_ten"],
         round(thap["Tong_ket"], 2))

st.write("So sinh vien dat:",
         (df["Tong_ket"] >= 5).sum())

# 6. Chon sinh vien
st.subheader("TRA CUU SINH VIEN")

ten = st.selectbox("Chon sinh vien:", df["Ho_ten"])

sv = df[df["Ho_ten"] == ten].iloc[0]

st.write("Ho ten:", sv["Ho_ten"])
st.write("Chuyen can:", sv["Chuyen_can"])
st.write("Giua ky:", sv["Giua_ky"])
st.write("Cuoi ky:", sv["Cuoi_ky"])
st.write("Tong ket:", round(sv["Tong_ket"], 2))
st.write("Xep loai:", sv["Xep_loai"])

# 7. Ve bieu do bang Matplotlib
st.subheader("BIEU DO DIEM TONG KET")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten sinh vien")
ax.set_title("DIEM TONG KET CUA 10 SINH VIEN")
ax.set_xlim(0, 10)

st.pyplot(fig)
plt.close(fig)

# 8. Thong tin nguoi tao
st.caption("Người tạo: TRẦN BÙI ANH LĨNH - MSSV: 051208007536")
