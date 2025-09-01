let paragrafo= document.querySelector("#para1");

paragrafo.addEventListener("mouseover", mudaVerde);

paragrafo.addEventListener("mouseout", mudaAzul);

function mudaVerde() {
    paragrafo.style.backgrpund = "green";
}       
function mudaAzul() {
    paragrafo.style.background = "blue";
}