# playlist.py
# Biến toàn cục để lưu trữ dữ liệu playlist
songs = []

# Khai báo các hàm sẽ được phát triển sau
def add_song():
    print("Chức năng thêm bài hát đang được phát triển...")

def view_playlist():
    print("Chức năng xem danh sách phát đang được phát triển...")

def search_by_artist():
    print("Chức năng tìm bài hát đang được phát triển...")

def main():
    while True:
        print("\n--- MUSIC PLAYLIST MANAGER (v0.1) ---")
        print("1. Thêm bài hát")
        print("2. Xem danh sách phát")
        print("3. Tìm bài hát theo ca sĩ")
        print("4. Thoát")
        
        choice = input("Chọn chức năng: ")
        
        if choice == '1':
            add_song()
        elif choice == '2':
            view_playlist()
        elif choice == '3':
            search_by_artist()
        elif choice == '4':
            print("Kết thúc chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()
    # Đặt hàm này sau hàm view_playlist()
def search_by_artist():
    print("\n--- TÌM BÀI HÁT THEO CA SĨ ---")
    if not songs:
        print("Playlist trống, không thể tìm kiếm.")
        return

    search_name = input("Nhập tên ca sĩ cần tìm: ").strip().lower()
    
    # Tìm kiếm không phân biệt chữ hoa/thường
    found_songs = [s for s in songs if search_name in s['artist'].lower()]
    
    if found_songs:
        print(f"\n-> Tìm thấy {len(found_songs)} bài hát của ca sĩ/có từ khóa '{search_name}':")
        for song in found_songs:
             print(f"- {song['title']} ({song['duration']}s)")
    else:
        print(f"-> Không tìm thấy bài hát nào chứa tên '{search_name}'.")

# Cập nhật trong hàm main()
def main():
    while True:
        # ...
        elif choice == '3':
            search_by_artist() # <--- Cập nhật dòng này
        # ...
    