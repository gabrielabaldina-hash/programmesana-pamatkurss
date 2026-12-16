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


def ielasit_rezultatus(cels):
    try:
        with open(cels, "r", encoding="utf-8") as fails:
            return json.load(fails)
    except FileNotFoundError:
        return []


def saglabat_rezultatus(cels, rezultati):
    with open(cels, "w", encoding="utf-8") as fails:
        json.dump(rezultati, fails, indent=4, ensure_ascii=False)


def pec_punktiem(ieraksts):
    return ieraksts["punkti"]


jautajumi = ielasit_jautajumus("dati/jautajumi_66.csv")

print(f"Ielādēti {len(jautajumi)} jautājumi.")

vards = input("Tavs vārds: ").strip()

punkti = uzdot_jautajumus(jautajumi)

print(f"{vards}, tev ir {punkti} no {len(jautajumi)} punktiem.")

rezultati = ielasit_rezultatus("dati/rezultati_66.json")

rezultati.append({"vards": vards, "punkti": punkti})

rezultati.sort(key=pec_punktiem, reverse=True)

rezultati = rezultati[:5]

saglabat_rezultatus("dati/rezultati_66.json", rezultati)

print("TOP 5:")

for vieta, ieraksts in enumerate(rezultati, 1):
    print(f"{vieta}. {ieraksts['vards']} - {ieraksts['punkti']}")

