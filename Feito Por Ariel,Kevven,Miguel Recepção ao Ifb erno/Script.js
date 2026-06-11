function mostrarMensagem() {
  const nome = document.getElementById('nome').value;
  const mensagemUsuario = document.getElementById('mensagemUsuario');

  if (nome.trim() !== '') {
    alert(`Mensagem recebida, muito obrigado pela sua colaboração, nós nos veremos no IFB Campus Brasília.`);
    mensagemUsuario.textContent = `Mensagem recebida: "${nome}"`;
    mensagemUsuario.style.display = 'block';

    document.getElementById('nome').value = '';
  } else {
    alert("Por favor, digite uma mensagem.");
    mensagemUsuario.textContent = 'Por favor, digite uma mensagem.';
    mensagemUsuario.style.display = 'block';
  }
}
