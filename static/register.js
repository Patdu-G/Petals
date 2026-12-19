<script>
function showForm(form) {
  document.getElementById('login-form').style.display = form === 'login' ? 'block' : 'none';
  document.getElementById('signup-form').style.display = form === 'signup' ? 'block' : 'none';
  document.querySelector('.tab-btn.active').classList.remove('active');
  document.querySelector('.tab-btn.'+form).classList.add('active');
}
</script>
