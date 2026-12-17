document.addEventListener("DOMContentLoaded", () => {
  // Highlight active navigation link while scrolling
  const sections = document.querySelectorAll("section[id]");
  const navLinks = document.querySelectorAll("header nav a");

  const updateActiveNav = () => {
    const scrollPos = window.scrollY + 140;
    sections.forEach((sec) => {
      const top = sec.offsetTop;
      const height = sec.offsetHeight;
      const id = sec.getAttribute("id");
      if (scrollPos >= top && scrollPos < top + height) {
        navLinks.forEach((link) => {
          link.classList.toggle("active-link", link.getAttribute("href") === `#${id}`);
        });
      }
    });
  };

  window.addEventListener("scroll", updateActiveNav, { passive: true });
  updateActiveNav();

  // Toggle active highlight across the 4 social/action icon buttons in #contact
  const socialLinks = document.querySelectorAll(".social-icons a");
  socialLinks.forEach((link) => {
    link.addEventListener("click", () => {
      socialLinks.forEach((item) => item.classList.remove("active"));
      link.classList.add("active");
    });
  });

  // Copy email address to clipboard on Shift/Alt click while keeping mailto functional
  const emailLink = document.querySelector("#em a");
  if (emailLink && navigator.clipboard) {
    emailLink.addEventListener("click", (e) => {
      if (e.altKey || e.shiftKey) {
        e.preventDefault();
        navigator.clipboard.writeText("premisriluxmi@gmail.com").then(() => {
          const label = emailLink.querySelector("span:last-child");
          if (label) {
            const original = label.textContent;
            label.textContent = "Copied: premisriluxmi@gmail.com";
            setTimeout(() => {
              label.textContent = original;
            }, 2000);
          }
        });
      }
    });
  }
});