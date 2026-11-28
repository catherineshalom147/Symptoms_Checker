#!/usr/bin/env python3
import mysql.connector

class MysqlUtility:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        self.connection = mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database,
            charset='utf8'
        )
        if self.connection.is_connected():
            print("Connected to MySQL database")

    def disconnect(self):
        if self.connection:
            self.connection.close()
            #print("Disconnected from MySQL database")

    def display_query(self, query):
        if self.connection.is_connected():
            cursor = self.connection.cursor()
            cursor.execute(query)
            result = cursor.fetchall()
            return result
        else:
            print("Not connected to the database")
    def execute_query(self,query):
        if self.connection.is_connected():
            cursor = self.connection.cursor()
            cursor.execute(query)
            self.connection.commit()
       
# ------------------------------------------------------------------------------


class SymptomChecker:
   
   
    def main(self):
        self.welcome()
   
    def welcome(self):
        name=input("Enter your Name please:")
        print()
        print("Hello",name,"Welcome to our program\'symptoms checker\'\n")
        print("Here comes Menu of our program \n")
   

    def about(self):
        print('''This program is about to give you
              1.The disease name and simple medicine for a given symptom
              2.Specifies medicines for some diseases name which is given by user
              3.Gives Symptoms for some diseases
              4. also You can access this by adding more symptoms,medicines,diseases to the program other than our data''')
   
    def check_symptom(self):
        print('''                 Precautions:
                 1.This function will give medicine for your symptom,also provides which
                 disease it could be.
                 2.Here for some symptoms medicines are not available so in that
                 case some advices are given for your sypmtoms.
                 3.As some Symptoms are not having medicines so medicines are given
                 on the basis of diseases.
                 4.Before consuming any medicine consult your doctor once.
                 ''')
        symptom=input("Enter the symptom:")
        query='Select symptom_name from symptoms where symptom_name="'+symptom+'"'
        try:
            symptoms=self.mysql.display_query(query)
            Symptoms=symptoms[0][0]
            if Symptoms== symptom:
                    query1='select ID from symptoms where symptom_name="'+Symptoms+'"'
                    symptom_ID=self.mysql.display_query(query1)
                    Symptom_ID=symptom_ID[0][0]
                    query2='SELECT disease_name FROM diseases WHERE LOCATE("'+Symptom_ID+'", Symptom_ID) > 0;'
                    out=self.mysql.display_query(query2)
                    Diseases=[]
                    for disease in out:
                        if len(disease)>0:
                            Diseases.append(disease[0])
                    try:

                        query3='SELECT medicine_name FROM medicines WHERE LOCATE("'+Symptom_ID+'", Symptom_ID) > 0;'
                        out2=self.mysql.display_query(query3)
                        Medicines=[]
                        for medicine in out2:
                            if len(medicine)>0:
                                    Medicines.append(medicine[0])
                        if Diseases and Medicines :
                                  print("Diseases and medicine  (Diseases names, medicine Name,symptom name):")
                                  print("%s -- %s -- %s" % (Diseases , Medicines , symptom))
                    except:
                            for i in Diseases:
                                try:
                                    query6='select ID from diseases where disease_name="'+i+'"'
                                    Disease_ID=self.mysql.display_query(query6)
                                    Diseases_ID=Disease_ID[0][0]
                                    query7='SELECT medicine_name FROM medicines WHERE LOCATE("'+Diseases_ID+'", Disease_ID) > 0;'
                                    out3=self.mysql.display_query(query7)
                                    Medicines=[]
                                    for medicine in out3:
                                        if len(medicine)>0:
                                                Medicines.append(medicine[0])
                                    query8='SELECT consulting_advice FROM advices WHERE LOCATE("'+Symptom_ID+'", Symptom_ID) > 0;'
                                    out4=self.mysql.display_query(query8)
                                    Advices=[]
                                    for advice in out4:
                                        if len(advice)>0:
                                                Advices.append(advice[0])
                                    if Diseases and Medicines and Advices:
                                        print("Medicine for Diseases,Possible Disease,Advise for symptom(Medicine names, Disease Names , Advices):")
                                        print("%s -- %s -- %s" % (Medicines,Diseases,Advices))
                                except:
                                    print("No Advice or medicine avaiilable")                     
        except:
            print("Your Symptom is not found in our database enter any symptom from the following symptoms:")
            query='select Symptom_name from Symptoms'
            Symptoms_list=self.mysql.display_query(query)
            if Symptoms_list:
                print("List of  symptoms (Symptoms Name):")
                for symptom1 in Symptoms_list :
                    print("%s " % (symptom1[0]))
                symptom=input("Enter the symptom:")
                query='Select symptom_name from symptoms where symptom_name="'+symptom+'"'
            try:
                symptoms=self.mysql.display_query(query)
                Symptoms=symptoms[0][0]
                if Symptoms== symptom:
                        query1='select ID from symptoms where symptom_name="'+Symptoms+'"'
                        symptom_ID=self.mysql.display_query(query1)
                        Symptom_ID=symptom_ID[0][0]
                        query2='SELECT disease_name FROM diseases WHERE LOCATE("'+Symptom_ID+'", Symptom_ID) > 0;'
                        out=self.mysql.display_query(query2)
                        Diseases=[]
                        for disease in out:
                            if len(disease)>0:
                                Diseases.append(disease[0])
                        try:
                            query3='SELECT medicine_name FROM medicines WHERE LOCATE("'+Symptom_ID+'", Symptom_ID) > 0;'
                            out2=self.mysql.display_query(query3)
                            Medicines=[]
                            for medicine in out2:
                                if len(medicine)>0:
                                        Medicines.append(medicine[0])
                           
                            if Diseases and Medicines :
                                      print("Diseases and medicine  (Diseases names, medicine Name,symptom name):")
                                      print("%s -- %s -- %s" % (Diseases , Medicines , symptom))
                        except:
                                for i in Diseases:
                                    try:
                                        query6='select ID from diseases where disease_name="'+i+'"'
                                        Disease_ID=self.mysql.display_query(query6)
                                        Diseases_ID=Disease_ID[0][0]
                                        query7='SELECT medicine_name FROM medicines WHERE LOCATE("'+Diseases_ID+'", Disease_ID) > 0;'
                                        out3=self.mysql.display_query(query7)
                                        Medicines=[]
                                        for medicine in out3:
                                            if len(medicine)>0:
                                                    Medicines.append(medicine[0])
                                        query8='SELECT consulting_advice FROM advices WHERE LOCATE("'+Symptom_ID+'", Symptom_ID) > 0;'
                                        out4=self.mysql.display_query(query8)
                                        Advices=[]
                                        for advice in out4:
                                            if len(advice)>0:
                                                    Advices.append(advice[0])
                                        if Diseases and Medicines and Advices:
                                            print("Medicine for Diseases,Possible Disease,Advise for symptom(Medicine names, Disease Names , Advices):")
                                            print("%s -- %s -- %s" % (Medicines,Diseases,Advices))
                                    except:
                                        print("No Advice or medicine avaiilable")  
               
            except:
                    print("Check Symptom name once if it is correct or present in the given list or not and try again")
               
    def get_medicine_for_disease(self):
        print("This is a caution! consult once your doctor before taking these medication")
        print("These are general medicines for diseases")
        Disease=input("Enter the name of the disease:")
        try:
            query1='select ID from diseases where disease_name="'+Disease+'"'
            Disease_ID=self.mysql.display_query(query1)
            Diseases_ID=Disease_ID[0][0]
            query2='SELECT medicine_name FROM medicines WHERE LOCATE("'+Diseases_ID+'", Disease_ID) > 0;'
            out1=self.mysql.display_query(query2)
            print(out1)
            Medicines=[]
            for medicine in out1:
                if len(medicine)>0:
                        Medicines.append(medicine[0])
            if Medicines:
                print("Medicine for given disease(Medicines---Disease)")
                print("%s -- %s" % (Medicines,Disease))
        except:
            print("Disease was not found in our Database enter any disease from the following Diseases:")
            query3='select Disease_name from Diseases'
            Diseases_list=self.mysql.display_query(query3)
            if Diseases_list:
                print("List of  diseases ( Disease Name):")
                for disease1 in Diseases_list :
                   
                    print("%s " % (disease1[0]))
            else:
                print("No diseases found.")
            Disease=input("Enter the name of the disease:")
            try:
                query1='select ID from diseases where disease_name="'+Disease+'"'
                Disease_ID=self.mysql.display_query(query1)
                Diseases_ID=Disease_ID[0][0]
                query2='SELECT medicine_name FROM medicines WHERE LOCATE("'+Diseases_ID+'", Disease_ID) > 0;'
                out1=self.mysql.display_query(query2)
                Medicines=[]
                for medicine in out1:
                    if len(medicine)>0:
                            Medicines.append(medicine[0])
                if Medicines:
                    print("Medicine for given disease(Medicines---Disease)")
                    print("%s -- %s" % (Medicines,Disease))
            except:
                print("Check disease name once if it is correct or present in the given list or not and try again ")
               
    def symptoms_for_diseases(self):
         print("This will give symptoms for the given disease")
         Disease=input("Enter the name of the disease:")
         query='Select Disease_name from diseases where disease_name="'+Disease+'"'
         try :
             disease=self.mysql.display_query(query)
             Diseases=disease[0][0]
             if Diseases==Disease:
                 query1='Select Symptom_ID from diseases where disease_name="'+Disease+'"'
                 Id=self.mysql.display_query(query1)
                 ID=Id[0][0]
                 i_d=ID.split(",")
                 Symptoms=[]
                 for Symptom in i_d:
                     query2='Select Symptom_name from Symptoms where Id="'+Symptom+'"'
                     Name=self.mysql.display_query(query2)
                     Symptoms.append(Name[0][0])
                 if Symptoms:
                     print("Symptoms for given Disease(Symptoms  -----  Disease")
                     print("%s -- %s" % (Symptoms,Disease))
         except:
                print("Disease was not found in our Database, enter any disease from the following Diseases:")
                query3='select Disease_name from Diseases'
                Diseases_list=self.mysql.display_query(query3)
                if Diseases_list:
                    print("List of  diseases ( Disease Name):")
                    for disease1 in Diseases_list :
                       
                        print("%s " % (disease1[0]))
                else:
                    print("No diseases found.")
                Disease=input("Enter the name of the disease:")
                query='Select Disease_name from diseases where disease_name="'+Disease+'"'
                try:
                    disease=self.mysql.display_query(query)
                    Diseases=disease[0][0]
                    if Diseases==Disease:
                        query1='Select Symptom_ID from diseases where disease_name="'+Disease+'"'
                        Id=self.mysql.display_query(query1)
                        ID=Id[0][0]
                        i_d=ID.split(",")
                        Symptoms=[]
                        for Symptom in i_d:
                            query2='Select Symptom_name from Symptoms where Id="'+Symptom+'"'
                            Name=self.mysql.display_query(query2)
                            Symptoms.append(Name[0][0])
                        if Symptoms:
                            print("Symptoms for given Disease(Symptoms  -----  Disease")
                            print("%s -- %s" % (Symptoms,Disease))
                except:
                      print("Check disease name once if it is correct or present in the given list or not and try again")
           
           
    def show_all_symptoms(self):
        print("Shows All Diseases with their symptoms")
        query='select Disease_name,Symptom_id from diseases'
        all_Symptoms=self.mysql.display_query(query)
        for ID in all_Symptoms:
            split=ID[1].split(",")
            Disease=ID[0]
            Symptoms=[]
            for symptom in split:
                query2='Select Symptom_name from Symptoms where Id="'+symptom+'"'
                Name=self.mysql.display_query(query2)
                Symptoms.append(Name[0][0])
            if Symptoms:
                print("Symptoms for")
                print("%s -- %s" % (Disease,Symptoms))
                
    def show_all_medicines(self):
        print("All Diseases and its medicines")
        query='select id,disease_name from diseases'
        diseases=self.mysql.display_query(query)
        for Id in diseases:
            Medicines=[]
            query1='select Medicine_name from Medicines where LOCATE("'+Id[0]+'", Disease_ID) > 0;'
            Name=self.mysql.display_query(query1)
            Disease=Id[1]
            Medicines.append(Name[0][0])
            if Medicines:
                print("Medicine for")
                print("%s -- %s" % (Disease,Medicines))
                
    def add_new_symptom(self):
       
        symptom_id=input("Enter Symptom id:")
        symptom_name=input("Enter Symptom name:")
        print("***Entered successfully***")
        query='insert into symptoms values("'+symptom_id+'","'+symptom_name+'")'
        self.mysql.execute_query(query)
           
    def add_new_disease(self):
       
        disease_id=input("Enter Disease id:")
        disease_name=input("Enter Disease name:")
        print("***Entered successfully***")
        query='insert into DISEASES values("'+disease_id+'","'+disease_name+'",symptom_id)'
        self.mysql.execute_query(query)
       
       
    def add_new_medicine(self):
       
        medicine_id=input("Enter Medicine id:")
        medicine_name=input("Enter Medicine name:")
        print("***Entered successfully***")
        query='insert into medicines values("'+medicine_id+'","'+medicine_name+'",symptom_id,disease_id)'
        self.mysql.execute_query(query)

    def update_value(self):
        print("By this you can change name of any sypmtom,medicine or disease")
        def update_symptom():
            old_name=input("Enter old name of the symptom:")
            new_name=input("Enter new name of the symptom:")
            query='update SYMPTOMS set SYMPTOM_NAME="'+new_name+'" where SYMPTOM_NAME="'+old_name+'"'
            self.mysql.execute_query(query)

           
        def update_disease():
           
            old_name=input("Enter old name of the disease:")
            new_name=input("Enter new name of the disease:")
            query='update DISEASES set DISEASE_NAME="'+new_name+'" where DISEASE_NAME="'+old_name+'"'
            self.mysql.execute_query(query)

           
        def update_medicine():
           
            old_name=input("Enter old name of the medicine:")
            new_name=input("Enter new name of the disease:")
            query='update medicines set medicine_NAME="'+new_name+'" where medicine_NAME="'+old_name+'"'
            self.mysql.execute_query(query)

           
        print("You want to update which value?")    #
        print("1.Symptom name")
        print("2.Disease name")
        print("3.Medicine name")
        print("0.Exit")
        update=int(input("Enter your choice:"))
        update_value={
            1: update_symptom,
            2: update_disease,
            3: update_medicine}
        if update in update_value:
            update_value[update]()
            print("****Value updated****")
        else:
            print("invalid")
       
    def exit_program(self):
        print("***Thank you***")
    def menu(self):
        choice='y'        
        while choice=='y' or choice=='Y':
            self.mysql=MysqlUtility(host='localhost', user='root', password='YES', database='SYMPTOMS_CHECKER')
            self.mysql.connect()    
            print("********************* Menu of symptoms*************************")
            print("              1.About this program")
            print("              2.Check for symptom")
            print("              3.Medicine for the disease")
            print("              4.symptoms for some diseases")
            print("              5.Show all the diseases with their symptoms")
            print("              6.Show all diseases with their medicines")
            print("              7.Add symptoms")
            print("              8.Add diseases")
            print("              9.Add medicine")
            print("              10.Update any detail")
            print("              0.Exit")
            user_input=int(input("Enter Your choice :"))
            symptoms_checker_menu = {
                1: self.about,
                2: self.check_symptom,
                3: self.get_medicine_for_disease,
                4: self.symptoms_for_diseases,
                5: self.show_all_symptoms,
                6: self.show_all_medicines,
                7: self.add_new_symptom,
                8: self.add_new_disease,
                9: self.add_new_medicine,
                10:self.update_value,
                0: self.exit_program
                }
            if user_input in symptoms_checker_menu:
                symptoms_checker_menu[user_input]()
            else:
                print("Invalid")
                self.mysql.disconnect()
            choice=input("Do you want to continue?(y/n):")
schecker = SymptomChecker()
schecker.main()
schecker.menu()
 
