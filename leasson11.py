ramz_card = '1234'
mowjudi = 1000000
ramz = input('enter ur ramz: ')
if ramz == ramz_card:
    print(' WELCOME')
    while True:
        print('1. mowjudi')
        print('2. bardasht')
        print('3. varez')
        print('4. exit')
        entekhab = input('entekhab shoma: ')
        if entekhab == "1":
            print('mowjudi shoma:' , mowjudi)

        elif entekhab == "2":
            mablagh = int(input('mblagh bardasht: '))
            if mablagh <= mowjudi:
                mowjudi = mowjudi - mablagh
                print('bardasht movafagh')
                print('mowjudi jadid:' , mowjudi)
            else: 
                print('mowjodi kafi nest')

        elif entekhab == "3":
            mablagh = int(input('mablagh varez: ' ))
            mowjudi = mowjudi + mablagh
            print(' varez movafagh')
            print('mowjudi jadid:' , mowjudi)  

        elif entekhab == "4":
            print('ya Ali')
            break
        
    else:
        print('entekhb eshtba hast')
    
else:
    print('ramz ashtbah hast')  

   

