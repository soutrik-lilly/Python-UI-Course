// basic Logging in JavaScript
import chalk from "chalk";
import promptSync from "prompt-sync";

console.log(chalk.green("Hello, World!"));
console.warn(chalk.yellow("This is a warning!"));
console.error(chalk.red("This is an error!"));

const v = 64
console.log(chalk.blue(`The value of v is: ${v}`));

// const prompt = promptSync() means we are creating a prompt function that can be used to get user input from the console.
const prompt = promptSync();
const name = prompt("What is your name?: ");
console.log(chalk.green(`Hello, ${name}!`));
