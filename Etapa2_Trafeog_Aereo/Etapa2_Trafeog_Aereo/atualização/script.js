function mostrar(n) {
  for (let i = 1; i <= 5; i++) {
    document.getElementById('sec' + i).style.display = n === i ? 'block' : 'none';
  }
}

function abrirMenu() {
  document.getElementById("menu").classList.add("aberto");
}

function fecharMenu() {
  document.getElementById("menu").classList.remove("aberto");
}

