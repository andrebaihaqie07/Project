from pypdf import PdfReader
import os


class Check:
    def __init__(self):
        self.folder_path = None
        self.pdf_files = []
        self.file_path = None
        self.reader = None

    def get_folder_path(self):
        while True:
            folder_path = input("What path do you want show? ")
            if folder_path.lower() == "keluar":
                return False

            if not os.path.isdir(folder_path):
                print("Folder path tidak ditemukan")
                continue

            self.folder_path = folder_path
            return True

    def get_pdf_files(self):
        self.pdf_files = [
            file_name for file_name in os.listdir(self.folder_path)
            if file_name.lower().endswith(".pdf")
        ]

        if not self.pdf_files:
            print("Tidak ada file PDF di folder ini")
            return False

        return True

    def show_list(self):
        for index, file_name in enumerate(self.pdf_files, start=1):
            print(index, file_name)

    def choose_file(self):
        while True:
            select_file = input("Do you want open file? [y/n] ")
            if select_file.lower() == "n":
                return False
            elif select_file.lower() == "y":
                try:
                    number_file = int(input("Select number file?: "))
                    if 1 <= number_file <= len(self.pdf_files):
                        selected_file = self.pdf_files[number_file - 1]
                        self.file_path = os.path.join(
                            self.folder_path, selected_file)
                        return True
                    else:
                        print("Nomor file tidak valid")
                except ValueError:
                    print("Input harus angka")
            else:
                print("Input harus y atau n")

    def open_file(self):
        self.reader = PdfReader(self.file_path)
        for page in self.reader.pages:
            text = page.extract_text()
            if text:
                print(text)

    def find_word(self):
        if not self.reader:
            print("File belum dibuka")
            return

        word = input("What word do you want find? ").lower()
        found_pages = []

        for index, page in enumerate(self.reader.pages, start=1):
            text = page.extract_text()
            if text and word in text.lower():
                found_pages.append(index)

        if found_pages:
            print(f"Kata ditemukan di halaman: {found_pages}")
        else:
            print("Tidak ditemukan")

    def run(self):
        while True:
            if not self.get_folder_path():
                print("Program selesai")
                break

            if not self.get_pdf_files():
                continue

            self.show_list()

            if not self.choose_file():
                print("Program selesai")
                break

            self.open_file()

            find_word = input("Do you want to find word? [y/n] ")
            if find_word.lower() == "y":
                self.find_word()


test = Check()
test.run()
