import sys

from storage import load_list, save_list
from utils import calc_grand_total, calc_line_total, count_units


def main():
    if len(sys.argv) < 2:
        print("Lietošana: python shop.py [add|list|total|clear]")
        return
    command = sys.argv[1].lower()
    items = load_list()

    if command == "add":
        #python shop.py add maize 1.20
        if len(sys.argv) < 5:
            print("Kļūda: Norādiet nosaukumu un cenu!")
            return
        name = sys.argv[2]
        try:
            qty = int(sys.argv[3])
            price = float(sys.argv[4])
            if qty <= 0 or price <=0:
                print("Kļūda: daudzumam un cenai ir jābūt lielākai par 0")
        except ValueError:
            print("Kļūda: Cena jānorāda kā skaitlis!")
            return
        new_item = {"name": name, "qty": qty, "price": price}
        items.append(new_item)
        save_list(items)
        line_total = calc_line_total(new_item)
        print(f"✓ Pievienots: {name} x {qty} ({price:.2f} EUR/gab.) = {line_total:.2f}")
    
    elif command == "list":
        #python shop.py list
        if not items:
            print("Iepirkumu saraksts ir tukšs.")
            return
        print("Iepirkumu saraksts:")
        for idx, item in enumerate(items, 1):
            line_total = calc_line_total(item)
            print(f" {idx}. {item["name"]} x {item["qty"]} - {item["price"]:.2f} EUR/gab. - {line_total:.2f} EUR")
    elif command == "total":
        #python shop.py total
        grand_total = calc_grand_total(items)
        units = count_units(items)
        #total_sum = sum(item["price"] for item in items)
        print(f"Kopā: {grand_total:.2f} EUR ({units} vienības, {len(items)} produkti)")
    elif command == "clear":
        #python shop.py clear
        save_list([])
        print("✓ Saraksts notīrīts.")
    else:
        print(f"Nezināma komanda: {command}")
if __name__== "__main__":
    main()