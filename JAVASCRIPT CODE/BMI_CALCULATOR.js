var weight = parseFloat(prompt("Enter your weight in kilograms:"));
var height = parseFloat(prompt("Enter your height in metres:"));

if (isNaN(weight) || isNaN(height) || weight <= 0 || height <= 0) {
    alert("Please enter valid positive numbers for weight and height.");
} else {
    var BMI = weight / (height * height);

    if (BMI > 25) {
        alert("Your BMI is " + BMI.toFixed(1) + ". Overweight");
    } else if (BMI < 19) {
        alert("Your BMI is " + BMI.toFixed(1) + ". Underweight");
    } else {
        alert("Your BMI is " + BMI.toFixed(1) + ". Perfect weight");
    }
}