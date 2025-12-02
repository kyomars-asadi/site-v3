/* login.js — isolated, no globals. Put in static/mainapp/login.js */
(function () {
  'use strict';

  // root element for this widget
  const root = document.getElementById('cm-login-root');
  if (!root) return; // nothing to do (safety)

  // scoped selectors
  const sel = id => root.querySelector(id);

  // elements
  const loginForm = sel('#cm-login-form');
  const registerForm = sel('#cm-register-form');
  const toggleBtn = sel('#cm-toggle-form');
  const toggleText = sel('#cm-toggle-text');
  const titleEl = sel('#cm-login-title');

  // state
  let isLogin = true;

  // toggle function (keeps aria attributes)
  function setMode(login) {
    isLogin = !!login;
    if (isLogin) {
      loginForm.classList.remove('cm-hidden');
      registerForm.classList.add('cm-hidden');
      toggleBtn.setAttribute('aria-expanded', 'true');
      toggleText.textContent = 'حساب کاربری ندارید؟ ثبت نام کنید';
      titleEl.textContent = 'ورود';
    } else {
      loginForm.classList.add('cm-hidden');
      registerForm.classList.remove('cm-hidden');
      toggleBtn.setAttribute('aria-expanded', 'false');
      toggleText.textContent = 'قبلاً ثبت‌نام کرده‌اید؟ وارد شوید';
      titleEl.textContent = 'ثبت نام';
    }
  }

  // initial mode (login)
  setMode(true);

  // bind toggle
  toggleBtn.addEventListener('click', function (e) {
    e.preventDefault();
    setMode(!isLogin);
  });

  // graceful form submit handlers
  if (loginForm) {
    loginForm.addEventListener('submit', function (e) {
      // default: prevent to avoid navigation during client dev
      // remove e.preventDefault() to let form submit to server
      e.preventDefault();

      // simple client-side validation example
      const email = loginForm.querySelector('input[name="email"]');
      const pass = loginForm.querySelector('input[name="password"]');

      if (!email.value || !pass.value) {
        alert('لطفاً ایمیل و رمز عبور را وارد کنید.');
        return;
      }

      // here you can do fetch/AJAX to server endpoint if you want:
      // fetch(loginForm.action, { method: 'POST', body: new FormData(loginForm) })...
      // For now we show a success placeholder:
      // REMOVE the below when you integrate server-side processing
      alert('درخواست ورود ارسال شد (این نمونهٔ frontend است).');
    });
  }

  if (registerForm) {
    registerForm.addEventListener('submit', function (e) {
      e.preventDefault();

      const name = registerForm.querySelector('input[name="name"]');
      const email = registerForm.querySelector('input[name="email"]');
      const p1 = registerForm.querySelector('input[name="password1"]');
      const p2 = registerForm.querySelector('input[name="password2"]');

      if (!name.value || !email.value || !p1.value || !p2.value) {
        alert('لطفاً همهٔ فیلدها را پر کنید.');
        return;
      }
      if (p1.value !== p2.value) {
        alert('رمز عبور و تکرارش برابر نیستند.');
        return;
      }

      // placeholder demo:
      alert('درخواست ثبت‌نام ارسال شد (frontend demo).');

      // When integrating: send fetch(...) with CSRF token header (Django)
      // Example (when ready):
      // const csrftoken = document.querySelector('[name=csrfmiddlewaretoken]').value;
      // fetch(registerForm.action, { method:'POST', headers:{'X-CSRFToken': csrftoken}, body: new FormData(registerForm) })
    });
  }

  // optional: keyboard accessibility toggle (press t to toggle) — uncomment if desired
  // document.addEventListener('keydown', e => { if (e.key === 't') setMode(!isLogin); });

})();
