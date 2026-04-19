# WAP to enter the data of Top Prime minister in India and their age and years they serve to the country.
PM = {
    "Pt. Jawaharlal Nehru" : 1947,"Tenure" : 16, "Work" : ["Built First AIIMS and IITS"], "War": 
    {
        "Pak War" : 1948, "China War" : 1962
        }
    }

print(PM)
print(PM ["Work"])
print(PM.get("Tenure"))
c = {"Pt. Jawaharlal Nehru" : "1962"}
PM.update(c)
print(PM)
print(len(PM))
print(PM.keys())
print(PM.values())
print(PM.items())
