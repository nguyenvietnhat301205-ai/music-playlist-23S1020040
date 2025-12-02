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
    def add_song():
    print("\n--- THÊM BÀI HÁT MỚI ---")
    title = input("Nhập tên bài hát: ")
    artist = input("Nhập tên ca sĩ: ")
    try:
        duration = int(input("Nhập thời lượng (giây): "))
        # Lưu bài hát dưới dạng Dictionary
        song = {'title': title, 'artist': artist, 'duration': duration}
        songs.append(song)
        print(f"-> Đã thêm bài hát '{title}' của '{artist}' vào playlist.")
    except ValueError:
        print("-> Lỗi: Thời lượng phải là số nguyên (ví dụ: 240).")
        def view_playlist():
    print("\n--- DANH SÁCH PHÁT ---")
    if not songs:
        print("Playlist hiện đang trống.")
    else:
        print(f"Tổng số bài hát: {len(songs)}")
        print("-" * 30)
        # Duyệt qua list songs và in thông tin theo định dạng yêu cầu
        for i, song in enumerate(songs, 1):
            print(f"{i}. {song['title']} - {song['artist']} ({song['duration']}s)")
        print("-" * 30)
        def main():
    while True:
        # ... (menu giữ nguyên)
        
        # ...
        elif choice == '2':
            view_playlist() # <--- Cập nhật dòng này
        elif choice == '3':
            print("Chức năng tìm bài hát đang được phát triển...") # Giữ nguyên khung cũ
        # ...
        