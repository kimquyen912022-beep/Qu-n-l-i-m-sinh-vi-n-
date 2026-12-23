#1. Tạo frame
import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Ho_ten': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyen_can': [8.5, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 10.0],
    'Giua_ky': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.0, 9.0],
    'Cuoi_ky': [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 6.5, 7.5, 9.0]
}

df = pd.DataFrame(data)
print("--- BẢNG DỮ LIỆU BAN ĐẦU ---")
print(df)

#2. Tính điểm tổng kết
df['Tong_ket'] = 0.2 * df['Chuyen_can'] + 0.3 * df['Giua_ky'] + 0.5 * df['Cuoi_ky']
df['Tong_ket'] = df['Tong_ket'].round(2)

# Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

print("\n--- BẢNG ĐIỂM SAU KHÁM VÀ XẾP LOẠI ---")
print(df)

#3. Thống kê
dtb_lop = df['Tong_ket'].mean()
sv_max = df.loc[df['Tong_ket'].idxmax()]
sv_min = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5).sum()

print("\n--- KẾT QUẢ THỐNG KÊ ---")
print(f"Điểm tổng kết trung bình của lớp: {dtb_lop:.2f}")
print(f"Sinh viên điểm cao nhất: {sv_max['Ho_ten']} ({sv_max['Tong_ket']} điểm)")
print(f"Sinh viên điểm thấp nhất: {sv_min['Ho_ten']} ({sv_min['Tong_ket']} điểm)")
print(f"Số sinh viên đạt (>= 5): {so_sv_dat}/10 sinh viên")

#4. Trực quan hóa
plt.figure(figsize=(9, 5))
plt.bar(df['Ho_ten'], df['Tong_ket'], color='#4a90e2')
plt.title('BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA SINH VIÊN', fontsize=14, fontweight='bold')
plt.xlabel('Tên sinh viên', fontsize=12)
plt.ylabel('Điểm tổng kết', fontsize=12)
plt.ylim(0, 10)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
