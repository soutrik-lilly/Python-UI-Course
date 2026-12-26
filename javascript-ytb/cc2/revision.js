// simple ones

let varName = "hello";
console.log(varName[0]);
console.log(varName[1]);
console.log(varName.toUpperCase());
console.log(varName.toLowerCase());
console.log(varName.includes("h")); // checks if the string includes the character "h"
console.log(varName.indexOf("e")); // returns the index of the first occurrence of "e"

// assignment operators in JavaScript
let x = 10;
let y = 5;

console.log("Initial values - x:", x, "y:", y);

// Using assignment operators
x += y; // equivalent to x = x + y
console.log("After x += y, x:", x);

x -= y; // equivalent to x = x - y
console.log("After x -= y, x:", x);

x *= y; // equivalent to x = x * y
console.log("After x *= y, x:", x);

x /= y; // equivalent to x = x / y
console.log("After x /= y, x:", x);

// increment and decrement operators in JavaScript
x = 5;
console.log("Before increment and decrement, x:", x);
x++; // equivalent to x = x + 1
console.log("After x++, x:", x);

x--; // equivalent to x = x - 1
console.log("After x--, x:", x);

// conditional statements in JavaScript
let studentMarks = 87;
if (studentMarks >= 90) {
  console.log("Grade: A");
} else if (studentMarks >= 80) {
  console.log("Grade: B");
} else if (studentMarks >= 70) {
  console.log("Grade: C");
} else if (studentMarks >= 60) {
  console.log("Grade: D");
} else {
  console.log("Grade: F");
}

//  LOOPS

for (let i = 0; i < 5; i++) {
  console.log("Basic Loop iteration:", i);
}

// for...of loop for arrays
let array = [1, 2, 3, 4, 5];
console.log("Array elements:", array);
for (let value of array) {
  console.log("Array value:", value);
}
// for...in loop for objects
let user = {
  name: "John Doe",
  age: 30,
  email: "john.doe@example.com",
};

console.log("User details:", user);

for (let property in user) {
  console.log(property + ":", user[property]);
}

// functions definitions ways:

// basic function definition
function myFunction() {
  console.log("This is a function definition example.");
}

myFunction();
// function expression definition using a variable
const myFunctionExpression = function () {
  console.log("This is a function expression example.");
};
myFunctionExpression();

//  Arrays: all about arrays in JavaScript

let fruits = ["apple", "banana", "cherry"];
console.log("Fruits array:", fruits);

// Accessing array elements
console.log("First fruit:", fruits[0]);
console.log("Second fruit:", fruits[1]);

// Adding elements to an array
fruits.push("dates");
console.log("After push, fruits array:", fruits);

// Removing elements from an array
fruits.pop();
console.log("After pop, fruits array:", fruits);

// Iterating over an array
for (let fruit of fruits) {
  console.log("Fruit:", fruit);
}
// Array methods: map, filter, reduce
let numbers = [11, 21, 33, 44, 55];
console.log("Numbers array:", numbers);

// map method
let squaredNumbers = numbers.map((num) => num * num);
console.log("Squared numbers:", squaredNumbers);

// filter method
let evenNumbers = numbers.filter((num) => num % 2 === 0);
console.log("Even numbers:", evenNumbers);

// reduce method
let sum = numbers.reduce((acc, num) => acc + num, 0);
console.log("Sum of numbers:", sum);

// special methods: find, some, every, findIndex, includes

// find method: returns the first element that satisfies the provided testing function
let firstEven = numbers.find((num) => num % 2 === 0);
console.log("First even number:", firstEven);

// some method: checks if at least one element satisfies the provided testing function
let hasEven = numbers.some((num) => num % 2 === 0);
console.log("Array has even number:", hasEven);

// every method: checks if all elements satisfy the provided testing function
let allEven = numbers.every((num) => num % 2 === 0);
console.log("All numbers are even:", allEven);

