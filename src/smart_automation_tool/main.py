from smart_automation_tool.convertor import Convertor
from smart_automation_tool.inventory import Inventory
from smart_automation_tool.item import Item
from smart_automation_tool.scraper import Scraper
from smart_automation_tool.storage import Storage


class Main:
    def __init__(self, scrap, sc_store, inventory_sc, inventory_cus):
        self.running = True
        self.__scrap = scrap
        self.__sc_store = sc_store
        self.__inventory_sc = inventory_sc
        self.__inventory_cus = inventory_cus
        self.common_list = [inventory_sc, inventory_cus]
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
            "Generate Scrape Books",
            "Add Book",
            "Update Book",
            "Delete Book",
            "Export Summary Report",
            "Exit",
        ]

        for index, option in enumerate(options, start=1):
            print(f"  {index:2d}. {option}")

        print("-" * 48)

    @staticmethod
    def pause():
        input("\nPress Enter to continue...")

    def view_scrape_books(self):
        try:
            print(self.__scrap.get_data())
            self.pause()
        except ModuleNotFoundError:
            print("\nPlease install the package 'scrapy' first.")

    def view_all_books(self):
        try:
            for inv in self.common_list:
                print(inv.get_data())
                self.pause()
        except ModuleNotFoundError:
            print("\nPlease install the package 'scrapy' first.")

    def search_books(self):
        try:
            user_input_search = str(
                input("\nInsert search book title: ").strip(),
            )
            for inv in self.common_list:
                res = inv.search_data(user_input_search)
                if res:
                    self.temp_list.append(res)
            print(self.temp_list)
            self.temp_list = []
            self.pause()

        except ModuleNotFoundError:
            print("\nPlease install the package 'scrapy' first.")

    def gen_scrape_books(self):
        try:
            print(self.__sc_store.save_data())
            self.pause()
        except ModuleNotFoundError:
            print("\nPlease install the package 'scrapy' first.")

    def add_book(self):
        try:
            user_input_title = str(input("\nInsert book title: ").strip())
            user_input_price = float(input("\nInsert book price: ").strip())
            temp_data = Item(user_input_title, user_input_price)
            print(self.__inventory_cus.save_book(temp_data))
            self.pause()

        except ModuleNotFoundError:
            print("\nPlease install the package 'scrapy' first.")

    def update_book(self):
        try:
            search_input = str(input("\nInsert search book title: ").strip())
            user_input_title = str(input("\nInsert book title: ").strip())
            user_input_price = float(input("\nInsert book price: ").strip())
            user_input_stock = str(input("\nInsert book stock (y/n): ").strip())
            is_stock = "In Stock" if user_input_stock.lower() == "y" else "Out of Stock"
            temp_data = Item(user_input_title, user_input_price, is_stock)

            print(self.__inventory_cus.update_data(search_input, temp_data))
            self.pause()

        except ModuleNotFoundError:
            print("\nPlease install the package 'scrapy' first.")

    def delete_book(self):
        try:
            user_input_title = str(input("\nInsert book title: ").strip())
            print(self.__inventory_cus.delete_data(user_input_title))
            self.pause()

        except ModuleNotFoundError:
            print("\nPlease install the package 'scrapy' first.")

    def export_summary_report(self):
        try:
            for inv in self.common_list:
                temp_data = inv.get_data()
                total_books = len(temp_data)
                cheapest_book = min(temp_data, key=lambda x: x["price"])
                most_expensive_book = max(temp_data, key=lambda x: x["price"])
                avg_price = sum(x["price"] for x in temp_data) / total_books

                # TODO: need to continue this function -> (get two records in two
                #  files when call cheapest and expensive | get length of one file
                #  only now its need to create) - and need to find why miss item
                #  class and how to combine it this system and best oop


                print(total_books)
                print(cheapest_book)
                print(most_expensive_book)
                print(avg_price)

                self.pause()
        except ModuleNotFoundError:
            print("\nPlease install the package 'scrapy' first.")

    def run(self):

        while self.running:
            try:
                self.header()
                self.menu()

                user_input_main = int(input("\nSelect an option (1-9): ").strip())

                if user_input_main in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    match user_input_main:
                        case 1:
                            self.view_scrape_books()
                        case 2:
                            self.view_all_books()
                        case 3:
                            self.search_books()
                        case 4:
                            self.gen_scrape_books()
                        case 5:
                            self.add_book()
                        case 6:
                            self.update_book()
                        case 7:
                            self.delete_book()
                        case 8:
                            self.export_summary_report()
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
store = Storage(sc, "book_list.json")

cus_inventory = Inventory("inventory.json")
sc_inventory = Inventory("book_list.json")

main = Main(sc, store, sc_inventory, cus_inventory)
main.run()