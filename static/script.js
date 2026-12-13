const button = document.querySelector("#theme");

function setTheme(dark) {
    document.body.classList.toggle("dark", dark);
    button.textContent = dark ? "☀" : "☾";
    button.setAttribute("aria-pressed", String(dark));
}

setTheme(localStorage.getItem("theme") === "dark");

button.addEventListener("click", function () {
    const dark = !document.body.classList.contains("dark");
    setTheme(dark);
    localStorage.setItem("theme", dark ? "dark" : "light");
});
