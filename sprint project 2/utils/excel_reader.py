from openpyxl import load_workbook
def read_basic_profile_data(file_path):
   wb = load_workbook(file_path)
   sheet = wb["BasicProfile"]
   data = []
   for row in sheet.iter_rows(min_row=2, values_only=True):
       data.append({
           "name": row[0],
           "email": row[1]
       })
   return data
