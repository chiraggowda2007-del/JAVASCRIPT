# JavaScript Variables – Quick Revision

Variables are containers used to store data in JavaScript.

## 1. Declaring Variables

JavaScript has 3 keywords to declare variables:

| Keyword | Reassign | Redeclare | Scope |
|---|---|---|---|
| `var` | Yes | Yes | Function |
| `let` | Yes | No | Block |
| `const` | No | No | Block |

```javascript
var age = 19;
let marks = 90;
const name = "Chirag";

age = 20;       // Allowed
marks = 95;     // Allowed
// name = "Sam"; // Error
```

**Best Practice:**
- Use `const` by default.
- Use `let` when the value needs to change.
- Avoid `var` in modern JavaScript.

## 2. Difference Between let and const

```javascript
let score = 80;
score = 90; // Allowed

const pi = 3.14;
// pi = 3.15; // Error
```

**Important:** `const` prevents reassignment, but objects and arrays declared with `const` can still be modified.

```javascript
const numbers = [1, 2, 3];
numbers.push(4); // Allowed
```

## 3. Naming Rules

- Variable names can contain letters, numbers, `_` and `$`.
- Cannot start with a number.
- Names are case-sensitive (`age` and `Age` are different).
- Cannot use reserved keywords like `if`, `let`, `class`.
- Use meaningful names and camelCase.

Example: `totalMarks`, `studentName`.

## 4. Scope

Scope determines where a variable can be accessed.

**Block Scope:** `let` and `const` are accessible only inside their `{ }` block.

**Function Scope:** `var` is accessible throughout the function in which it is declared.

```javascript
{
    let a = 10;
    const b = 20;
    var c = 30;
}

// a and b cannot be accessed here.
// c can be accessed here.
```

## 5. Hoisting

Hoisting means JavaScript processes variable declarations before executing the code.

- `var` is initialized with `undefined`.
- `let` and `const` cannot be accessed before declaration.

```javascript
console.log(a); // undefined
var a = 10;

// console.log(b); // ReferenceError
let b = 20;
```

## Quick Revision

- `var` → Function scope, can redeclare and reassign.
- `let` → Block scope, can reassign but cannot redeclare in the same scope.
- `const` → Block scope, cannot reassign or redeclare.
- Prefer `const` unless reassignment is required.
- `const` objects and arrays can still be modified.








# JavaScript – String Concatenation

## 1. What is String Concatenation?

String concatenation means **joining two or more strings together**.

In JavaScript, we use the `+` operator to concatenate strings.

```javascript
let firstName = "Chirag";
let lastName = "Gowda";

let fullName = firstName + " " + lastName;

console.log(fullName);
```

**Output:**
```text
Chirag Gowda
```

## 2. Concatenating Strings and Numbers

JavaScript automatically converts numbers into strings when using `+` with a string.

```javascript
let age = 19;

console.log("My age is " + age);
```

**Output:**
```text
My age is 19
```

## 3. Using Template Literals (Recommended)

Template literals use backticks (`` ` ``) instead of quotation marks.

Use `${}` to insert variables inside a string.

```javascript
let name = "Chirag";
let age = 19;

console.log(`My name is ${name} and I am ${age} years old.`);
```

**Output:**
```text
My name is Chirag and I am 19 years old.
```

## 4. Difference Between `+` and `,`

```javascript
let a = 10;
let b = 20;

console.log("Sum = " + (a + b)); // String concatenation
console.log("Sum =", a + b);     // Separate arguments
```

**Output:**
```text
Sum = 30
Sum = 30
```

Important:

```javascript
console.log("10" + 20); // 1020
console.log(10 + 20);   // 30
```

When a string is involved, `+` performs string concatenation.

## Quick Revision

- `+` → Joins strings.
- `,` → Separates arguments in `console.log()`.
- `${}` → Inserts variables into template literals.
- Backticks (`` ` ``) → Used for template literals.
- JavaScript automatically converts numbers to strings during string concatenation.





# JavaScript – String Length & Character Retrieval

## 1. String Length – `.length`

Used to find the total number of characters in a string.

```javascript
let str = "Chirag";

console.log(str.length);
```

**Output:** `6`

**Note:** Spaces are also counted.

```javascript
let str = "Hello World";
console.log(str.length); // 11
```

## 2. Retrieve a Character – Indexing

