
const callUsBtn = document.getElementById('callUsBtn');
const callUsModal = document.getElementById('callUsModal');
const closeBtn = document.querySelector('.modal .close');

callUsBtn.onclick = function(e) {
  e.preventDefault();  // Prevents anchor default behavior
  callUsModal.style.display = "block";
}
closeBtn.onclick = function() {
  callUsModal.style.display = "none";
}
window.onclick = function(event) {
  if (event.target == callUsModal) {
    callUsModal.style.display = "none";
  }
}

