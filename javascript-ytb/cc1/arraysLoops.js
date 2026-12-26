// first we will discuss arrays: defs, key methods, operations
let arr = [1, 2, 3, 4, 5];
console.log("initial array:", arr);

// key methods: push, pop, shift, unshift
arr.push(6);
// push: adds an element to the end of the array
console.log("after push:", arr);
// pop: removes the last element of the array
arr.pop();
console.log("after pop:", arr);
// shift: removes the first element of the array
arr.shift();
console.log("after shift:", arr);
// unshift: adds an element to the beginning of the array
arr.unshift(0);
console.log("after unshift:", arr);

//  indexing array
console.log("element at index 0:", arr[0]);
console.log("element at index 2:", arr[2]);

arr = Array.from("hello");
console.log("array from string 'hello':", arr);

// index of
console.log("index of 'h':", arr.indexOf("h"));
console.log("index of 'o':", arr.indexOf("o"));
console.log("last index of 'l':", arr.lastIndexOf("l"));

// includes
console.log("array includes 'h':", arr.includes("h"));
console.log("array includes 'z':", arr.includes("z"));

// length of array
console.log("length of array:", arr.length);

// concatenation of 2 or more arrays
let arr2 = [7, 8, 9];
let concatenated = arr.concat(arr2);
console.log("concatenated array:", concatenated);

// slicing arrays
let sliced = concatenated.slice(2, 5);
console.log("sliced array (index 2 to 4):", sliced);

// splice: removes or replaces elements in an array, the arguments are (start index, number of elements to remove, elements to add)
concatenated.splice(2, 2, "k", "m");
console.log(
  "after splice (remove 2 elements at index 2 and add 10, 11):",
  concatenated,
);

// join array elements into a string
let joined = concatenated.join(",");
console.log("joined array:", joined);

// destructuring arrays: extracting elements into variables using array pattern matching
// how it works: the first element goes to 'first', the second to 'second', and the rest go into 'rest' array
arr = ["hello", "world", "foo", "bar", ["nested"]];
let [first, second, ...rest] = arr;
console.log("to be destructured array:", arr);
console.log("first element after destructuring:", first);
console.log("second element after destructuring:", second);
console.log("rest of the elements after destructuring:", rest);

// spread operator: allows an iterable such as an array to be expanded in places where zero or more arguments or elements are expected
// why and when it is useful: it allows you to easily copy arrays, merge arrays, and pass array elements as individual arguments to functions
// copy by reference vs copy by value
console.log(
  "demonstrating copy by reference vs copy by value using spread operator",
);
let original = [1, 2, 3];
let copyByReference = original;
let copyByValue = [...original];
console.log("original array:", original);
console.log("copy by reference:", copyByReference);
console.log("copy by value:", copyByValue);
// modifying the original array to show the difference
original.push(4);
console.log("after modifying original array:");
console.log("original array:", original);
console.log("copy by reference:", copyByReference);
console.log("copy by value:", copyByValue);

// Next we will focus on looping through arrays using different methods
let loopArr = [1, 2, 3, 4, 5];

// for loop
console.log("looping using for loop:");
for (let i = 0; i < loopArr.length; i++) {
  console.log(loopArr[i]);
}

// for...of loop
console.log("looping using for...of loop:");
for (let element of loopArr) {
  console.log(element);
}

// forEach method
console.log("looping using forEach method:");
loopArr.forEach((element) => {
  console.log(element);
});
// for...of loop with entries method to get both index and element
console.log("looping using for...of with entries:");
for (let [index, element] of loopArr.entries()) {
  console.log(`index: ${index}, element: ${element}`);
}

//  Next we are going to discuss objects and their key operations
let obj = {
  name: "Alice",
  age: 25,
  city: "New York",
  hobbies: ["reading", "traveling"],
  isStudent: true,
};
console.log("initial object:", obj);

// accessing object properties
console.log("name:", obj.name);
console.log("age:", obj.age);

// adding a new property
obj.country = "USA";
console.log("after adding country:", obj);

// updating a property
obj.age = 26;
console.log("after updating age:", obj);

// deleting a property
delete obj.city;
console.log("after deleting city:", obj);

// seal vs freeze
// Object.freeze prevents modification of existing properties and addition of new properties
// Object.seal prevents addition of new properties but allows modification of existing properties

// demonstrating Object.freeze
let obj1 = { ...obj }; // creating a copy of obj before freezing it
Object.freeze(obj1);
console.log("after freezing object:", obj1);
// obj1.age = 30; // this will not change the age property
// obj1.country = "Canada"; // this will not add a new property
// console.log("after attempting modifications on frozen object:", obj1);

