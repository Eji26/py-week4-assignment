## File Read & Write Challenge

This project includes a Python script that reads a text file, adds line numbers to each line, and writes the result to a new file with a `_modified` suffix.

### Run

- Open a terminal in the project root: `C:\Users\MUREITHI\Desktop\PLP\py-week4-assignment`
- Run the script:

```bash
python py-week4-assignment/file_read_write.py
```

- When prompted, enter the path to an existing text file (e.g., `input.txt`). The modified file will be created alongside the original as `input_modified.txt`.

### Error Handling

- Handles missing files, directories passed instead of files, permission errors, and invalid UTF-8 encoding, displaying clear messages without crashing.