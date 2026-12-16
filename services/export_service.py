import csv
import io
class ExportService:

    @staticmethod
    def export(history):
        output = io.StringIO()

        writer = csv.writer(output)

        writer.writerow([
            "ID",
            "Expression",
            "Result",
            "Timestamp",
            "Source",
        ])

        writer.writerows(history)

        return output.getvalue().encode("utf-8-sig")
