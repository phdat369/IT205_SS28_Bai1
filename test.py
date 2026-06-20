class Employee:
    def __init__(self,id,name,salary_day,work_days,allowance,total_income = 0,income_type = ""):
        self.id = id
        self.name = name
        self.salary_day = salary_day
        self.work_days = work_days
        self.allowance = allowance
        self.total_income = self.calculate_income()
        self.income_type = self.classify_income()
    def calculate_income(self):
        self.total_income = (self.salary_day*self.work_days)+self.allowance
        return self.total_income
    def classify_income(self):
        if self.total_income >= 30000000:
            return  "Cao"
        elif self.total_income >= 15000000:
            return "Khá"
        elif self.total_income >= 9000000:
            return  "Trung bình"
        else:
            return "Thấp"
class EmployeeManager():
    def __init__(self):
        self.employees = [Employee("NV01","Nguyễn Văn A",1000000,18,200000)]
    def show_all(self):
        print("---Danh sách nhân viên---")
        print(f"{'Mã NV': <5} | {'Họ tên': <15} | {'Lương ngày': <10} | {'Số ngày công': <15} | {'Phụ cấp': <7} | {'Tổng thu nhập': <15} | {'Loại thu nhập'}")
        for employee in self.employees:
            print(f"{employee.id: <5} | {employee.name: <15} | {employee.salary_day: <10} | {employee.work_days: <15} | {employee.allowance: <7} | {employee.total_income: <15} | {employee.income_type}")
    def add_employee(self):
        id_input = input("Nhập mã nhân viên muốn thêm: ").strip().upper()
        while id_input == "":
            print("Mã ID không được để trống,vui lòng nhập lại")
            print()
            id_input = input("Nhập mã nhân viên muốn thêm: ").strip().upper()
        valid = True
        for emp in self.employees:
            if emp.id == id_input:
                print("Mã ID đã tồn tại")
                valid = False
                break
        if valid == True:
            name_input = input("Nhập tên nhân viên muốn thêm: ").strip().title()
            while name_input == "":
                print("Tên nhân viên không được để trống")
                print()
                name_input = input("Nhập tên nhân viên muốn thêm: ").strip().title()
            salary_day_input = input("Nhập số lương ngày: ").strip()
            while not salary_day_input.isdigit() or int(salary_day_input) < 0:
                print("Lương ngày không hợp lệ")
                print()
                salary_day_input = input("Nhập số lương ngày: ").strip()
            allowance_input = input("Nhập phụ cấp: ").strip()
            while not allowance_input.isdigit() or int(allowance_input) < 0:
                print("Phụ cáp không hợp lệ không hợp lệ")
                print()
                allowance_input = input("Nhập phụ cấp: ").strip()
            work_days_input = input("Nhập số ngày công: ").strip()
            while not work_days_input.isdigit() or not (int(work_days_input) >= 0 and int(work_days_input) <= 31):
                print("Số ngày công không hợp lệ")
                print()
                work_days_input = input("Nhập số ngày công: ").strip()
            new_emp = Employee(id_input,name_input,int(salary_day_input),int(work_days_input),int(allowance_input))
            self.employees.append(new_emp)
            print("Thêm nhân viên thành công")
def main():
    employee = EmployeeManager()
    while True:
        choose = input("""================ MENU ================
1. Hiển thị danh sách nhân viên
2. Thêm nhân viên mới
3. Cập nhật nhân viên
4. Xóa nhân viên
5. Tìm kiếm nhân viên
6. Thoát
=====================================
Nhập lựa chọn của bạn: """)
        if choose == "1":
            employee.show_all()
        elif choose == "2":
            employee.add_employee()
            print()
        elif choose == "3":
            print()
        elif choose == "4":
            print()
        elif choose == "5":
            print()
        elif choose == '6':
            print("Chương trình kết thúc")
            break
        else:
            print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()