document.addEventListener("DOMContentLoaded", () => {
    const links = document.querySelectorAll(".nav a");
    links.forEach((link) => {
        if (link.href === window.location.href) {
            link.style.background = "#1E293B";
            link.style.borderColor = "#334155";
            link.style.color = "#F8FAFC";
        }
    });
});
