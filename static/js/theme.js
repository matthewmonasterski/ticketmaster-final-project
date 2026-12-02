// 1. Apply the saved theme right away.
// This file loads in the <head>, so the page never flashes the wrong color.
let savedTheme = localStorage.getItem('theme');
if (savedTheme === null) {
    savedTheme = 'light';   // first visit: start in light mode
}
document.documentElement.setAttribute('data-bs-theme', savedTheme);

// 2. Once the page has loaded, connect the switch.
document.addEventListener('DOMContentLoaded', function () {
    const toggle = document.querySelector('#darkModeSwitch');

    // Show the switch as ON if dark mode is active
    toggle.checked = (savedTheme === 'dark');

    // When the switch is clicked, change the theme and remember it
    toggle.addEventListener('change', function () {
        let newTheme = 'light';
        if (toggle.checked) {
            newTheme = 'dark';
        }
        document.documentElement.setAttribute('data-bs-theme', newTheme);
        localStorage.setItem('theme', newTheme);
    });
});