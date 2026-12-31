# File Reader – Node.js

A simple Node.js application that reads a text file from the project directory and displays its contents in the terminal. It uses the built-in File System module and ES Modules (ESM) syntax.

The program also handles file-reading errors, ensuring that an appropriate message is displayed when the specified file cannot be accessed.

## Features

- Reads files from the project directory.
- Displays the complete file contents, including multiple lines.
- Handles errors when a file cannot be opened or read.
- Uses modern JavaScript ES Modules syntax.
- Does not require any third-party packages.

## Project Structure

```
file-reader/
│
├── package.json
├── main.js
├── sample.txt
└── README.md
```

## Requirements

Before running the application, ensure you have:

- [Node.js](https://nodejs.org/) installed (version 20.11.0 or later).
- A code editor, such as Visual Studio Code.
- A terminal or command-line interface.

## Getting Started

### 1. Clone the Repository

```
git clone <repository-url>
```

Navigate into the project directory:

```
cd file-reader
```

### 2. Configure ES Modules

Open your `package.json` file and add `"type": "module"`.

```
{
  "type": "module"
}
```

This tells Node.js to interpret `.js` files in the project as ES Modules, allowing the use of `import` and `export` statements.

### 3. Create the Text File

Create a file named `sample.txt` in the project directory.

You can add any text to the file. For example:

```
My name is Aisosa.
I am learning Node.js.
I am practising file handling.
```

### 4. Understanding the Implementation

The application uses the following code:

```
import fs from 'node:fs';
import path from 'node:path';

// Specify the file to read
const filePath = path.join(import.meta.dirname, 'sample.txt');

// Read the file
fs.readFile(filePath, 'utf8', (err, data) => {
  //handle file can be open error
    if (err) {
        console.log('===========Error: Unable to open the file.==========');
        console.log(err.message);
        console.log('=====================================================')
        return;
    }

    // Display the entire file content
    console.log('==============File read Successfully===============');
    console.log(data);
    console.log('===================================================')
});
```

**Code Breakdown**

- `import fs from 'node:fs'`: Imports Node.js's built-in File System module, which provides methods for working with files.
- `import path from 'node:path'`: Imports the Path module, which helps construct file paths correctly across operating systems.
- `import.meta.dirname`: Retrieves the absolute directory path of the current JavaScript module.
- `path.join()`: Combines the directory path with the filename to obtain the location of `sample.txt`.
- `fs.readFile()`: Reads the specified file asynchronously without blocking the event loop.
- `'utf8'`: Specifies the character encoding so that the file contents are returned as readable text.
- `err`: Contains error information if the file cannot be accessed or read.
- `data`: Contains the complete contents of the file when the operation succeeds.
- `return`: Stops further execution inside the callback when an error occurs.

The `readFile()` method reads the entire file, not just its first line. This means there is no need to create a separate loop to retrieve multiple lines.

## Running the Application

Once everything is set up, run the following command from your project directory:

```
node main.js
```

### Expected Output

If `sample.txt` contains:

```
My name is Aisosa.
I am learning Node.js.
I am practising file handling.
```

The terminal will display:

```
File contents:

My name is Aisosa.
I am learning Node.js.
I am practising file handling.
```

## Error Handling

The application checks for errors before displaying the file contents.

For example, if `sample.txt` does not exist, the program will display an error message similar to:

```
Error: Unable to open the file.
ENOENT: no such file or directory...
```

This prevents the application from attempting to display content that was not successfully retrieved.

## Technologies Used

| Technology         | Purpose                        |
| ------------------ | ------------------------------ |
| Node.js            | JavaScript runtime environment |
| File System (`fs`) | Reading file contents          |
| Path (`path`)      | Handling file paths            |
| ES Modules         | Importing built-in modules     |

## Conclusion

This project demonstrates a basic approach to file handling in Node.js. It covers reading files asynchronously, working with file paths, displaying multiple lines of content and handling common file access errors.

It is a small exercise, but it introduces concepts that are useful when building larger Node.js applications.
