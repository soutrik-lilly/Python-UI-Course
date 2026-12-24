// In this we will explore and demonstrate the usage of map, reduce, and filter functions in JavaScript

// Example array to work with
const numbers = [1, 2, 3, 4, 5];

console.log("Original numbers:", numbers);
// Using map to create a new array with each element squared
const squaredNumbers = numbers.map((num) => num * num);
console.log("Squared numbers:", squaredNumbers);

// use filter to create a new array with elements that satisfy a condition
numbers.filter((num) => num % 2 === 0); // Example: filter even numbers

// use of reduce to accumulate values into a single result
numbers.reduce((acc, curr) => acc + curr, 0);

// Using map and filter together to get the squared even numbers
const squaredEvenNumbers = numbers
  .filter((num) => num % 2 === 0)
  .map((num) => num * num);
console.log("Squared even numbers:", squaredEvenNumbers);

// Using reduce and filter together to get the sum of even numbers
const sumOfEvenNumbers = numbers
  .filter((num) => num % 2 === 0)
  .reduce((acc, curr) => acc + curr, 0);
console.log("Sum of even numbers:", sumOfEvenNumbers);

// Example array of user objects with name and age properties
const user = [
  { name: "Alice", age: 25 },
  { name: "Bob", age: 30 },
  { name: "Charlie", age: 35 },
];

console.log("Original users details:", user);

// Using map to create a new array with just the names of the users
// the way to use map is (element => transformation of that element into a new value for the new array)
// and it returns a new array with the transformed values
const userNames = user.map((u) => u.name);
console.log("User names:", userNames);

// Using filter to create a new array with users older than 30
// the way to use filter is (element => condition)
// and it returns a new array with only the elements that satisfy the condition
const usersOlderThan30 = user.filter((u) => u.age > 30);
console.log("Users older than 30:", usersOlderThan30);

// Using reduce to calculate the total age of all users
// the way to use reduce is (accumulator, currentValue) => newAccumulator
// and it returns a single value which is the final accumulated result
const totalAge = user.reduce((acc, curr) => acc + curr.age, 0);
console.log("Total age of users:", totalAge);

// Using map and reduce together to calculate the sum of all squared numbers
const sumOfSquaredNumbers = numbers
  .map((num) => num * num)
  .reduce((acc, curr) => acc + curr, 0);
console.log("Sum of squared numbers:", sumOfSquaredNumbers);

// Using filter and map together to get the names of users older than 30
const namesOfUsersOlderThan30 = user
  .filter((u) => u.age > 30)
  .map((u) => u.name);
console.log("Names of users older than 30:", namesOfUsersOlderThan30);

// Example array of library members with name, books, and daysVisited properties
const membersLibrary = [
  { name: "Alice", books: 3, daysVisited: 10 },
  { name: "Bob", books: 5, daysVisited: 15 },
  { name: "Charlie", books: 2, daysVisited: 8 },
];
console.log("Original library members:", membersLibrary);

// Using map to get the number of books each member has
const booksPerMember = membersLibrary.map((m) => m.books);
console.log("Books per member:", booksPerMember);

// Using reduce to calculate the total number of books in the library
const totalBooks = membersLibrary.reduce((acc, curr) => acc + curr.books, 0);
console.log("Total number of books:", totalBooks);

// Using filter to get members who visited more than or equal to 10 days
const frequentVisitors = membersLibrary.filter((m) => m.daysVisited >= 10);
console.log("Frequent visitors:", frequentVisitors);

// Using reduce to calculate the total number of days visited by all members
const totalDaysVisited = membersLibrary.reduce(
  (acc, curr) => acc + curr.daysVisited,
  0,
);
console.log("Total days visited by all members:", totalDaysVisited);

// Using map and filter together to get the names of members who visited more than 10 days
const namesOfFrequentVisitors = membersLibrary
  .filter((m) => m.daysVisited > 10)
  .map((m) => m.name);
console.log("Names of frequent visitors:", namesOfFrequentVisitors);

// Using map and reduce together to get the total number of books for members who visited more than 10 days
const totalBooksOfFrequentVisitors = membersLibrary
  .filter((m) => m.daysVisited > 10)
  .map((m) => m.books)
  .reduce((acc, curr) => acc + curr, 0);
console.log("Total books of frequent visitors:", totalBooksOfFrequentVisitors);

// Using filter and reduce together to get the total number of books for members who visited more than 10 days
const totalBooksOfFrequentVisitorsAlt = membersLibrary
  .filter((m) => m.daysVisited > 10)
  .reduce((acc, curr) => acc + curr.books, 0);
console.log(
  "Total books of frequent visitors (alternative):",
  totalBooksOfFrequentVisitorsAlt,
);

// Using map, filter, and reduce together to get the total number of books for members who visited more than 10 days and have more than 3 books
const totalBooksOfFrequentVisitorsWithManyBooks = membersLibrary
  .filter((m) => m.daysVisited > 10)
  .filter((m) => m.books > 3)
  .map((m) => m.books)
  .reduce((acc, curr) => acc + curr, 0);
console.log(
  "Total books of frequent visitors with many books:",
  totalBooksOfFrequentVisitorsWithManyBooks,
);

// Using map, filter, and reduce together to get the total number of books for members who visited more than or equal to 10 days and have more than 3 books
const totalBooksOfFrequentVisitorsWithManyBooksAlt = membersLibrary
  .filter((m) => m.daysVisited >= 10)
  .filter((m) => m.books > 3)
  .map((m) => m.books)
  .reduce((acc, curr) => acc + curr, 0);
console.log(
  "Total books of frequent visitors with many books (alternative):",
  totalBooksOfFrequentVisitorsWithManyBooksAlt,
);
