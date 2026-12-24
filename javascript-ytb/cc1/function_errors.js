// create error and then handle it using try-catch-finally, explore different scenarios
try {
  // create an error
  throw new Error("This is a custom error");
} catch (error) {
  console.log("Caught an error:", error.message);
} finally {
  console.log("Finally block executed");
}

// another scenario: handling a reference error
try {
  console.log(`Value of undefined variable:`, undefinedVariable);
} catch (error) {
  console.log("Caught an error:", error.message);
} finally {
  console.log("Finally block executed");
}

// another scenario: handling a type error
try {
  const num = 5;
  num.toUpperCase(); // this will throw a type error
} catch (error) {
  console.log("Caught an error:", error.message);
} finally {
  console.log("Finally block executed");
}

// another scenario: handling a syntax error
try {
  eval("console.log('Hello)"); // this will throw a syntax error
} catch (error) {
  console.log("Caught an error:", error.message);
} finally {
  console.log("Finally block executed");
}

// another scenario: handling a custom error
try {
  throw new Error("This is a custom error");
} catch (error) {
  console.log("Caught an error:", error.message);
} finally {
  console.log("Finally block executed");
}

//  Next we will discuss Functions , ways to define them , types of functions

// basic function definition and usage
function greet(name) {
  console.log(`Hello, ${name}!`);
}

// function with default parameter value
function greetWithDefault(name, age = 22) {
  console.log(`Hello, ${name}! You are ${age} years old.`);
}

// function with rest parameters
function greetWithRest(name, ...otherInfo) {
  console.log(`Hello, ${name}!`);
  console.log(`Other info:`, otherInfo);
}

// arrow function definition: The format is (parameters) => { function body }
const greetArrow = (name) => {
  console.log(`Hello, ${name}!`);
};

// arrow function with implicit return
const add = (a, b) => a + b;
// arrow function with single parameter and implicit return
const square = (x) => x * x;
// arrow function with no parameters
const greetNoParams = () => console.log("Hello!");
// arrow function with rest parameters
const greetWithRestArrow = (name, ...otherInfo) => {
  console.log(`Hello, ${name}!`);
  console.log(`Other info:`, otherInfo);
};

// call all the above defined functions
console.log("Calling all defined functions:");
greet("Alice");
greetWithDefault("Bob");
greetWithDefault("Charlie", 30);
greetWithRest("Dave", "info1", "info2");
greetArrow("Eve");
console.log(add(2, 3));
console.log(square(4));
greetNoParams();
greetWithRestArrow("Frank", "infoA", "infoB");

// rest parameters: allows a function to accept an indefinite number of arguments as an array
function sumAll(...numbers) {
  return numbers.reduce((acc, curr) => acc + curr, 0);
}
console.log("Calling sumAll with multiple arguments:");
console.log(sumAll(1, 2, 3, 4, 5)); // Output: 15
