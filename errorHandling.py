fileName = input("Enter the file name :")

try:
  file = open(f'{fileName}') 
  print(file.read())
except FileNotFoundError:
  print("file not found; Enter the correct file name and extension, please")