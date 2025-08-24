f =  open('myfile.txt','a')

def write_file(content, filename='file.txt'):
    try:
        with open(filename, 'a') as f:
            f.write(content)
        print("Successfully written")
    except Exception as e:
        print(f"Error writing to file: {e}")


write_file(" now it's working")