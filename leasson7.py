member = int(input('تعداد فرزند(3/2): '))
salary = float(input('enter ur salary: '))
if member >= 3:
    maliat = salary * 0
elif salary <= 10000:
    maliat = salary * 0
elif salary >= 10000 and(salary <= 25000):
    maliat = salary * 0.10
elif salary >=25000:
    maliat = salary * 0.25
net_salary = salary - maliat                
print('maliat:' ,maliat)
print('net_salary:' , net_salary)



    

    
