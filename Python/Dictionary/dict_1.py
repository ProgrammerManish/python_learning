#WAP to insert different data type values in dictionary.
dict = {
    "name": "Manish", "age": 30,"subject":["maths","physics","chem"],"marks":{
        "Maths":55,"chem":66,"physics":98
    }
}
print(dict)
print(dict["subject"])
print(dict.get("subject"))
c= {"name":"Prince"}
dict.update(c)
print(dict)