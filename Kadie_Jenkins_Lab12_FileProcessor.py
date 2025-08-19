import os
import csv

class FileProccessor:
  def merge(file1_path, file2_path, result_path):
    try:
      with open(file1_path, 'r') as file1, open(file2_path, 'r') as file2, open(result_path, 'w') as result:
          result.write(file1.read())
          result.write('\n')
          result.write(file2.read())
      print(f"Files '{file1_path}' and '{file2_path}' merged into '{result_path}'")
    except FileNotFoundError as e:
       print(f'Check File Paths {e}')
    except IOError as e:
       print(f'Error reading or writing files {e}')
  def copy(file1_path, num_copies):
    try:
      for i in range(1, num_copies +1):
        copy_path = f'{os.path.splitext(file1_path)[0]}_copy{i}{os.path.splitext(file1_path)[1]}'
        with open(file1_path,'r') as original, open(copy_path, 'w') as copy_file:
          copy_file.write(original.read())
        print(f'Copy {i} created at {copy_path}')
    except FileNotFoundError as e:
       print(f'Check File Paths {e}')
    except IOError as e:
       print(f'Error reading or writing files {e}')

  def convert_to_csv(text_file_path, csv_file_path):
    try:
            with open(text_file_path, 'r') as text_file, open(csv_file_path, 'w', newline='') as csv_file:
                writer = csv.writer(csv_file)
                for line in text_file:
                    writer.writerow([line.strip()])
    except FileNotFoundError as e:
       print(f'Check File Paths {e}')
    except IOError as e:
       print(f'Error reading or writing files {e}')

  def file_statistics(file_path):
    try:
            with open(file_path, 'r') as file:
                lines = file.readlines()
                num_lines = len(lines)
                num_words = sum(len(line.split()) for line in lines)
            print(f"File '{file_path}' has {num_lines} lines and {num_words} words.")
    except FileNotFoundError as e:
        print(f'Check File Paths {e}')
    except IOError as e:
       print(f'Error reading or writing files {e}')