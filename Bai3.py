import os
import math
import datetime

def display_logistics(flight_list):
    print("----- DANH SACH CHUYEN BAY & HAU CAN -----")
    for index, flight in enumerate(flight_list, start=1):
        flight_id = flight["flight_id"]
        depart_time = flight["depart_time"]
        passengers = flight["passengers"]
        water_blocks = math.ceil(passengers / 10)
        print(f"{index}. Ma: {flight_id} | Khoi hanh: {depart_time} | So khach: {passengers} | Du phong: {water_blocks} thung nuoc.")

def check_duplicate_id(flight_id, flight_list):
    cleaned_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == cleaned_id:
            return True
    return False

def add_new_flight(flight_list):
    print("----- TIEP NHAN CHUYEN BAY MOI -----")
    flight_id = input("Nhap ma chuyen bay: ").strip().upper()
    
    if check_duplicate_id(flight_id, flight_list):
        print("Loi: Ma chuyen bay da ton tai tren he thong!")
        return

    try:
        passengers = int(input("Nhap so luong hanh khach: "))
        depart_time_str = input("Nhap thoi gian cat canh (YYYY-MM-DD HH:MM:SS): ")
        datetime.datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
        duration_min = int(input("Nhap so phut bay: "))
    except ValueError:
        print("Sai dinh dang du lieu hoac sai dinh dang thoi gian! Vui long nhap dung chuan YYYY-MM-DD HH:MM:SS")
        return

    new_flight = {
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    }
    flight_list.append(new_flight)
    print(f">> Them chuyen bay {flight_id} thanh cong!")

def calculate_flight_eta(flight_list):
    print("----- TINH TOAN THOI GIAN HA CANH (ETA) -----")
    flight_id_input = input("Nhap ma chuyen bay can tinh: ").strip().upper()
    
    target_flight = None
    for flight in flight_list:
        if flight["flight_id"] == flight_id_input:
            target_flight = flight
            break
            
    if target_flight is None:
        print("Loi: Khong tim thay ma chuyen bay nay!")
        return

    depart_time_str = target_flight["depart_time"]
    duration_min = target_flight["duration_min"]
    
    depart_datetime = datetime.datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
    eta_datetime = depart_datetime + datetime.timedelta(minutes=duration_min)
    
    print(f"-> Chuyen bay {flight_id_input} cat canh luc: {depart_time_str}")
    print(f"-> Thoi gian ha canh du kien (ETA): {eta_datetime.strftime('%Y-%m-%d %H:%M:%S')}")

def create_log_directory(dir_name="aviation_logs"):
    print("----- KHOI TAO THU MUC HE THONG -----")
    if not os.path.exists(dir_name):
        print(f"[SYSTEM] Thu muc '{dir_name}' chua ton tai. Dang tien hanh khoi tao...")
        os.mkdir(dir_name)
        print("[SYSTEM] Tao thu muc thanh cong!")
    else:
        print(f"[SYSTEM] Thu muc '{dir_name}' duoc tim thay. Bo qua buoc khoi tao.")

def main():
    flights = [
        {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
        {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
    ]

    while True:
        print("===== HE THONG DIEU HANH BAY RIKKEI AVIATION =====")
        print("1. Hien thi lich trinh va Thong ke hau can")
        print("2. Tiep nhan chuyen bay moi")
        print("3. Tinh thoi gian ha canh du kien (ETA)")
        print("4. Khoi tao thu muc luu tru log he thong")
        print("5. Thoat chuong trinh")
        print("==================================================")
        
        try:
            choice = int(input("Nhap lua chon cua ban: "))
        except ValueError:
            print("Loi: Vui long nhap so tu 1 den 5!")
            print()
            continue

        if choice == 1:
            display_logistics(flights)
        elif choice == 2:
            add_new_flight(flights)
        elif choice == 3:
            calculate_flight_eta(flights)
        elif choice == 4:
            create_log_directory()
        elif choice == 5:
            print("Cam on ky su da su dung he thong!")
            break
        else:
            print("Lua chon khong hop le! Vui long chon tu 1 den 5.")
        print()

if __name__ == "__main__":
    main()