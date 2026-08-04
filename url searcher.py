import tkinter as tk
from tkinter import filedialog, simpledialog
import os
import logging
from concurrent.futures import ThreadPoolExecutor

def setup_logging():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def sanitize_filename(url):
    for char in ['://', '/', ':', '*', '?', '"', '<', '>', '|']:
        url = url.replace(char, '_')
    return url

def process_url(input_file_path, output_folder, url):
    output_file_path = os.path.join(output_folder, sanitize_filename(url) + ".txt")
    with open(input_file_path, 'r', encoding='utf-8', errors='ignore') as input_file, \
         open(output_file_path, 'w', encoding='utf-8') as output_file:
        for line in input_file:
            if url in line:
                output_file.write(line)

def filter_links(input_file_path, output_folder, urls):
    with ThreadPoolExecutor() as executor:
        futures = [executor.submit(process_url, input_file_path, output_folder, url) for url in urls]
        for future in futures:
            future.result()

def get_user_input():
    root = tk.Tk()
    root.withdraw()

    input_file_path = filedialog.askopenfilename(title="Select the input file")
    if not input_file_path:
        logging.info("No input file selected. The transaction has been cancelled.")
        return None, None, None

    output_folder = os.path.dirname(input_file_path)

    urls = simpledialog.askstring("KEY", "Enter the Keywords to be searched, separated by commas:")
    if not urls:
        logging.info("Key not entered. Transaction canceled")
        return None, None, None

    return input_file_path, output_folder, [url.strip() for url in urls.split(',')]

def main():
    setup_logging()
    input_file_path, output_folder, urls = get_user_input()
    if input_file_path and output_folder and urls:
        filter_links(input_file_path, output_folder, urls)
        logging.info("Process completed.")

if __name__ == "__main__":
    main()
