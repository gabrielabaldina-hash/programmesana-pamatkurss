import csv
import json


def ielasit_jautajumus(cels):
    jautajumi = []
    with open(cels, "r", encoding="utf-8") as fails:
        for rinda in csv.DictReader(fails):
            rinda["pareiza"] = rinda["pareiza"].strip().lower()
            jautajumi.append(rinda)
    return jautajumi

def uzdot_jautajumus(jautajumi):
    
    punkti = 0
    for nr, j in enumerate(jautajumi, 1):
        print(f"{nr}. {j['jautajums']}")
        print(f"   a) {j['a']}   b) {j['b']}   c) {j['c']}")
        atbilde = input("Tava atbilde (a/b/c): ").strip().lower()
        if atbilde == j["pareiza"]:
            print("Pareizi!")
            punkti += 1
        else:
            print(f"Nepareizi. Pareizā atbilde: {j['pareiza']}")
    return punkti



jautajumi = ielasit_jautajumus("dati/jautajumi_66.csv")
print(f"Ielādēti {len(jautajumi)} jautājumi.")
vards = input("Tavs vārds: ").strip()
punkti = uzdot_jautajumus(jautajumi)
print(f"{vards}, tev ir {punkti} no {len(jautajumi)} punktiem.")