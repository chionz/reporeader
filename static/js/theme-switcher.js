const toggle = document.getElementById('themeToggle');
const icon = document.getElementById('themeIcon');
const label = document.getElementById('themeLabel');

function setTheme(theme) {
    if (theme === 'light') {
        document.body.classList.add('light');
        icon.textContent = '☀️';
        label.textContent = 'Light Mode';
    } else {
        document.body.classList.remove('light');
        icon.textContent = '☀️';
        label.textContent = 'Dark Mode';
    }
    localStorage.setItem('theme', theme);
}

toggle.addEventListener('click', () => {
    const isLight = document.body.classList.contains('light');
    setTheme(isLight ? 'dark' : 'light');
});

// Load saved theme (dark default)
const savedTheme = localStorage.getItem('theme') || 'dark';
setTheme(savedTheme);

