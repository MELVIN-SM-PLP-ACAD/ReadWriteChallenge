#  File Read & Write Challenge  

##  Description  
This project demonstrates **file handling in Python** by reading from an existing file, modifying its contents, and writing the modified version to a new file.  
It also includes **error handling** to gracefully manage cases where the input file might not exist or cannot be read.  

---

##  Features  
- Reads content from a user-provided file  
- Handles missing or unreadable files with clear error messages  
- Writes modified content to a new file  
- Demonstrates best practices for **exception handling** in Python  

---

##  How It Works  
1. The program asks the user to enter the **filename** they want to read.  
2. It attempts to open the file:  
   - If successful, the content is read, modified (converted to uppercase), and written to a **new file**.  
   - If the file does not exist or can’t be read, an error message is displayed.  
3. The new file will be created with the prefix `modified_` added to the original filename.  

---

##  Example  

**Input file (`example.txt`)**  
