// we will discuss about sets and how it differs from arrays in JavaScript
// A set is a collection of unique values, meaning it cannot contain duplicate elements.

// ways to define or create a set
// 1. Using the Set constructor with an array (duplicates will be removed)
// 2. Using the Set constructor without any arguments and adding elements individually
const anotherSet = new Set();
anotherSet.add(1);
anotherSet.add(2);
anotherSet.add(2); // duplicate, will not be added
console.log("another set:", anotherSet);

// directly creating a set with an array (duplicates will be removed)
const mySet = new Set([1, 2, 3, 4, 4, 5]);
console.log("my set:", mySet);

// properties
// 1. size: returns the number of elements in the set
console.log("size of my set:", mySet.size);
// methods
// 1. add: adds a new element to the set
mySet.add(6);
console.log("after adding 6:", mySet);
// 2. delete: removes an element from the set
mySet.delete(3);
console.log("after deleting 3:", mySet);

// 3. has: checks if an element exists in the set
console.log("my set has 4:", mySet.has(4));
console.log("my set has 3:", mySet.has(3));

// 4. clear: removes all elements from the set
mySet.clear();
console.log("after clearing my set:", mySet);

// Note: Sets are useful when you need to store unique values and perform operations like union, intersection, and difference efficiently.
// Example: Union, Intersection, and Difference
const setA = new Set([1, 2, 3]);
const setB = new Set([3, 4, 5]);

// Union
const union = new Set([...setA, ...setB]);
console.log("union of setA and setB:", union);

// Intersection
const intersection = new Set([...setA].filter((x) => setB.has(x)));
console.log("intersection of setA and setB:", intersection);

// Difference
const difference = new Set([...setA].filter((x) => !setB.has(x)));
console.log("difference of setA and setB:", difference);

// Next MAP

// A map is a collection of key-value pairs where keys are unique.

// ways to define or create a map
// 1. Using the Map constructor with an array of key-value pairs
// 2. Using the Map constructor without any arguments and adding key-value pairs individually
const anotherMap = new Map();
anotherMap.set("key1", "value1");
anotherMap.set("key2", "value2");
console.log("another map:", anotherMap);

// directly creating a map with an array of key-value pairs
const myMap = new Map([
  ["key1", "value1"],
  ["key2", "value2"],
  ["key3", "value3"],
]);
console.log("my map:", myMap);

// operations like set delete get has keys values and clear
// 1. set: adds or updates a key-value pair
myMap.set("key4", "value4");
console.log("after setting key4:", myMap);

// 2. delete: removes a key-value pair by key
myMap.delete("key2");
console.log("after deleting key2:", myMap);

// 3. get: retrieves the value associated with a key
console.log("value of key1:", myMap.get("key1"));

// 4. has: checks if a key exists in the map
console.log("my map has key3:", myMap.has("key3"));
console.log("my map has key2:", myMap.has("key2"));

// 5. keys: retrieves an iterator of all keys in the map
for (const key of myMap.keys()) {
  console.log("key:", key);
}

// 6. values: retrieves an iterator of all values in the map
for (const value of myMap.values()) {
  console.log("value:", value);
}

// 7. clear: removes all key-value pairs from the map
myMap.clear();
console.log("after clearing my map:", myMap);

// convert either set or map to array
const setToArray = Array.from(setA);
console.log("set to array:", setToArray);

const mapToArray = Array.from(myMap);
console.log("map to array:", mapToArray);


