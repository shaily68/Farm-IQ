// main.js — polls server for latest sensor reading and updates a chart
const latestEl = document.getElementById('latest');
const ctx = document.getElementById('moistureChart').getContext('2d');
let labels = [];
let data = [];

const chart = new Chart(ctx, {
  type: 'line',
  data: {
    labels: labels,
    datasets: [{
      label: 'Soil moisture',
      data: data,
      fill: false,
      tension: 0.1
    }]
  },
  options: { responsive: true }
});

async function fetchLatest(){
  try{
    const res = await fetch('/sensor/latest');
    if(res.status===200){
      const json = await res.json();
      latestEl.innerHTML = `Time: ${json.ts} | Moisture: ${json.moisture} | Temp: ${json.temperature} | Humidity: ${json.humidity} | pH: ${json.ph}`;
      // update chart
      labels.push(new Date(json.ts).toLocaleTimeString());
      data.push(json.moisture);
      if(labels.length>20){ labels.shift(); data.shift(); }
      chart.update();
    }
  }catch(e){ console.log('err', e); }
}

setInterval(fetchLatest, 2000);
fetchLatest();