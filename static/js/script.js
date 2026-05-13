const formLote = document.getElementById("form-lote")
const tabelaLotes = document.getElementById("tabela-lotes")

formLote.addEventListener("submit", function(event) {
    event.preventDefault();

    const campanha = document.getElementById("campanha").value;
    const nomeLote = document.getElementById("nome-lote").value;
    const quantidade = document.getElementById("quantidade-lote").value;
    const preco = document.getElementById("preco-litro").value;
    const status = document.getElementById("status-lote").value;
    
    const existeLoteAtivo = document.querySelector(".status.ativo");

    if (status === "ativo" && existeLoteAtivo) {
        alert("Já existe um lote ativo. Encerre o lote atual antes de ativar outro.");
        return;
    }

    const statusFormatado = status.charAt(0).toUpperCase() + status.slice(1);

    const novaLinha = `
    <tr>
        <td>${nomeLote}</td>
        <td>${campanha}</td>
        <td>${quantidade}L</td>
        <td>0L</td>
        <td>R$ ${preco}</td>
        <td><span class="status ${status}">${status}</span></td>
    </tr>    
    `;

    tabelaLotes.innerHTML += novaLinha;
});

const btnVerificarLote = document.getElementById("btn-verificar-lote");
btnVerificarLote.addEventListener("click", function() {
    const loteAtivo = document.querySelector(".status.ativo");

    if (!loteAtivo) {
        alert("Não existe lote ativo no momento.");
        return;
    }

    const linhaAtiva = loteAtivo.closest("tr");
    
    const quantidadeTexto = linhaAtiva.children[2].textContent;
    const vendidoTexto = linhaAtiva.children[3].textContent;
    
    const quantidade = parseInt(quantidadeTexto);
    const vendido = parseInt(vendidoTexto);

    if (vendido < quantidade) {
        alert("O lote ativo ainda não atingiu a meta.");
        return;
    }

    loteAtivo.classList.remove("ativo");
    loteAtivo.classList.add("encerrado");
    loteAtivo.textContent = "Encerrado";

    const proximoLote = document.querySelector(".status.planejado");
    
    if (!proximoLote) {
        alert("Todos os lotes foram encerrados. Campanha finalizada.");
        return;
    }

    proximoLote.classList.remove("planejado");
    proximoLote.classList.add("ativo");
    proximoLote.textContent = "Ativo";

    alert("Meta atingida! O próximo lote foi ativado.")
});