// เฉพาะต้นแบบ: เปิดเมนูมือถือ และบอกเมื่อกดลิงก์ที่ยังไม่มีปลายทาง
const toggle = document.querySelector('.pkp_site_nav_toggle');
const menu = document.querySelector('.pkp_site_nav_menu');
toggle.addEventListener('click', () => {
  const isOpen = menu.classList.toggle('pkp_site_nav_menu--isOpen');
  toggle.classList.toggle('pkp_site_nav_toggle--transform', isOpen);
  toggle.setAttribute('aria-expanded', isOpen);
});
const toast = document.querySelector('.proto-toast');
let timer;
document.addEventListener('click', (event) => {
  const link = event.target.closest('a[href="#"]');
  if (!link) return;
  event.preventDefault();
  toast.textContent = `ต้นแบบนี้ยังไม่มีหน้า “${link.textContent.trim()}”`;
  clearTimeout(timer);
  timer = setTimeout(() => { toast.textContent = ''; }, 3500);
});
