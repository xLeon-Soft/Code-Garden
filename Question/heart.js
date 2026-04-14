// --- Script para corazones flotando ---
function createHeart() {
    const heart = document.createElement("div");
    heart.classList.add("heart");

    // lista de colores
    const colors = ["#ff4d6d", "#ff69b4", "#ff1493", "#c71585", "#800080"];
    heart.style.color = colors[Math.floor(Math.random() * colors.length)];

    heart.innerHTML = "❤";
    document.body.appendChild(heart);

    heart.style.left = Math.random() * window.innerWidth + "px";
    heart.style.top = window.innerHeight + "px";

    setTimeout(() => {
        heart.remove();
    }, 6000);
}


// generar corazones cada cierto tiempo
setInterval(createHeart, 400); // cada 0.6 segundos