// demonstrating Object.seal
let obj3 = { ...obj };
Object.seal(obj3);
console.log("after sealing object:", obj3);
// obj3.age = 30; // this will change the age property
// obj3.country = "Canada"; // this will not add a new property
// console.log("after attempting modifications on sealed object:", obj3);

// iterating over object keys and values
console.log("iterating over object keys and values:");
for (let key in obj) {
  console.log(`key: ${key}, value: ${obj[key]}`);
}

// checking if a property exists in the object
console.log("checking if 'name' exists in object:", "name" in obj);
console.log("checking if 'city' exists in object:", "city" in obj);

// getting all keys and values of the object
console.log("all keys of the object:", Object.keys(obj));
console.log("all values of the object:", Object.values(obj));

// getting all entries (key-value pairs) of the object
console.log("all entries of the object:", Object.entries(obj));

// merging two objects using spread operator: add new properties from obj2 to obj and overwrite existing ones if keys overlap
let obj2 = { profession: "Engineer", isStudent: false };
let mergedObj = { ...obj, ...obj2 };
console.log("merged object:", mergedObj);

// merging two objects using Object.assign
let mergedObj2 = Object.assign({}, obj, obj2);
console.log("merged object using Object.assign:", mergedObj2);
// Note: If there are overlapping keys, the values from obj2 will overwrite those in obj in both merging methods.

// cloning an object using spread operator
let clonedObj = { ...obj };
console.log("cloned object:", clonedObj);

// cloning an object using Object.assign
let clonedObj2 = Object.assign({}, obj);
console.log("cloned object using Object.assign:", clonedObj2);

// Note: Both cloning methods create a shallow copy of the object. Changes to nested objects will affect the original object.

// deep cloning an object using JSON methods
let deepClonedObj = JSON.parse(JSON.stringify(obj));
console.log("deep cloned object:", deepClonedObj);

// destructuring an object
let { name, age, hobbies } = obj;
console.log("destructured values:", name, age, hobbies);

// Note: Deep cloning using JSON methods creates a completely independent copy of the object, including nested objects.
// However, it does not handle functions, undefined, or special object types like Date correctly.
// use for loop with in to iterate over object properties and of to iterate over array elements
for (let key in obj) {
  console.log(`key: ${key}, value: ${obj[key]}`);
}
for (let [index, hobby] of obj.hobbies.entries()) {
  console.log(`index: ${index}, hobby: ${hobby}`);
}

// Focus on shallow copy and deepcopy when what changes
console.log("demonstrating shallow copy vs deep copy for nested objects");
let newObject = {
  name: "John",
  hobbies: ["reading", "traveling"],
  address: {
    city: "New York",
    zip: "10001",
  },
  isStudent: false,
  grades: [90, 85],
  projects: ["Project A", "Project B"],
  skills: ["JavaScript", "Python"],
  certifications: ["AWS Certified Developer", "Certified Scrum Master"],
  languages: ["English", "Spanish"],
};

console.log("new object:", newObject);

// shallow copy using spread operator
let shallowCopy = { ...newObject };
console.log("shallow copy:", shallowCopy);

// make a change to the shallow copy and then observe the effect on the original object
// 3 changes made to demonstrate shallow copy behavior
// 1. Changing a primitive property (isStudent)
// 2. Modifying an array (hobbies)
// 3. Modifying a nested object (address)

shallowCopy.isStudent = true;
shallowCopy.hobbies.push("coding");
shallowCopy.address.city = "Los Angeles";
console.log("after changing shallow copy:");
console.log("shallow copy:", shallowCopy);
console.log("original object:", newObject);

// we can see that isStudent change does not affect the original object,
// but changes to the array (hobbies) and nested object (address) do affect the original object due to shallow copy behavior.

// deep copy using JSON methods
let deepCopy = JSON.parse(JSON.stringify(newObject));
console.log("deep copy:", deepCopy);

// make a change to the deep copy and then observe the effect on the original object
deepCopy.isStudent = true;
deepCopy.hobbies.push("cooking");
deepCopy.address.city = "Nevada";
console.log("after changing deep copy:");
console.log("deep copy:", deepCopy);
console.log("original object:", newObject);

// we can see that changes to the deep copy do not affect the original object, demonstrating deep copy behavior.
// this demonstrates that deep copy creates a completely independent copy of the original object, including nested objects and arrays.
// Underline Logic: Shallow copy only copies the top-level properties, so changes to nested objects or arrays affect the original object, whereas deep copy creates a completely independent copy, including nested objects and arrays. One is by reference, the other is by value.
