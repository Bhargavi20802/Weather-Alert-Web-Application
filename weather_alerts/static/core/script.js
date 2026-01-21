// 🌗 Dark Mode Toggle with Persistence
function toggleDarkMode() {
  const body = document.getElementById("body");
  const isDark = body.classList.toggle("bg-dark");
  body.classList.toggle("text-white");

  // Save preference
  localStorage.setItem("darkMode", isDark ? "enabled" : "disabled");
}

// Apply saved dark mode on load
document.addEventListener("DOMContentLoaded", () => {
  const body = document.getElementById("body");
  if (localStorage.getItem("darkMode") === "enabled") {
    body.classList.add("bg-dark", "text-white");
  }

  // 🔁 Auto-refresh alerts page every 5 minutes
  if (window.location.pathname.includes("/alerts")) {
    setInterval(() => location.reload(), 300000);
  }

  // 📈 Render forecast chart if present
  if (document.getElementById("tempChart")) {
    renderForecastChart();
  }
});

// 📍 Auto-location weather fetch (for home page)
function getLocation() {
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(function(position) {
      const lat = position.coords.latitude;
      const lon = position.coords.longitude;
      window.location.href = `/?lat=${lat}&lon=${lon}`;
    });
  } else {
    alert("Geolocation is not supported by this browser.");
  }
}


    fetch(`https://api.openweathermap.org/data/2.5/weather?lat=${lat}&lon=${lon}&appid=YOUR_API_KEY&units=metric`)
      .then(res => res.json())
      .then(data => {
        document.getElementById("weather-result").innerHTML = `
          <div class="card shadow mt-4 mx-auto" style="max-width: 400px;">
            <div class="card-body">
              <h3>${data.name}</h3>
              <img src="https://openweathermap.org/img/wn/${data.weather[0].icon}@2x.png" class="img-fluid">
              <p><strong>${data.weather[0].main}</strong></p>
              <p>🌡️ Temperature: ${data.main.temp}°C</p>
              <p>💧 Humidity: ${data.main.humidity}%</p>
            </div>
          </div>
        `;
      })
      .catch(() => alert("Unable to fetch weather data."));
  

  function error() {
    alert("Unable to retrieve your location.");
  }


// 📈 Forecast Chart Renderer
function renderForecastChart() {
  const forecastData = JSON.parse(document.getElementById("forecast-data").textContent);
  const labels = [];
  const maxTemps = [];
  const minTemps = [];

  forecastData.forEach((day, index) => {
    labels.push(`Day ${index + 1}`);
    maxTemps.push(day.temp.max);
    minTemps.push(day.temp.min);
  });

  const ctx = document.getElementById("tempChart").getContext("2d");
  new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels,
      datasets: [
        {
          label: 'Max Temp (°C)',
          data: maxTemps,
          borderColor: 'rgba(255, 99, 132, 1)',
          backgroundColor: 'rgba(255, 99, 132, 0.2)',
          fill: false,
        },
        {
          label: 'Min Temp (°C)',
          data: minTemps,
          borderColor: 'rgba(54, 162, 235, 1)',
          backgroundColor: 'rgba(54, 162, 235, 0.2)',
          fill: false,
        }
      ]
    },
    options: {
      responsive: true,
      plugins: {
        legend: { position: 'top' },
        title: { display: true, text: 'Temperature Trend' }
      }
    }
  });
}

// 📊 Dashboard Chart Renderer
document.addEventListener("DOMContentLoaded", () => {
  const chartEl = document.getElementById("dashboardChart");
  const logData = JSON.parse(document.getElementById("log-data").textContent);

  const labels = logData.map(log => log.city + " (" + log.timestamp.slice(11, 16) + ")");
  const temps = logData.map(log => log.temperature);
  const alerts = logData.map(log => log.alert_sent ? 1 : 0);

  new Chart(chartEl.getContext("2d"), {
    type: 'line',
    data: {
      labels: labels,
      datasets: [
        {
          label: 'Temperature (°C)',
          data: temps,
          borderColor: 'rgba(255, 165, 0, 1)',
          backgroundColor: 'rgba(255, 165, 0, 0.2)',
          fill: false,
          tension: 0.3
        },
        {
          label: 'Alerts',
          data: alerts,
          borderColor: 'rgba(220, 53, 69, 1)',
          backgroundColor: 'rgba(220, 53, 69, 0.2)',
          fill: true,
          type: 'bar'
        }
      ]
    },
    options: {
      responsive: true,
      plugins: {
        legend: { position: 'top' },
        title: { display: true, text: 'Temperature & Alerts Over Time' }
      },
      scales: {
        y: { beginAtZero: true }
      }
    }
  });
});

// 🎉 Easter Egg: Show a toast when user visits About page
document.addEventListener("DOMContentLoaded", () => {
  if (window.location.pathname.includes("/about")) {
    const toast = document.createElement("div");
    toast.className = "toast align-items-center text-bg-primary border-0 position-fixed bottom-0 end-0 m-4 show";
    toast.setAttribute("role", "alert");
    toast.innerHTML = `
      <div class="d-flex">
        <div class="toast-body">
          Thanks for checking out the About page! 🚀
        </div>
        <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
      </div>
    `;
    document.body.appendChild(toast);
    setTimeout(() => toast.remove(), 5000);
  }
});