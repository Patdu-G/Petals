const searchInput = document.querySelector('input[type="search"]'); 
const fragranceItems = document.querySelectorAll('.col-4');

searchInput.addEventListener('input', () => {
  const filter = searchInput.value.toLowerCase();

  fragranceItems.forEach(item => {
    const title = item.querySelector('h4').textContent.toLowerCase();
    if (title.includes(filter)) {
      item.style.display = '';  // show
    } else {
      item.style.display = 'none';  // hide
    }
  });
});


