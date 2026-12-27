from openpyxl import Workbook


class ExcelExporter:

    @staticmethod
    def export_data(all_data):

        if not all_data:
            print("No book records available.")
            return

        total_items = len(all_data)
        cheapest_book = min(all_data, key=lambda x: x["price"])
        expensive_book = max(all_data, key=lambda x: x["price"])

        avg_price = round(
            sum(book["price"] for book in all_data) / total_items, 2,
        )

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Summary"

        sheet.append(["Metric", "Value"])
        sheet.append(["Total Books", total_items])
        sheet.append(["Cheapest Book", cheapest_book["title"]])
        sheet.append(["Most Expensive Book", expensive_book["title"]])
        sheet.append(["Average Price (LKR)", avg_price])

        workbook.save("book_report.xlsx")

        print("Summary report exported successfully!")
