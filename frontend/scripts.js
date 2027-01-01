function getValue(id) {
  return document.getElementById(id).value;
}

function toPercent(probability) {
  return (probability * 100).toFixed(1) + "%";
}

document.getElementById("form").onsubmit = async function (event) {
  event.preventDefault();

  const customer = {
    CreditScore: getValue("CreditScore"),
    Geography: getValue("Geography"),
    Gender: getValue("Gender"),
    Age: getValue("Age"),
    Tenure: getValue("Tenure"),
    Balance: getValue("Balance"),
    NumOfProducts: getValue("NumOfProducts"),
    HasCrCard: Number(getValue("HasCrCard")),
    IsActiveMember: Number(getValue("IsActiveMember")),
    EstimatedSalary: getValue("EstimatedSalary")
  };

  document.getElementById("result").textContent = "";

  const response = await fetch("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(customer)
  });
  const result = document.getElementById("result");
  if (!response.ok) {
    result.textContent = "Error: check the terminal";
    return;
  }

  const data = await response.json();
  result.textContent = data.prediction + " (churn probability: " + toPercent(data.probability) + ")";
  result.className = data.prediction === "Exited" ? "exited" : "stayed";
};

document.getElementById("loadButton").onclick = async function () {
  const message = document.getElementById("message");
  const rows = document.getElementById("rows");
  message.textContent = "";
  rows.textContent = "";

  const response = await fetch("/predict_new");
  if (!response.ok) {
    message.textContent = "Error: check the terminal";
    return;
  }

  const data = await response.json();

  if (data.message) {
    message.textContent = data.message;
    return;
  }

  for (const c of data) {
    const row = rows.insertRow();
    row.insertCell().textContent = c.CustomerId;
    row.insertCell().textContent = c.Surname;
    const prediction = row.insertCell();
    prediction.textContent = c.Prediction;
    prediction.className = c.Prediction === "Exited" ? "exited" : "stayed";
    row.insertCell().textContent = toPercent(c.Probability);
  }
};
