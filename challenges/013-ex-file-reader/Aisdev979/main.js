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
