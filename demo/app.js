const form = document.querySelector('#formulario');
const saida = document.querySelector('#resultado');

function mostrarCarregando() {
  saida.setAttribute('aria-busy', 'true');
  saida.textContent = '';
  const esqueleto = document.createElement('div');
  esqueleto.className = 'skeleton';
  esqueleto.setAttribute('aria-label', 'carregando a consulta');
  const texto = document.createElement('p');
  texto.textContent = 'carregando: conferindo regime, documento e data...';
  saida.append(esqueleto, texto);
}

function mostrarVazio() {
  saida.removeAttribute('aria-busy');
  saida.textContent = '';
  const titulo = document.createElement('h2');
  titulo.textContent = 'vazio: falta a data de emissão';
  const detalhe = document.createElement('p');
  detalhe.textContent = 'Escolha a data de emissão no formulário acima e consulte de novo. Sem data, nenhuma obrigação é afirmada.';
  saida.append(titulo, detalhe);
}

function mostrarErro(mensagem) {
  saida.removeAttribute('aria-busy');
  saida.textContent = '';
  const titulo = document.createElement('h2');
  titulo.textContent = 'erro na consulta';
  const detalhe = document.createElement('p');
  detalhe.textContent = mensagem;
  const botao = document.createElement('button');
  botao.type = 'button';
  botao.textContent = 'Tentar de novo';
  botao.addEventListener('click', () => form.requestSubmit());
  saida.append(titulo, detalhe, botao);
}

form.addEventListener('submit', (evento) => {
  evento.preventDefault();
  const regime = document.querySelector('#regime').value;
  const documento = document.querySelector('#documento').value;
  const data = document.querySelector('#data').value;
  if (!data) { mostrarVazio(); return; }
  mostrarCarregando();
  requestAnimationFrame(() => {
    try {
      const noRecorte = regime === 'simples' && documento === 'nfse';
      const informar = noRecorte ? data >= '2027-01-01' : null;
      const cobrar = data >= '2027-03-01';
      const situacao = !noRecorte ? 'conferir fora do recorte'
        : informar && !cobrar ? 'informar sem cobrar'
        : informar ? 'informar e cobrar' : 'antes da obrigação';
      saida.removeAttribute('aria-busy');
      saida.textContent = '';
      const titulo = document.createElement('h2');
      titulo.textContent = situacao;
      const detalhe = document.createElement('p');
      detalhe.textContent = `Informar IBS e CBS: ${informar === null ? 'conferir norma específica' : informar ? 'sim' : 'ainda não'}. Cobrança: ${cobrar ? 'vigente' : 'só a partir de 01/03/2027'}. Fonte: Ato Conjunto RFB/CGIBS nº 7/2026 e STF em 21/12/2026.`;
      saida.append(titulo, detalhe);
    } catch {
      mostrarErro('Não foi possível concluir a consulta neste aparelho. Confira os campos e tente de novo.');
    }
  });
});
