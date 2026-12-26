// Document Object Model:
// The DOM represents the structure of an HTML document as a tree of objects.
// It allows JavaScript to access and manipulate the content, structure, and style of web pages.

// select elements from the DOM using methods like:
// document.getElementById('id')
// document.getElementsByClassName('class')
// document.getElementsByTagName('tag')
// document.querySelector('selector')
// document.querySelectorAll('selector')

// manipulate elements using properties and methods like:
// element.textContent
// element.innerHTML
// element.style.property = 'value'
// element.setAttribute('attribute', 'value')

// add event listeners to elements using:
// element.addEventListener('event', function)
// element.removeEventListener('event', function)
// element.dispatchEvent(new Event('event'))
// element.onclick = function() { ... }

// ---------------------------------------------------------------------------
// Runnable examples. Open index.html in a browser and watch the console.
// ---------------------------------------------------------------------------

// 1. Selecting elements: Selecting elements from the DOM using various methods and storing them in variables for later use.
const intro = document.getElementById("intro");
const firstNote = document.querySelector(".note"); // first match only
const allNotes = document.querySelectorAll(".note"); // NodeList of all matches
console.log("By id:", intro.textContent);
console.log("First .note:", firstNote.textContent);
// allNotes contains all elements with the class "note"
allNotes.forEach((note, i) => console.log(`Note ${i + 1}:`, note.textContent));

// 2. Changing content and styles: Modifying the text content, inline styles, and classes of elements in response to user interactions.
const message = document.getElementById("message");
// 1. Changing text content and inline styles
document.getElementById("change-text").addEventListener("click", () => {
  message.textContent = "Text changed with textContent!";
  message.style.color = "green"; // inline style
  console.log("Text changed and color set to green");
});
// 2. Toggling highlight class to change styles instead of inline styles
document.getElementById("toggle-highlight").addEventListener("click", () => {
  message.classList.toggle("highlight"); // prefer classes over inline styles
  console.log("Toggled highlight class");
});
// 3. Attributes: Reading and modifying element attributes like href for links.
document.getElementById("toggle-hidden").addEventListener("click", () => {
  document.getElementById("secret").classList.toggle("hidden");
  console.log("Toggled hidden class");
});
// Event listeners for user interactions like clicks and input changes and works with dynamically added elements as well.
// Arrow functions are commonly used as event listener callbacks for concise syntax for example: element.addEventListener('click', () => { ... });

// 3. Attributes
const link = document.getElementById("link");
document.getElementById("change-link").addEventListener("click", () => {
  link.setAttribute("href", "https://developer.mozilla.org");
  link.textContent = "MDN Web Docs";
  console.log("href is now:", link.getAttribute("href"));
});

// 4. Click events: a counter
const countEl = document.getElementById("count");
let count = 0;
document.getElementById("increment").addEventListener("click", () => {
  count++;
  countEl.textContent = count;
});
document.getElementById("reset").addEventListener("click", () => {
  count = 0;
  countEl.textContent = count;
});

// 5. Creating and removing elements, plus event delegation
const todoInput = document.getElementById("todo-input");
const todoList = document.getElementById("todo-list");

function addTodo() {
  const text = todoInput.value.trim();
  if (!text) return;

  const li = document.createElement("li");
  li.textContent = text;

  const removeBtn = document.createElement("button");
  removeBtn.textContent = "x";
  removeBtn.className = "remove";
  li.append(" ", removeBtn);

  todoList.appendChild(li);
  todoInput.value = "";
  todoInput.focus();
}
document.getElementById("add-todo").addEventListener("click", addTodo);

// One listener on the parent handles clicks for all current and future items
todoList.addEventListener("click", (event) => {
  if (event.target.matches("button.remove")) {
    event.target.parentElement.remove();
  } else if (event.target.matches("li")) {
    event.target.classList.toggle("done");
  }
});

// 6. Forms and input events
const nameInput = document.getElementById("name");
const preview = document.getElementById("preview");
const formResult = document.getElementById("form-result");

nameInput.addEventListener("input", () => {
  preview.textContent = nameInput.value; // fires on every keystroke
});

document.getElementById("signup").addEventListener("submit", (event) => {
  event.preventDefault(); // stop the page from reloading
  if (!nameInput.value.trim()) {
    formResult.textContent = "Please enter a name.";
    formResult.className = "error";
    return;
  }
  formResult.textContent = `Hello, ${nameInput.value.trim()}!`;
  formResult.className = "";
});

// 7. Keyboard and mouse events
const keyOutput = document.getElementById("key-output");
document.getElementById("key-input").addEventListener("keydown", (event) => {
  if (event.key === "Enter") {
    keyOutput.textContent = `You pressed Enter. Value: ${event.target.value}`;
  }
});

const hoverBox = document.getElementById("hover-box");
hoverBox.addEventListener("mouseover", () => {
  hoverBox.textContent = "Mouse is over me!";
});
hoverBox.addEventListener("mouseout", () => {
  hoverBox.textContent = "Hover over me";
});