Use the index number to access an individual character.

**Important:** Indexing starts from `0`.

```javascript
let str = "Chirag";

console.log(str[0]); // C
console.log(str[1]); // h
console.log(str[2]); // i
console.log(str[5]); // g
```

| Character | C | h | i | r | a | g |
|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 



# JavaScript – String Slicing & Extracting

## 1. `slice()` – Extract Part of a String

Used to extract a portion of a string.

**Syntax:**
```javascript
string.slice(start, end)
```

- `start` → Starting index (included).
- `end` → Ending index (excluded).

```javascript
let str = "JavaScript";

console.log(str.slice(0, 4));
```

**Output:** `Java`

## 2. Understanding String Indexing

For `"JavaScript"`:

| Character | J | a | v | a | S | c | r | i | p | t |
|---|---|---|---|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

## 3. Different Ways to Use `slice()`

### A. Extract from an index to the end

```javascript
let str = "JavaScript";

console.log(str.slice(4));
```
**Output:** `Script`

### B. Extract using negative indexing

```javascript
let str = "JavaScript";

console.log(str.slice(-6));
```
**Output:** `Script`

### C. Extract using negative start and end

```javascript
let str = "JavaScript";

console.log(str.slice(-6, -3));
```
**Output:** `Scr`

## 4. `substring()` – Similar to slice()

```javascript
let str = "JavaScript";

console.log(str.substring(0, 4));
```

**Output:** `Java`

| `slice()` | `substring()` |
|---|---|
| Supports negative indexes | Negative indexes become 0 |
| Does not swap start and end | Swaps start and end if start is greater |
| Commonly preferred | Also useful |

## 5. `substr()` – Older Method

```javascript
let str = "JavaScript";

console.log(str.substr(4, 6));
```

**Output:** `Script`

- First argument → Starting index.
- Second argument → Number of characters.

**Note:** `substr()` is deprecated. Prefer `slice()`.

## Quick Revision

| Method | Example | Output |
|---|---|---|
| `slice(0,4)` | `"JavaScript"` | `Java` |
| `slice(4)` | `"JavaScript"` | `Script` |
| `slice(-6)` | `"JavaScript"` | `Script` |
| `slice(-6,-3)` | `"JavaScript"` | `Scr` |
| `substring(0,4)` | `"JavaScript"` | `Java` |

**Remember

# JavaScript – Changing String Case

JavaScript provides two main methods to change the case of a string.

## 1. `toUpperCase()`

Converts all characters into uppercase (capital letters).

```javascript
let str = "javascript";

console.log(str.toUpperCase());
```

**Output:** `JAVASCRIPT`

## 2. `toLowerCase()`

Converts all characters into lowercase (small letters).

```javascript
let str = "JAVASCRIPT";

console.log(str.toLowerCase());
```

**Output:** `javascript`

## 3. Using Both Methods

```javascript
let str = "JavaScript";

console.log(str.toUpperCase()); // JAVASCRIPT
console.log(str.toLowerCase()); // javascript
```

## 4. Practical Example – Case-Insensitive Comparison

Convert both strings to lowercase before comparing them.

```javascript
let a = "CHIRAG";
let b = "chirag";

console.log(a.toLowerCase() === b.toLowerCase());
```

**Output:** `true`

## 5. Important Points

- `toUpperCase()` → Converts to capital letters.
- `toLowerCase()` → Converts to small letters.
- Both methods return a new string.
- Original string remains unchanged.
- JavaScript strings are immutable (cannot be modified directly).
- JavaScript is case-sensitive: `"Hello"` and `"hello"` are different strings.

## Quick Revision

| Method | Purpose |
|---|---|
| `toUpperCase()` | Convert to uppercase |
| `toLowerCase()` | Convert to lowercase |


# JavaScript – String Casing

String casing refers to changing the capitalization style of words or sentences.

## 1. Types of String Casing

| Casing | Example |
|---|---|
| lowercase | `hello world` |
| UPPERCASE | `HELLO WORLD` |
| camelCase | `helloWorld` |
| PascalCase | `HelloWorld` |
| snake_case | `hello_world` |
| kebab-case | `hello-world` |

## 2. Uppercase – `toUpperCase()`

Converts all characters into capital letters.

```javascript
let str = "hello world";

console.log(str.toUpperCase());
```
**Output:** `HELLO WORLD`

