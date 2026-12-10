
class MyArrayMethod {
  constructor(array) {
    // Store the array passed when creating the class.
    this.array = array;
  }

  every(callback) {
    // Check each element. Return false if one fails the condition.
    for (const element of this.array) {
      if (!callback(element)) {
        return false;
      }
    }

    // All elements passed the condition.
    return true;
  }

  some(callback) {
    // Return true as soon as an element passes the condition.
    for (const element of this.array) {
      if (callback(element)) {
        return true;
      }
    }

    // No element passed the condition.
    return false;
  }

  find(callback) {
    // Return the first element that passes the condition.
    for (const element of this.array) {
      if (callback(element)) {
        return element;
      }
    }

    // Return undefined if no matching element is found.
    return undefined;
  }
}

const numbers = new MyArrayMethod([3, 3, 3, 5, 4, 7, 2, 3]);

// Check if every number is even.
console.log(numbers.every((number) => number % 2 === 0));

// Check if at least one number is even.
console.log(numbers.some((number) => number % 2 === 0));

// Find the first number equal to 2.
console.log(numbers.find((number) => number === 2));
  
