# برنامج بسيط لإدارة حساب بنكي - Simple Bank System
def show_menu():
    print("\n--- نظام البنك البسيط ---")
    print("1. الاستعلام عن الرصيد")
    print("2. إيداع مبلغ")
    print("3. سحب مبلغ")
    print("4. خروج")


def main():
    balance = 0  # الرصيد الابتدائي
    user_name = input("من فضلك أدخل اسمك: ")
    print(f"أهلاً بك يا {user_name} في بنكنا!")

    while True:
        show_menu()
        choice = input("اختر العملية التي تريد القيام بها (1-4): ")

        if choice == '1':
            print(f"رصيدك الحالي هو: {balance} جنيه")

        elif choice == '2':
            amount = float(input("أدخل المبلغ المراد إيداعه: "))
            if amount > 0:
                balance += amount
                print(f"تم إيداع {amount} بنجاح. رصيدك الجديد: {balance}")
            else:
                print("خطأ! يجب أن يكون المبلغ أكبر من صفر.")

        elif choice == '3':
            amount = float(input("أدخل المبلغ المراد سحبه: "))
            if amount > balance:
                print("عفواً! رصيدك لا يسمح بهذه العملية.")
            elif amount <= 0:
                print("خطأ! يجب أن يكون المبلغ أكبر من صفر.")
            else:
                balance -= amount
                print(f"تم سحب {amount} بنجاح. رصيدك المتبقي: {balance}")

        elif choice == '4':
            print(f"شكراً لاستخدامك نظامنا يا {user_name}. مع السلامة!")
            break

        else:
            print("اختيار غير صحيح، حاول مرة أخرى.")


if __name__ == "__main__":
    main()