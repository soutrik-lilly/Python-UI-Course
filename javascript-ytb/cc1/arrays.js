//  Arrays: all about arrays in JavaScript

let fruits = ["apple", "banana", "cherry"];
console.log("Fruits array:", fruits);

// Accessing array elements
console.log("First fruit:", fruits[0]);
console.log("Second fruit:", fruits[1]);

// Adding elements to an array
fruits.push("date");
console.log("After push, fruits array:", fruits);

// Removing elements from an array
fruits.pop();
console.log("After pop, fruits array:", fruits);

// Iterating over an array
for (let fruit of fruits) {
  console.log("Fruit:", fruit);
}
// Array methods: map, filter, reduce
let numbers = [1, 2, 3, 4, 5];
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

// find method: method that returns the first element that satisfies the provided testing function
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

// concat method: merges two or more arrays and returns a new array without modifying the original arrays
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

// find method on combinedNumbers
let firstCombinedEven = combinedNumbers.find((num) => num % 2 === 0);
console.log("First even number in combined numbers:", firstCombinedEven);

// filter method on combinedNumbers
let combinedEvenNumbers = combinedNumbers.filter((num) => num % 2 === 0);
console.log("Even numbers in combined numbers:", combinedEvenNumbers);

// reduce method on combinedNumbers
let combinedSum = combinedNumbers.reduce((acc, num) => acc + num, 0);
console.log("Sum of combined numbers:", combinedSum);

// some method on combinedNumbers
let hasCombinedEven = combinedNumbers.some((num) => num % 2 === 0);
console.log("Combined numbers has even number:", hasCombinedEven);

// every method on combinedNumbers
let allCombinedEven = combinedNumbers.every((num) => num % 2 === 0);
console.log("All combined numbers are even:", allCombinedEven);

// findIndex method on combinedNumbers
let firstCombinedEvenIndex = combinedNumbers.findIndex((num) => num % 2 === 0);
console.log(
  "Index of first even number in combined numbers:",
  firstCombinedEvenIndex,
);

// includes method on combinedNumbers
let hasCombinedThree = combinedNumbers.includes(3);
console.log("Combined numbers includes number 3:", hasCombinedThree);

// map method on combinedNumbers
let doubledCombinedNumbers = combinedNumbers.map((num) => num * 2);
console.log("Doubled combined numbers:", doubledCombinedNumbers);

// reduceRight method on combinedNumbers
let combinedSumRight = combinedNumbers.reduceRight((acc, num) => acc + num, 0);
console.log("Sum of combined numbers using reduceRight:", combinedSumRight);

// every method on doubledCombinedNumbers
let allDoubledEven = doubledCombinedNumbers.every((num) => num % 2 === 0);
console.log("All doubled combined numbers are even:", allDoubledEven);
