document.getElementById("price").innerHTML =
"Current Price: $" + data.latest_price;

document.getElementById("change").innerHTML =
"Change: " + data.change + " (" + data.percent_change + "%)";

document.getElementById("high").innerHTML =
"High: $" + data.high;

document.getElementById("low").innerHTML =
"Low: $" + data.low;

document.getElementById("volume").innerHTML =
"Volume: " + data.volume.toLocaleString();