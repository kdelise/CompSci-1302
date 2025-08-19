from Kadie_Jenkins_Lab12_FileProcessor import FileProccessor

file1_path = 'text1.txt'
file2_path = 'text2.txt'
result_path = 'result.txt'
text_file_path = 'text1.txt'
csv_file_path = 'text1.csv'

FileProccessor.merge(file1_path, file2_path, result_path)

FileProccessor.copy(file1_path, 3)

FileProccessor.convert_to_csv(text_file_path, csv_file_path)

FileProccessor.file_statistics(file1_path)
