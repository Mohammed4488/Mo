list_filme = [
    ("paitakht", "sal: 1396", "amtiaz: 9.5"),
    ("akhrajiha", "sal: 1394", "amtiaz: 9.6"),
    ('jomong', "sal: 1383", "amtiaz: 9.2")
]
while True:
    print('1. نمایش فیلم ها')
    print('2. اضافه کردن فیلم')
    print('3. حزف فیلم')
    print('4. خروج')

    choice = input(':انتخاب کن:')

    if choice == "1":
        for filme in list_filme:
            print(filme)

    elif choice == "2":
        name = input("نام فیلم: ")
        year = input('سال ساخت: ')
        score = float(input('امتیاز: '))

        list_filme.append((name,year, score))
        print(' فیلم اضافه شد')
    elif choice == "3":
        name = input('انتخاب فیلم برای حزف: ')
        for filme in list_filme:
            if filme[0] == name:
                list_filme.remove((filme))
                print('فیلم حزف شد')
                break

    elif choice == "4":
        print("از برنامه خارج شدید")
        break
    else:
        print('اننتخاب شما اشتباه است')

                               

    
    