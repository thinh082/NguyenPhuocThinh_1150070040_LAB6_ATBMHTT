# 1. Bien va chuoi
tenBai = "Lab 6"
congWeb = 8080
print("Ten bai:", tenBai)
print(f"Cong web: {congWeb}")

# 2. Dieu kien if / elif / else
duongDan = "/admin"
if duongDan == "/":
    print("Day la trang chu")
elif duongDan == "/admin":
    print("Day la trang quan tri")
else:
    print("Khong tim thay trang")

# 3. Vong lap for
for soCong in [80, 443, 8080]:
    print("Kiem tra cong", soCong)

# 4. Ham don gian
def chaoBan(ten):
    return "Xin chao " + ten

print(chaoBan("sinh vien"))

# 5. Tu dien (dict)
dsTrang = {"/": "index.html", "/admin": "admin.html"}
print(dsTrang.get("/admin"))
print(dsTrang.get("/abc"))

# 6. Bat loi try / except
try:
    giaTriSo = int("abc")
except ValueError:
    print("Loi: 'abc' khong phai la so")
