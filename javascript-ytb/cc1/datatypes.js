// we start with defining the variables and then we check different datatypes
var helloWorld = "Hello, World!";
console.log(typeof helloWorld);

helloWorld = 42;
console.log(typeof helloWorld);

helloWorld = true;
console.log(typeof helloWorld);

helloWorld = { greeting: "Hello, World!" };
console.log(typeof helloWorld);

helloWorld = ["Hello", "World"];
console.log(typeof helloWorld);

helloWorld = null;
console.log(typeof helloWorld);

helloWorld = undefined;
console.log(typeof helloWorld);

// variable declaration var let and const

var varVariable = "I am a var variable";
console.log(varVariable);

varVariable = "I can be reassigned";
console.log(varVariable);

let letVariable = "I am a let variable";
console.log(letVariable);

letVariable = "I can be reassigned";
console.log(letVariable);

const CONSTANT = "I am a const variable";
console.log(CONSTANT);

// constVariable = "I cannot be reassigned"; // This will throw an error if uncommented

// var is function-scoped and can be redeclared and reassigned
// let is block-scoped and can be reassigned but not redeclared
// const is block-scoped and cannot be reassigned or redeclared

if (true) {
    var varInsideIf = "I am inside if block";
    let letInsideIf = "I am inside if block";
    const constInsideIf = "I am inside if block";
    console.log(varInsideIf);
    console.log(letInsideIf);
    console.log(constInsideIf);
}
// varInsideIf is accessible here because var is function-scoped
console.log(varInsideIf);
// console.log(letInsideIf); // This will throw an error if uncommented
// console.log(constInsideIf); // This will throw an error if uncommented
