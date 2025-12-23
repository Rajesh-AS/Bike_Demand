const temp = document.getElementById("temp");
const atemp = document.getElementById("atemp");

temp.oninput = () => {
  document.getElementById("tempValue").innerText = temp.value;
};

atemp.oninput = () => {
  document.getElementById("atempValue").innerText = atemp.value;
};

function predict() {
  // Mock prediction (replace with API call later)
  const prediction = Math.floor(500 + Math.random() * 1500);
  document.getElementById("result").innerText =
    `Predicted Bike Demand: ${prediction}`;
}
