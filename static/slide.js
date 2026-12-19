
function toggleSlide(imageId) {
  const img = document.getElementById(imageId);
  if (img.classList.contains('slide-out')) {
    img.classList.remove('slide-out');
    img.classList.add('slide-in');
  } else {
    img.classList.remove('slide-in');
    img.classList.add('slide-out');
  }
}
