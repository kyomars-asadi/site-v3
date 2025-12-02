

(() => {



  // =============== فعال‌سازی منوی اصلی ===============
document.addEventListener('DOMContentLoaded', function() {
  const menuLinks = document.querySelectorAll('.menu-bar a');
  menuLinks.forEach(link => {
    link.addEventListener('click', function() {
      menuLinks.forEach(l => l.classList.remove('active'));
      this.classList.add('active');
    });
  });
});

// =============== اسلایدر ===============
const slides = document.querySelectorAll(".slide");
const nextBtn = document.querySelector(".next");
const prevBtn = document.querySelector(".prev");
const dots = document.querySelectorAll(".dot");
let index = 0;
let autoPlayInterval;
const delay = 5000; // هر ۵ ثانیه

function showSlide(n) {
  // تصحیح محدوده ایندکس
  if (n >= slides.length) index = 0;
  if (n < 0) index = slides.length - 1;

  // پاک کردن حالت فعال
  slides.forEach(s => s.classList.remove("active", "fade-in"));
  dots.forEach(d => d.classList.remove("active"));

  // اعمال حالت فعال جدید
  slides[index].classList.add("active", "fade-in");
  dots[index].classList.add("active");
}

// کنترل دکمه بعد
nextBtn.addEventListener("click", () => {
  index++;
  showSlide(index);
  resetAutoPlay();
});

// کنترل دکمه قبل
prevBtn.addEventListener("click", () => {
  index--;
  showSlide(index);
  resetAutoPlay();
});

// کلیک روی دایره‌ها
dots.forEach(dot => {
  dot.addEventListener("click", e => {
    index = parseInt(e.target.dataset.index);
    showSlide(index);
    resetAutoPlay();
  });
});

// اجرای خودکار
function autoPlay() {
  autoPlayInterval = setInterval(() => {
    index++;
    showSlide(index);
  }, delay);
}

// ریست تایمر
function resetAutoPlay() {
  clearInterval(autoPlayInterval);
  autoPlay();
}

// توقف هنگام hover
const slider = document.querySelector(".ultra-slider");
slider.addEventListener("mouseenter", () => clearInterval(autoPlayInterval));
slider.addEventListener("mouseleave", autoPlay);

// شروع اولیه
showSlide(index);
autoPlay();


// //////////////////foter/////////////////////

document.getElementById('newsletter-form')?.addEventListener('submit', function(e){
  e.preventDefault();
  const email = this.email.value.trim();
  if(!email) { alert('لطفاً ایمیل خود را وارد کنید.'); return; }
  // اینجا می‌تونی AJAX یا ارسال به سرویس واقعی بذاری.
  alert('با تشکر! ایمیل شما ثبت شد: ' + email);
  this.reset();
});


// ///////////////////////////////////////////







})();
