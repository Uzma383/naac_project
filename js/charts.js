new Chart(document.getElementById('naacChart'), {
  type: 'doughnut',
  data: {
    labels: ['Completed', 'Pending'],
    datasets: [{
      data: [75, 25],
      backgroundColor: ['#2563eb', '#e5e7eb']
    }]
  }
});

new Chart(document.getElementById('nbaChart'), {
  type: 'doughnut',
  data: {
    labels: ['Completed', 'Pending'],
    datasets: [{
      data: [60, 40],
      backgroundColor: ['#16a34a', '#e5e7eb']
    }]
  }
});
