// logical constructs like && and || are used to combine conditions
// use of if-else, while to control flow
// ternary operator for simple conditions
// switch for multiple cases

// lets define some variables
let x = 20;
let y = 10;

// simple comparison
console.log("checking if else conditions");
if (x > y && y > 5) {
  console.log("x is greater than y and y > 5");
} else {
  console.log("condition not met for x and y");
}

// if else-if else
console.log("checking if else-if else");
if (x > y) {
  console.log("x > y");
} else if (x == y) {
  console.log("x == y");
} else {
  console.log("x < y");
}

// single line if
console.log("single line if");
if (x > y) console.log("x > y");

// Use of while and do-while loops

let i = 0;
// continue loop until i < 3
console.log("while loop");
while (i < 3) {
  console.log(i);
  i++;
}
// do-while means: run at least once then check condition and repeat if true
console.log("do-while loop");
let k = 0;
do {
  console.log(k);
  k++;
} while (k < 3);
{
  console.log("done");
}

// ternary operator: condition ? true : false
console.log("ternary operator");
const condition = x > y ? "x is bigger than y" : "x is not bigger than y";
console.log(condition);

// case statement
x = 20;
console.log("switch case");
switch (x) {
  case 10:
    console.log("x is 10");
    break;
  case 20:
    console.log("x is 20");
    break;
  default:
    console.log("x is neither 10 nor 20");
}