## 3. Lowercase – `toLowerCase()`

Converts all characters into small letters.

```javascript
let str = "HELLO WORLD";

console.log(str.toLowerCase());
```
**Output:** `hello world`

## 4. camelCase

- First word starts with a lowercase letter.
- Every following word starts with an uppercase letter.
- No spaces between words.

```javascript
let studentName = "Chirag";
let totalMarks = 90;
```

## 5. PascalCase

- Every word starts with an uppercase letter.
- No spaces between words.

```javascript
let StudentName = "Chirag";
let TotalMarks = 90;
```

## 6. snake_case

- All words are lowercase.
- Words are separated by underscores (`_`).

```javascript
let student_name = "Chirag";
let total_marks = 90;
```

## 7. kebab-case

- All words are lowercase.
- Words are separated by hyphens (`-`).

```text
student-name
total-marks
```

**Note:** Kebab-case cannot be used directly as a normal JavaScript variable name. It is commonly used in CSS class names.

## Quick Revision

| Style | Example | Common Usage |
|---|---|---|
| lowercase | `hello` | Normal text |
| UPPERCASE | `HELLO` | Constants / emphasis |
| camelCase | `studentName` | JS variables and functions |
| PascalCase | `StudentName` | Classes / React components |
| snake_case | `student_name` | Other language conventions |
| kebab-case | `student-name` | CSS classes |

**Remember:**
- JavaScript provides `toUpperCase()` and `toLowerCase()`.
- JavaScript variables commonly use camelCase.
- Classes and React components commonly use PascalCase.


# JavaScript – Basic Arithmetic & Modulo Operator

## 1. Arithmetic Operators

| Operator | Meaning | Example | Output |
|---|---|---|---|
| `+` | Addition | `10 + 5` | 15 |
| `-` | Subtraction | `10 - 5` | 5 |
| `*` | Multiplication | `10 * 5` | 50 |
| `/` | Division | `10 / 5` | 2 |
| `%` | Modulo (remainder) | `10 % 3` | 1 |
| `**` | Power | `2 ** 3` | 8 |

## 2. Modulo Operator (`%`)

Returns the remainder after division.

```javascript
console.log(10 % 3); // 1
console.log(10 % 2); // 0
console.log(15 % 4); // 3
```

**Uses:**
- Even number: `n % 2 == 0`
- Odd number: `n % 2 != 0`
- Divisibility: `n % 5 == 0`

## 3. Increment & Decrement

```javascript
let a = 5;

a++; // Increases by 1
a--; // Decreases by 1
```

- `a++` → Post-increment (use value first, then increase).
- `++a` → Pre-increment (increase first, then use value).

## 4. Exponentiation (`**`)

Used to calculate powers.

```javascript
console.log(2 ** 3); // 8
console.log(5 ** 2); // 25
```

## Quick Revision

- `%` → Returns remainder.
- `**` → Calculates power.
- `++` → Increases by 1.
- `--` → Decreases by 1.
- `/` → Performs division.


# JavaScript – Functions

A **function** is a block of code designed to perform a particular task. It can be reused whenever needed.

## 1. Function Declaration

Used to create a function.

```javascript
function greet() {
    console.log("Hello World");
}

greet(); // Function call
```

## 2. Functions with Parameters

Parameters are variables passed into a function.

```javascript
function add(a, b) {
    console.log(a + b);
}

add(10, 20);
```

**Output:** `30`

- `a`, `b` → Parameters
- `10`, `20` → Arguments

## 3. Return Statement

`return` sends a value back from the function.

```javascript
function add(a, b) {
    return a + b;
}

let result = add(10, 20);
console.log(result);
```

**Output:** `30`

**Difference:**
- `console.log()` → Displays output.
- `return` → Sends a value back to the caller.

## 4. Function Expression

A function stored inside a variable.

```javascript
const add = function(a, b) {
    return a + b;
};

console.log(add(10, 20));
```

## 5. Arrow Functions

A shorter way to write functions in JavaScript.

```javascript
const add = (a, b) => {
    return a + b;
};

console.log(add(10, 20));
```

**Shorter syntax:**

```javascript
const add = (a, b) => a + b;

console.log(add(10, 20));
```

## Quick Revision

| Concept | Meaning |
|---|---|
| `function` | Declares a function |
| Parameters | Inputs defined in function |
| Arguments | Actual values passed |
| `return` | Sends value back |
| Function call | Executes a function |
| `=>` | Arrow function syntax |

