from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import date

if __name__ == "__main__":
    cur_date = date.today()
    print('------БУХГАЛТЕРИЯ------')
    print(f'Дата: {cur_date}')
    get_employees()
    calculate_salary()