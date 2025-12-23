document.getElementById("predictionForm").addEventListener("submit", function (e) {
    e.preventDefault();

    // Dummy output (since GitHub Pages can't run ML)
    document.getElementById("result").innerHTML =
        "🔮 Predicted Bike Demand: <span style='color:green'>850</span>";
});
