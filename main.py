import importer

imported_list = []
skipped_list = []
is_imported = False

while True:
    print("\n--- CANTEEN MENU IMPORT SYSTEM ---")
    print("1. Import CSV File")
    print("2. Show Valid Menu Items")
    print("3. Show Skipped Lines and Reasons")
    print("4. Show Imported and Skipped Counts")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        imported_list, skipped_list = importer.read_canteen_csv()
        is_imported = True
        print("\nDone! Imported:", len(imported_list), "| Skipped:", len(skipped_list))

    elif choice == "2":
        if is_imported == False:
            print("\nPlease choose Option 1 first!")
        else:
            print("\n--- VALID MENU ITEMS ---")
            for item in imported_list:
                print("ID:", item[0], "| Name:", item[1], "| Category:", item[2], "| Price: Rs.", item[3], "| Stock:", item[4])

    elif choice == "3":
        if is_imported == False:
            print("\nPlease choose Option 1 first!")
        else:
            print("\n--- SKIPPED LINES ---")
            for bad in skipped_list:
                print("Line", bad[0], "skipped -> Reason:", bad[2], "| Data:", bad[1])

    elif choice == "4":
        if is_imported == False:
            print("\nPlease choose Option 1 first!")
        else:
            print("\n--- IMPORT SUMMARY ---")
            print("Total Lines Checked :", len(imported_list) + len(skipped_list))
            print("Valid Items Imported:", len(imported_list))
            print("Bad Lines Skipped   :", len(skipped_list))

    elif choice == "5":
        print("\nProgram closed. Thank you!")
        break

    else:
        print("\nInvalid choice! Please enter a number from 1 to 5.")