**Remember:**
- Functions help reuse code.
- A function runs when called.
- `return` gives back a value.
- `console.log()` only displays a value.

# JavaScript Control Statements, Comparators & Equality

## 1. Comparison Operators (Comparators)

Comparators evaluate two values and return a boolean (`true` or `false`).

| Operator | Meaning | Example | Result |
| :--- | :--- | :--- | :--- |
| `>` | Greater than | `10 > 5` | `true` |
| `<` | Less than | `10 < 5` | `false` |
| `>=` | Greater than or equal to | `10 >= 10` | `true` |
| `<=` | Less than or equal to | `5 <= 10` | `true` |

---

## 2. Equality Operators: `==` vs `===`

### Strict Equality (`===`) and Strict Inequality (`!==`)
* **Recommended default.**
* Checks **both value and data type** without type coercion.

```javascript
5 === 5;      // true
5 === "5";    // false (number vs string)
5 !== "5";    // true

```markdown
# JavaScript Control Statements, Comparators & Equality

## 1. Comparison Operators (Comparators)

Comparators evaluate two values and return a boolean (`true` or `false`).

| Operator | Meaning | Example | Result |
| :--- | :--- | :--- | :--- |
| `>` | Greater than | `10 > 5` | `true` |
| `<` | Less than | `10 < 5` | `false` |
| `>=` | Greater than or equal to | `10 >= 10` | `true` |
| `<=` | Less than or equal to | `5 <= 10` | `true` |

---

## 2. Equality Operators: `==` vs `===`

### Strict Equality (`===`) and Strict Inequality (`!==`)
* **Recommended default.**
* Checks **both value and data type** without type coercion.

```javascript
5 === 5;      // true
5 === "5";    // false (number vs string)
5 !== "5";    // true
```

### Loose Equality (`==`) and Loose Inequality (`!=`)
* Converts operands to a common type before comparing (**type coercion**), which can cause surprising bugs.

```javascript
5 == "5";          // true ("5" is coerced to 5)
0 == false;        // true
null == undefined; // true
```

> **Rule of thumb:** Always prefer `===` and `!==` unless you have a specific reason to allow type coercion.

---

## 3. Logical Operators (Combining Conditions)

* `&&` (Logical AND): `true` only if **all** conditions are `true` (short-circuits on first falsy value).
* `||` (Logical OR): `true` if **at least one** condition is `true` (short-circuits on first truthy value).
* `!` (Logical NOT): Flips a boolean (`!true` -> `false`).

```javascript
let age = 20;
let hasId = true;

if (age >= 18 && hasId) {
    console.log("Entry allowed");
}
```

---

## 4. Truthy and Falsy Values

In conditional checks, JavaScript coerces values to booleans.

### Falsy Values (Only 8 in JavaScript)
1. `false`
2. `0`
3. `-0`
4. `0n` (`BigInt` zero)
5. `""` (empty string)
6. `null`
7. `undefined`
8. `NaN`

Everything else—including `"0"`, `"false"`, `[]` (empty array), and `{}` (empty object)—is **truthy**.

---

## 5. Control Statements: `if`, `else if`, `else`

```javascript
let score = 84;

if (score >= 90) {
    console.log("Grade A");
} else if (score >= 75) {
    console.log("Grade B");
} else if (score >= 60) {
    console.log("Grade C");
} else {
    console.log("Needs improvement");
}
```

### Ternary Operator (Compact `if / else`)
Best for simple value assignments:

```javascript
let status = score >= 60 ? "Pass" : "Fail";
```

---

## 6. Quick Trace Examples & Pitfalls

1. **Chained comparisons don't work like math:**
   ```javascript
   // Wrong: (10 > 5) evaluates to true, then true > 2 -> 1 > 2 -> false
   console.log(10 > 5 > 2); // false

   // Right:
   console.log(10 > 5 && 5 > 2); // true
   ```

2. **Assignment (`=`) inside `if`:**
   ```javascript
   let x = 0;
   if ((x = 5)) { // assigns 5 (truthy) instead of comparing
       console.log(x); // 5
   }
   ```

3. **Comparing `NaN`:**
   ```javascript
   NaN === NaN; // false — use Number.isNaN(value) instead
   ```

```