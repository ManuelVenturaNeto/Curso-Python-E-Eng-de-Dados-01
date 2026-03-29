const titulo = document.getElementById("titulo");
const botao = document.getElementById("botao");

botao.addEventListener("click", () => {
    if (titulo.textContent == "Flores para seu madruga")
        titulo.textContent = "Flores para dona florinda";
    else
        titulo.textContent = "Flores para seu madruga";
});
