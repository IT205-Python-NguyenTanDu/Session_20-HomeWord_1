# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

#Hàm tính toán KDA 
def calculate_kda(name, kills, deaths, assists):
    try:
        kda = (int(kills)+int(assists))/int(deaths)
    except ValueError:
        print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
    except ZeroDivisionError:
        print(f"uyển thủ {name}: KDA hoàn hảo (Perfect Game)!")
    else:
        print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")

# Hàm xử lý dồn cục, đặt tên biến kém
def tinh_toan(list_gamer):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for gamer in list_gamer:
        name = gamer[0]
        kills = gamer[1]
        deaths = gamer[2]
        assists = gamer[3]
        calculate_kda(name, kills, deaths, assists)

# Chạy hệ thống
tinh_toan(data)
