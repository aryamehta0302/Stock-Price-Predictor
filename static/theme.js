// Dark / Light Mode Toggle Script
const toggle = document.getElementById('theme-toggle');
const html = document.documentElement;

// On load, if theme is dark, check the switch
if (localStorage.getItem('theme') === 'dark') {
  html.classList.add('dark-mode');
  if (toggle) toggle.checked = true;
}

// Listen to change
if (toggle) {
  toggle.addEventListener('change', () => {
    if (toggle.checked) {
      html.classList.add('dark-mode');
      localStorage.setItem('theme', 'dark');
    } else {
      html.classList.remove('dark-mode');
      localStorage.setItem('theme', 'light');
    }
  });
}
