from pypdf import PdfReader
import os


class Check:

    def __self__(self):
        self.path = None
        self.file = None
        self.folder = None
        self.reader = None

    def show_list(self):
        while True:
            self.path = input('what path do you want show?')
            if self.path == 'keluar':
                break
            for index, file_name in enumerate(os.listdir(self.path)):
                if file_name.lower().endswith('pdf'):
                    print(index, file_name)
            while True:
                select_file = input('Do you want open file?[y/n]')
                if select_file.lower() == 'n':
                    return
                elif select_file.lower() == 'y':
                    number_file = int(input('select number file?:'))
                    file = os.listdir(self.path)[number_file]
                    self.folder = os.path.join(self.path, file)
                    self.open_file()
                    find_word = input('Do you want to find word?[y/n]')
                    if find_word == 'y':
                        self.find()
                else:
                    print('you wrong type')

    def open_file(self):
        self.reader = PdfReader(self.folder)
        for page in self.reader.pages:
            print(page.extract_text())

    def find(self):
        word = input('what word do you want find?')
        for page in self.reader.pages:
            text = page.extract_text()
            if text and word in text.lower():
                break
        print('Founded')


while True:
    try:
        test = Check()
        test.show_list()
    except FileNotFoundError:
        print(f'folder path tidak ditemukan')
