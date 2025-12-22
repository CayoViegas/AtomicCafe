import "./style.css"

const app = document.querySelector("#app")

app.innerHTML = `
    <div>
        <h1>Atomic Cafe</h1>
        <p>Iniciando sistema de autoatendimento v1.0...</p>

        <div id="loading">Carregando suprimentos...</div>

        <div id="menu-container" style="display: none;">
            <h3>Escolha seus componentes:</h3>
            <form id="cafe-form">
                <div id="lista-ingredientes"></div>
                <button type="submit">PROCESSAR MISTURA</button>
            </form>
        </div>

        <div id="resultado" class="feedback-box" style="display: none;"></div>
    </div>
`

const API_URL = "http://localhost:5000"

async function carregarIngredientes() {
    try {
        const response = await fetch(`${API_URL}/ingredientes`)
        if (!response.ok) throw new Error("Falha de comunicação com o vault")

        const ingredientes = await response.json()
        renderizarIngredientes(ingredientes)
    } catch (error) {
        document.querySelector("#loading").innerHTML = `
            <span style="color: var(--alert-red)">ERRO CRÍTICO: ${error.message}</span>
            <br>Verifique se o backend está rodando na porta 5000.
        `
    }
}

function renderizarIngredientes(lista) {
    const container = document.querySelector("#lista-ingredientes")
    const loading = document.querySelector("#loading")
    const menu = document.querySelector("#menu-container")

    const bases = lista.filter(i => i.tipo === "base")
    const adicionais = lista.filter(i => i.tipo === "adicional")

    let html = "<h4>Bases</h4>"
    bases.forEach(ing => {
        html += `
            <label class="ingrediente-item">
                <input type="checkbox" name="ingrediente" value="${ing.id}">
                ${ing.nome}
            </label>
        `
    })

    html += "<h4>Adicionais</h4>"
    adicionais.forEach(ing => {
        html += `
            <label class="ingrediente-item">
                <input type="checkbox" name="ingrediente" value="${ing.id}">
                ${ing.nome}
            </label>
        `
    })

    container.innerHTML = html
    loading.style.display = "none"
    menu.style.display = "block"
}

carregarIngredientes()