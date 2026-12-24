// arithmetic, string and logical operations in javascript
const x = 10;
const y = 5;
const z = "2";

// arithmetic operations
console.log(x + y); // addition
console.log(x - y); // subtraction
console.log(x * y); // multiplication
console.log(x / y); // division
console.log(x % y); // modulus

// string plus numeric concatenation
console.log(x + z); // numeric plus string results in string concatenation
console.log(x - z); // numeric minus string results in numeric subtraction
console.log(x * z); // numeric times string results in numeric multiplication
console.log(x / z); // numeric divided by string results in numeric division
console.log(x % z); // numeric modulus string results in numeric modulus

// string mathematical operations
let x1 = "hello";
let y1 = "world";

console.log(x1 + y1); // string concatenation
console.log(x1 - y1); // string minus string results in NaN
console.log(x1 * y1); // string times string results in NaN
console.log(x1 / y1); // string divided by string results in NaN
console.log(x1 % y1); // string modulus string results in NaN

// type conversion
console.log(typeof Number(z)); // convert string to number
console.log(typeof String(x)); // convert number to string
console.log(typeof Boolean(x)); // convert number to boolean
console.log(typeof Boolean(0)); // convert 0 to boolean (false)
// parseX functions for converting strings to numbers or floating-point numbers
console.log(typeof parseInt(z)); // convert string to integer
console.log(typeof parseFloat(z)); // convert string to floating-point number
console.log(parseInt("10.5")); // convert string to integer (10)
console.log(parseFloat("10.5")); // convert string to floating-point number (10.5)

// .toString methods for converting values to different types
console.log(typeof y.toString()); // convert string to string (no change)
console.log(typeof x.toString()); // convert number to string

// All kinds of comparison operators

// equality vs strict equality
console.log("Equality vs strict equality:");
x1 = "10";
y1 = 10;
console.log(x1 == y1); // equality (true because values are equal)
console.log(x1 === y1); // strict equality (false because types are different)
console.log(undefined == null); // true because both are considered equal in non-strict comparison
console.log(undefined === null); // false because types are different
console.log("1,2" == [1, 2]);
console.log("1,2" === [1, 2]); // strict equality (false)

console.log("Relational operators:");
x1 = 10;
y1 = 7;

console.log(x1 > y1); // greater than
console.log(x1 < y1); // less than
console.log(x1 >= y1); // greater than or equal to
console.log(x1 <= y1); // less than or equal to

// non-equality operator
console.log("Non-equality operators:");
x1 = 10;
y1 = "10";
console.log(x1 != y1); // not equal (true because 10 is not equal to 7)
console.log(x1 !== y1); // strict not equal (true because types are the same but values are different)
