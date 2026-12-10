# yl8
# Kirjutada programm, mis kontrollib, kas antud positiivne täisarv on liig- või lihtaasta number.
# Aasta on liigaasta kui ta jagub neljasajaga või aasta jagub neljaga ja aasta ei jagu sajaga.

year = int(input('Sisesta astaarv: '))

if year % 400 == 0 or year % 4 == 0 and year % 100 != 0:
    print(year, 'on liigaasta.')
else:
    print(year, 'on lihtaasta.')