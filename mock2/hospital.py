hospitalDb = {
    "Cardiology":[{"patient_id":"A124","name":"Aloke","admitted":True},
                  {"patient_id":"A138","name":"Nirmalya","admitted":True},
                  {"patient_id":"A145","name":"Sweta","admitted":True}
                  ],
    "Neurology":[{"patient_id":"C980","name":"Nitya","admitted":True},
                 {"patient_id":"C766","name":"Rohan","admitted":True}
                 ],
    "Trauma":[{"patient_id":"L723","name":"Brinda","admitted":False},
              {"patient_id":"L125","name":"Raju","admitted":True},
              {"patient_id":"L721","name":"Nishtha","admitted":True},
              {"patient_id":"L089","name":"Bhuban","admitted":False},
              {"patient_id":"L898","name":"Titu","admitted":True}
              ],
    "Gyno":[{"patient_id":"K890","name":"Nidhi","admitted":True},
            {"patient_id":"K802","name":"Anjali","admitted":False}
            ]
    }
##print(hospitalDb)

def get_admitted_patients(dept):
    return hospitalDb[dept]

def discharge_patient(dept,pId):
    index = 0
    for i in hospitalDb[dept]:
        if i["patient_id"] == pId:
            break
        index += 1
        
    hospitalDb[dept][index]["admitted"] = False
    print(hospitalDb[dept][index])
    return

def add_patient(dept,pId,name):
    hospitalDb[dept].append({"patient_id":pId,"name":name,"admitted":True})
    
while True:
    print("1 - See full Database\n2 - See Admitted Patients(department wise)\n3 - Discharge patient\n4 - Add patient\n5 - Exit")
    ch = int(input("Enter your choice:"))
    
    if ch == 1:
        print(hospitalDb)
        print("_"*30)
    elif ch==2:
        dept = input("Enter Department name:")
        patientList = get_admitted_patients(dept)
        for p in patientList:
            print(p)
    elif ch==3:
        dept = input("Enter Department name:")
        pId = input("Enter patient_id:")
        discharge_patient(dept,pId)
        print("Patient successfully discharged.")
    elif ch == 4:
        dept = input("Enter Department name:")
        pId = input("Enter patient_id:")
        name = input("Enter patient name:")
        add_patient(dept,pId,name)
        print("Patient Admitted successfully")
    elif ch == 5:
        print("Thank you for visiting......")
        break
    else:
        print("Invalid input, Try again")




        
