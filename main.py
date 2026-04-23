import streamlit as st, pandas as pd
# Cấu hình trang
st.set_page_config(page_title="Dự án Pandas: Quản lý Trà Sữa", page_icon=":smile:", layout="wide")

st.title("Dự án Thực hành: Phân tích Dữ liệu Cửa hàng Trà Sữa")
st.write("Dự án này giúp ôn tập các thao tác xử lý dữ liệu cơ bản với thư viện Pandas.")

st.divider()
# 1. DỮ LIỆU BAN ĐẦU
st.header("1. Dữ liệu ban đầu")
data = {
    'Tên món': ['Trà sữa', 'Hồng trà', 'Sữa tươi', 'Trà đào'],
    'Gia_ban(VND)': [25000, 30000, 35000, 28000],
    'So_luong': [50, 30, 45, 20]
}
df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True)

# 2. COPY DỮ LIỆU để thực hành các mục 3-4-5

data_coppy = data.copy()
# 3. THÊM HÀNG (Thêm món mới vào menu)
st.header("2. Thêm món mới (Thêm hàng)")
mon_moi = pd.DataFrame({
    'Tên món': ['Trà xanh'],
    'Gia_ban(VND)': [32000],
    'So_luong': [15]
})
# thêm hàng mới
data_coppy = pd.concat([data_coppy, mon_moi], ignore_index = True)
st.dataframe(data_coppy, use_container_width=True)

# 4. PHÉP TÍNH & THÊM CỘT (Tính Doanh thu)
st.header("3. Tính toán và Thêm cột mới")
# Phép tính với 1 số: Giảm giá 2000 VNĐ cho tất cả các món để tri ân
data_coppy['Gia_sau_giam(VND)'] = data_coppy['Gia_ban(VND)'] - 2000


st.markdown("**Yêu cầu:** Tính `Doanh thu` = `Gia_sau_giam(VND)` $\\times$ `So_luong`")

# Phép nhân giữa 2 Series (cột)
data_coppy['Doanh_thu(VND)'] = data_coppy['Gia_sau_giam(VND)'] * data_coppy['So_luong']
#in bảng kq tính toán lên màn hình


# 5. TRUY XUẤT THÔNG TIN & TÌM MIN/MAX
st.header("4. Truy xuất thông tin & Thống kê")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Tìm Min / Max")
    # Tìm giá trị lớn nhất, nhỏ nhất
    doanh_thu_cao_nhat = 0 # cần sửa
    doanh_thu_thap_nhat = 0 # cần sửa

    st.success(f"Doanh thu cao nhất: **{doanh_thu_cao_nhat:,} VNĐ**")
    st.warning(f"Doanh thu thấp nhất: **{doanh_thu_thap_nhat:,} VNĐ**")

with col2:
    st.subheader("Truy xuất theo hàng (In menu)")
    # Vòng lặp iterrows() để in ra từng hàng: tên món: đã bán ...
    with st.expander("Xem chi tiết từng món trong Menu"):
        pass

# 6. SẮP XẾP DỮ LIỆU
st.header("5. Sắp xếp dữ liệu")
st.markdown("**Yêu cầu:** Sắp xếp bảng dữ liệu theo `Doanh thu` giảm dần để tìm ra món mang lại nhiều tiền nhất.")
