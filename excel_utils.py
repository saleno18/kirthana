import openpyxl


class ExcelUtils:

    @staticmethod
    def row_count(file, sheet):

        workbook = openpyxl.load_workbook(file)

        print("Available Sheets :", workbook.sheetnames)

        if sheet not in workbook.sheetnames:
            raise Exception(
                f"Sheet '{sheet}' NOT FOUND.\n"
                f"Available sheets are : {workbook.sheetnames}"
            )

        worksheet = workbook[sheet]

        return worksheet.max_row

    @staticmethod
    def read_data(file, sheet, row, column):

        workbook = openpyxl.load_workbook(file)

        worksheet = workbook[sheet]

        return worksheet.cell(row=row, column=column).value

    @staticmethod
    def write_data(file, sheet, row, column, data):

        workbook = openpyxl.load_workbook(file)

        worksheet = workbook[sheet]

        worksheet.cell(row=row, column=column).value = data

        workbook.save(file)