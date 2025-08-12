function filtrarTarefas(termo) {
  const itens = document.querySelectorAll('.tarefa-item');
  termo = termo.toLowerCase();

  itens.forEach(item => {
    const texto = item.textContent.toLowerCase();
    item.style.display = texto.includes(termo) ? '' : 'none';
  });
}
