#!/usr/bin/env python3

import mysql.connector
from mysql.connector import Error


class MysqlUtility:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                charset="utf8mb4",
            )
            if self.connection.is_connected():
                print("Connected to MySQL database")
                return True
        except Error as error:
            print("Database connection error:", error)
            return False

    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()

    def display_query(self, query, params=None):
        if not self.connection or not self.connection.is_connected():
            print("Not connected to the database")
            return []

        cursor = self.connection.cursor()
        try:
            cursor.execute(query, params or ())
            return cursor.fetchall()
        finally:
            cursor.close()

    def execute_query(self, query, params=None):
        if not self.connection or not self.connection.is_connected():
            print("Not connected to the database")
            return False

        cursor = self.connection.cursor()
        try:
            cursor.execute(query, params or ())
            self.connection.commit()
            return True
        except Error as error:
            self.connection.rollback()
            print("Database operation error:", error)
            return False
        finally:
            cursor.close()


class SymptomChecker:
    def __init__(self):
        self.mysql = MysqlUtility(
            host="localhost",
            user="root",
            password="YES",
            database="SYMPTOMS_CHECKER",
        )

    def main(self):
        self.welcome()

    def welcome(self):
        name = input("Enter your Name please: ").strip()
        print()
        print("Hello", name, "Welcome to our program 'symptoms checker'\n")
        print("Here comes Menu of our program \n")

    def about(self):
        print("""This program:
1. Gives the disease name and medicine for a symptom.
2. Gives medicines for a disease name entered by the user.
3. Gives symptoms for a disease.
4. Allows users to add symptoms, medicines, and diseases.""")

    def check_symptom(self):
        print("""Precautions:
1. This function gives possible diseases and medicines for a symptom.
2. Always consult a doctor before taking medicine.
""")

        symptom = input("Enter the symptom: ").strip()
        rows = self.mysql.display_query(
            "SELECT symptom_name FROM symptoms WHERE LOWER(symptom_name) = LOWER(%s)",
            (symptom,),
        )

        if not rows:
            print("Your symptom was not found. Available symptoms:")
            self.show_symptom_list()
            symptom = input("Enter the symptom: ").strip()
            rows = self.mysql.display_query(
                "SELECT symptom_name FROM symptoms WHERE LOWER(symptom_name) = LOWER(%s)",
                (symptom,),
            )

        if not rows:
            print("Check the symptom name and try again.")
            return

        id_rows = self.mysql.display_query(
            "SELECT ID FROM symptoms WHERE LOWER(symptom_name) = LOWER(%s)",
            (rows[0][0],),
        )
        if not id_rows:
            print("No matching symptom ID was found.")
            return

        symptom_id = str(id_rows[0][0])
        disease_rows = self.mysql.display_query(
            "SELECT disease_name FROM diseases WHERE FIND_IN_SET(%s, Symptom_ID)",
            (symptom_id,),
        )
        diseases = [row[0] for row in disease_rows]

        medicine_rows = self.mysql.display_query(
            "SELECT medicine_name FROM medicines WHERE FIND_IN_SET(%s, Symptom_ID)",
            (symptom_id,),
        )
        medicines = [row[0] for row in medicine_rows]

        if diseases:
            print("Possible diseases:", ", ".join(diseases))
        if medicines:
            print("Possible medicines:", ", ".join(medicines))

        if not diseases and not medicines:
            advice_rows = self.mysql.display_query(
                "SELECT consulting_advice FROM advices "
                "WHERE FIND_IN_SET(%s, Symptom_ID)",
                (symptom_id,),
            )
            advice = [row[0] for row in advice_rows]
            if advice:
                print("Advice:", ", ".join(advice))
            else:
                print("No disease, medicine, or advice is available for this symptom.")

    def show_symptom_list(self):
        rows = self.mysql.display_query("SELECT symptom_name FROM symptoms")
        for row in rows:
            print(row[0])

    def get_medicine_for_disease(self):
        print("Caution: consult a doctor before taking medication.")
        disease = input("Enter the name of the disease: ").strip()
        rows = self.mysql.display_query(
            "SELECT ID FROM diseases WHERE LOWER(disease_name) = LOWER(%s)",
            (disease,),
        )

        if not rows:
            print("Disease was not found. Available diseases:")
            disease_rows = self.mysql.display_query("SELECT disease_name FROM diseases")
            if not disease_rows:
                print("No diseases found.")
                return
            for row in disease_rows:
                print(row[0])

            disease = input("Enter the name of the disease: ").strip()
            rows = self.mysql.display_query(
                "SELECT ID FROM diseases WHERE LOWER(disease_name) = LOWER(%s)",
                (disease,),
            )

        if not rows:
            print("Check the disease name and try again.")
            return

        disease_id = str(rows[0][0])
        medicine_rows = self.mysql.display_query(
            "SELECT medicine_name FROM medicines WHERE FIND_IN_SET(%s, Disease_ID)",
            (disease_id,),
        )
        medicines = [row[0] for row in medicine_rows]

        if medicines:
            print("Medicine for", disease, ":", ", ".join(medicines))
        else:
            print("No medicine was found for", disease)

    def symptoms_for_diseases(self):
        print("This gives symptoms for the selected disease.")
        disease = input("Enter the name of the disease: ").strip()

        while True:
            rows = self.mysql.display_query(
                "SELECT symptom_ID FROM diseases "
                "WHERE LOWER(disease_name) = LOWER(%s)",
                (disease,),
            )
            if rows:
                break

            print("Disease was not found. Available diseases:")
            all_diseases = self.mysql.display_query("SELECT disease_name FROM diseases")
            if not all_diseases:
                print("No diseases found.")
                return
            for row in all_diseases:
                print(row[0])
            disease = input("Enter the name of the disease: ").strip()

            retry = self.mysql.display_query(
                "SELECT symptom_ID FROM diseases "
                "WHERE LOWER(disease_name) = LOWER(%s)",
                (disease,),
            )
            if retry:
                rows = retry
                break

            print("Check the disease name and try again.")
            return

        symptom_ids = [value.strip() for value in str(rows[0][0]).split(",") if value.strip()]
        symptoms = []
        for symptom_id in symptom_ids:
            name_rows = self.mysql.display_query(
                "SELECT symptom_name FROM symptoms WHERE ID = %s",
                (symptom_id,),
            )
            if name_rows:
                symptoms.append(name_rows[0][0])

        if symptoms:
            print("Symptoms for", disease + ":", ", ".join(symptoms))

    def show_all_symptoms(self):
        print("All diseases and their symptoms")
        rows = self.mysql.display_query("SELECT disease_name, symptom_ID FROM diseases")
        for disease_name, symptom_ids in rows:
            symptoms = []
            for symptom_id in str(symptom_ids).split(","):
                name_rows = self.mysql.display_query(
                    "SELECT symptom_name FROM symptoms WHERE ID = %s",
                    (symptom_id.strip(),),
                )
                if name_rows:
                    symptoms.append(name_rows[0][0])
            if symptoms:
                print(disease_name, "--", ", ".join(symptoms))

    def show_all_medicines(self):
        print("All diseases and their medicines")
        rows = self.mysql.display_query("SELECT ID, disease_name FROM diseases")
        for disease_id, disease_name in rows:
            medicine_rows = self.mysql.display_query(
                "SELECT medicine_name FROM medicines WHERE FIND_IN_SET(%s, Disease_ID)",
                (str(disease_id),),
            )
            medicines = [row[0] for row in medicine_rows]
            if medicines:
                print(disease_name, "--", ", ".join(medicines))

    def add_new_symptom(self):
        symptom_id = input("Enter symptom ID: ").strip()
        symptom_name = input("Enter symptom name: ").strip()
        if self.mysql.execute_query(
            "INSERT INTO symptoms (ID, symptom_name) VALUES (%s, %s)",
            (symptom_id, symptom_name),
        ):
            print("***Entered successfully***")

    def add_new_disease(self):
        disease_id = input("Enter disease ID: ").strip()
        disease_name = input("Enter disease name: ").strip()
        symptom_ids = input("Enter symptom IDs separated by commas: ").strip()
        if self.mysql.execute_query(
            "INSERT INTO diseases (ID, disease_name, symptom_ID) VALUES (%s, %s, %s)",
            (disease_id, disease_name, symptom_ids),
        ):
            print("***Entered successfully***")

    def add_new_medicine(self):
        medicine_id = input("Enter medicine ID: ").strip()
        medicine_name = input("Enter medicine name: ").strip()
        symptom_ids = input("Enter symptom IDs separated by commas: ").strip()
        disease_ids = input("Enter disease IDs separated by commas: ").strip()
        if self.mysql.execute_query(
            "INSERT INTO medicines "
            "(ID, medicine_name, Symptom_ID, Disease_ID) VALUES (%s, %s, %s, %s)",
            (medicine_id, medicine_name, symptom_ids, disease_ids),
        ):
            print("***Entered successfully***")

    def update_value(self):
        print("1. Symptom name")
        print("2. Disease name")
        print("3. Medicine name")
        print("0. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid choice")
            return

        if choice == 1:
            old_name = input("Enter old symptom name: ").strip()
            new_name = input("Enter new symptom name: ").strip()
            success = self.mysql.execute_query(
                "UPDATE symptoms SET symptom_name = %s WHERE symptom_name = %s",
                (new_name, old_name),
            )
        elif choice == 2:
            old_name = input("Enter old disease name: ").strip()
            new_name = input("Enter new disease name: ").strip()
            success = self.mysql.execute_query(
                "UPDATE diseases SET disease_name = %s WHERE disease_name = %s",
                (new_name, old_name),
            )
        elif choice == 3:
            old_name = input("Enter old medicine name: ").strip()
            new_name = input("Enter new medicine name: ").strip()
            success = self.mysql.execute_query(
                "UPDATE medicines SET medicine_name = %s WHERE medicine_name = %s",
                (new_name, old_name),
            )
        elif choice == 0:
            return
        else:
            print("Invalid choice")
            return

        if success:
            print("****Value updated****")

    def exit_program(self):
        print("***Thank you***")

    def menu(self):
        if not self.mysql.connect():
            return

        try:
            while True:
                print("********************* Menu of symptoms *************************")
                print("1. About this program")
                print("2. Check for symptom")
                print("3. Medicine for the disease")
                print("4. Symptoms for some diseases")
                print("5. Show all diseases with their symptoms")
                print("6. Show all diseases with their medicines")
                print("7. Add symptoms")
                print("8. Add diseases")
                print("9. Add medicine")
                print("10. Update any detail")
                print("0. Exit")

                try:
                    user_input = int(input("Enter Your choice: ").strip())
                except ValueError:
                    print("Invalid choice")
                    continue

                actions = {
                    1: self.about,
                    2: self.check_symptom,
                    3: self.get_medicine_for_disease,
                    4: self.symptoms_for_diseases,
                    5: self.show_all_symptoms,
                    6: self.show_all_medicines,
                    7: self.add_new_symptom,
                    8: self.add_new_disease,
                    9: self.add_new_medicine,
                    10: self.update_value,
                    0: self.exit_program,
                }

                action = actions.get(user_input)
                if action:
                    action()
                    if user_input == 0:
                        break
                else:
                    print("Invalid")

                choice = input("Do you want to continue? (y/n): ").strip().lower()
                if choice != "y":
                    break
        finally:
            self.mysql.disconnect()


if __name__ == "__main__":
    schecker = SymptomChecker()
    schecker.main()
    schecker.menu()
