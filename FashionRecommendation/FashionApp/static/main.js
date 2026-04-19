document.addEventListener("DOMContentLoaded", function () {
    const popup = document.getElementById("like-popup");

    // If popup exists, show it AFTER reload
    if (popup) {
        popup.classList.remove("hidden");

        setTimeout(() => {
            popup.classList.add("show");
        }, 100);

        // Hide after 5 seconds
        setTimeout(() => {
            popup.classList.remove("show");
        }, 5000);
    }
});


