document.addEventListener('DOMContentLoaded', function() {
  const callUsBtn = document.getElementById('callUsBtn');
  const callAudio = document.getElementById('callAudio');

  if (callUsBtn && callAudio) {
    callUsBtn.addEventListener('click', function(event) {
      event.preventDefault();
      callAudio.play();
    });
  }
});