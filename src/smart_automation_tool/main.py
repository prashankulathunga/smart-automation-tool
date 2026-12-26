from smart_automation_tool.convertor import Convertor
from smart_automation_tool.inventory import Inventory
from smart_automation_tool.item import Item
from smart_automation_tool.scraper import Scraper
from smart_automation_tool.storage import Storage


class Main:
    def __init__(self, scrap, sc_store, inventory):
        self.running = True
        self.__scrap = scrap
        self.__sc_store = sc_store
        self.__inventory = inventory
        self.temp_list = []

    @staticmethod
    def header():
        print("\n" + "=" * 48)
        print("              BOOK TRACKER")
        print("       BOOK PRICE MANAGEMENT SYSTEM")
        print("=" * 48)

    @staticmethod
    def menu():
        print("\nMAIN MENU")
        print("-" * 48)

        options = [
            "View Scrape Books",
            "View All Books",
            "Search Books",
            "Again Scrape Books",
            "Add Book",
            "Update Book",
            "Delete Book",
            "Export Summary Report",
            "Exit",
        ]

        for index, option in enumerate(options, start=1):
            print(f"  {index:02d}. {option}")

        print("-" * 48)

    @staticmethod
    def pause():
        input("\nPress Enter to continue...")

    def run(self):

        while self.running:
            try:
                self.header()
                self.menu()

                user_input_main = int(input("\nSelect an option (01-10): ").strip())

                if user_input_main in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    match user_input_main:
                        case 1:
                            print(self.__scrap.get_data())
                            self.pause()
                        case 2:
                            for inv in self.__inventory:
                                print(inv.get_data())
                                self.pause()
                        case 3:
                            user_input_search = str(
                                input("\nInsert search book title: ").strip(),
                            )
                            for inv in self.__inventory:
                                res = inv.search_data(user_input_search)
                                if res:
                                    self.temp_list.append(res)
                            print(self.temp_list)
                            self.temp_list = []
                            self.pause()
                        case 4:
                            print("four")
                        case 5:
                            print("five")
                        case 6:
                            print("six")
                        case 7:
                            print("seven")
                        case 8:
                            print("eight")
                        case 9:
                            self.running = False
                else:
                    print("\nInvalid selection. Please try again.")
                    self.running = False


            except KeyboardInterrupt:
                self.pause()
                self.running = False


con = Convertor()
sc = Scraper(con)
store = Storage("book_list.json")

sc_inventory = Inventory("inventory.json")
cus_inventory = Inventory("book_list.json")

main = Main(sc, store, [sc_inventory, cus_inventory])
main.run()
