const menuBtn = document.getElementById('menu-btn');
const navLinks = document.getElementById('navlink');

menuBtn.addEventListener('click', () => {
    // This adds 'show' if it's missing, and removes it if it's there
    navLinks.classList.toggle('show');
    
    // Change the icon from 'menu' to 'close' when open
    if (navLinks.classList.contains('show')) {
        menuBtn.innerText = 'close';
    } else {
        menuBtn.innerText = 'menu';
    }
});