// findIndex method: returns the index of the first element that satisfies the provided testing function
let firstEvenIndex = numbers.findIndex((num) => num % 2 === 0);
console.log("Index of first even number:", firstEvenIndex);

// includes method: checks if an array includes a certain element
let hasThree = numbers.includes(3);
console.log("Array includes number 3:", hasThree);

// sort method: sorts the elements of an array in place and returns the sorted array
let sortedNumbers = numbers.sort((a, b) => a - b);
console.log("Sorted numbers:", sortedNumbers);

// reverse method: reverses the order of the elements in an array in place
let reversedNumbers = numbers.reverse();
console.log("Reversed numbers:", reversedNumbers);

// concat method
let moreNumbers = [6, 7, 8];
let combinedNumbers = numbers.concat(moreNumbers);
console.log("Combined numbers:", combinedNumbers);

// slice method: slices a portion of an array and returns a new array without modifying the original array
let slicedNumbers = combinedNumbers.slice(2, 5);
console.log("Sliced numbers (index 2 to 4):", slicedNumbers);

// splice method: changes the contents of an array by removing or replacing existing elements and/or adding new elements
let splicedNumbers = combinedNumbers.splice(2, 3);
console.log(
  "Spliced numbers (removed 3 elements from index 2):",
  splicedNumbers,
);
console.log("Combined numbers after splice:", combinedNumbers);

// forEach method: executes a provided function once for each array element
combinedNumbers.forEach((num, index) => {
  console.log(`Element at index ${index}:`, num);
});

// object definition and methods

let person = {
  firstName: "John",
  lastName: "Doe",
  age: 30,
  last3MonthsSalary: {
    january: 3000,
    february: 3200,
    march: 3100,
  },
  fullName: function () {
    return this.firstName + " " + this.lastName;
  },
};

console.log("Full Object:", person);
console.log("Full Name:", person.fullName());
console.log("Last 3 Months Salary:", person.last3MonthsSalary);
console.log("January Salary:", person.last3MonthsSalary.january);
console.log("February Salary:", person.last3MonthsSalary.february);
console.log("March Salary:", person.last3MonthsSalary.march);
console.log(`The full name of the person is: ${person.fullName()}`);

// add new key-value pair to the person object
person.middleName = "William";
console.log("Updated Full Object with Middle Name:", person);
console.log(
  "Full Name with Middle Name:",
  `${person.firstName} ${person.middleName} ${person.lastName}`,
);
// update the fullName method to include middleName
person.fullName = function () {
  return this.firstName + " " + this.middleName + " " + this.lastName;
};
console.log("Full Name using updated fullName method:", person.fullName());

// delete a key-value pair from the person object
delete person.middleName;
console.log("Updated Full Object after deleting Middle Name:", person);
console.log(
  "Full Name using updated fullName method after deleting Middle Name:",
  person.fullName(),
);
// update the fullName method to exclude middleName after deletion
person.fullName = function () {
  return this.firstName + " " + this.lastName;
};
console.log(
  "Full Name using updated fullName method after excluding Middle Name:",
  person.fullName(),
);

// view using Object form using Object.keys, Object.values, and Object.entries
console.log("Person Object Keys:", Object.keys(person));
console.log("Person Object Values:", Object.values(person));
console.log("Person Object Entries:", Object.entries(person));

//  IMP property is freeze: prevents modification of existing properties and addition of new properties
Object.freeze(person);
console.log("Person Object after freeze:", person);
// person.age = 35; // this will not change the age property
// person.middleName = "William"; // this will not add a new property
// console.log("Person Object after attempting modifications:", person);

// IMP property is seal: prevents addition of new properties but allows modification of existing properties
person = {
  firstName: "John",
  lastName: "Doe",
  age: 30,
};
Object.seal(person);
console.log("Person Object after seal:", person);
person.age = 35; // this will change the age property
// person.middleName = "William"; // this will not add a new property
console.log("Person Object after attempting modifications:", person);
